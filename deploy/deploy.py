#!/usr/bin/env python3
"""Canvas LMS course-content deployment orchestrator.

Pipeline:  prepare -> guards -> preflight -> plan -> execute -> verify

  prepare    load structure + HTML, split SPA sections, clean markup
  guards     catch HTML the Canvas sanitizer would break (fatal CSS, SVG, ...)
  preflight  authenticate, fetch ALL existing pages/modules/items (paginated)
  plan       diff desired structure against Canvas; print every action
  execute    create/update modules, pages, module items; publish
  verify     re-fetch everything; prove content integrity, ordering,
             and that no duplicate pages / suffixed URLs exist

Usage:
  python3 deploy/deploy.py --config deploy/config.json --structure deploy/structure.json --dry-run
  python3 deploy/deploy.py --config deploy/config.json --structure deploy/structure.json
  python3 deploy/deploy.py ... --verify-only          # re-check a previous deploy
  python3 deploy/deploy.py ... --convert-svg          # upload <svg> as image files
  python3 deploy/deploy.py ... --only "Module 2"      # limit to matching modules

Exit codes: 0 ok · 1 config/input error · 2 guard errors · 3 verification failed
"""

import argparse
import html as htmllib
import json
import os
import re
import sys
import tempfile
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from canvas_api import CanvasClient, CanvasAPIError  # noqa: E402
import content as C                                   # noqa: E402
import guards as G                                    # noqa: E402


# --------------------------------------------------------------------- #
# small utilities
# --------------------------------------------------------------------- #
def norm(s):
    return " ".join(str(s).split()).casefold()


def say(tag, msg):
    print("  [%-6s] %s" % (tag, msg))


def die(msg, code=1):
    print("\nFATAL: %s" % msg, file=sys.stderr)
    sys.exit(code)


def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        die("file not found: %s" % path)
    except json.JSONDecodeError as e:
        die("invalid JSON in %s: %s" % (path, e))


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def resolve_token(cfg, cfg_dir):
    env = cfg.get("token_env", "CANVAS_API_TOKEN")
    tok = os.environ.get(env)
    if tok and tok.strip():
        return tok.strip(), "env:%s" % env
    tf = cfg.get("token_file", ".canvas_token")
    for cand in (tf, os.path.join(cfg_dir, tf), os.path.join(cfg_dir, "..", tf)):
        if cand and os.path.isfile(cand):
            t = read_text(cand).strip()
            if t:
                return t, "file:%s" % os.path.relpath(cand)
    if cfg.get("token"):
        return str(cfg["token"]).strip(), "config field \"token\""
    die("no API token found.\n"
        "  Provide it via (in priority order):\n"
        "    1. environment variable %s\n"
        "    2. a one-line file %r (gitignored)\n"
        "    3. \"token\" field in the config (not recommended)" % (env, tf))


# --------------------------------------------------------------------- #
# deployer
# --------------------------------------------------------------------- #
class Deployer:
    def __init__(self, cfg, structure, args, cfg_dir, struct_dir):
        self.cfg = cfg
        self.structure = structure
        self.args = args
        self.cfg_dir = cfg_dir
        self.struct_dir = struct_dir
        self.defaults = structure.get("defaults") or {}
        self.publish_default = bool(cfg.get("publish", True))

        self.client = None
        self.course = None
        self.struct_modules = []
        self.items = []            # prepared content items, structure order
        self.guard_findings = []
        self.plan = []
        self.actions = []
        self.verify_results = []

        self.pages = []
        self.pages_by_url = {}
        self.pages_by_norm = {}
        self.modules = []
        self.mods_by_norm = {}
        self.mod_items = {}        # module_id -> [items]
        self._spa_cache = {}

    # -------------------------- prepare ------------------------------ #
    def _resolve_path(self, p):
        for cand in (p, os.path.join(self.struct_dir, p), os.path.join(self.cfg_dir, p)):
            if os.path.isfile(cand):
                return cand
        die("content file not found: %r (tried CWD, %s, %s)" % (p, self.struct_dir, self.cfg_dir))

    def _sections(self, path):
        if path not in self._spa_cache:
            secs, warns = C.extract_sections(read_text(path))
            for w in warns:
                self.guard_findings.append({"severity": G.SEV_WARN, "code": "spa-parse",
                                            "source": os.path.basename(path), "message": w})
            if not secs:
                die("no <section id=\"...\"> blocks found in SPA file %s" % path)
            self._spa_cache[path] = secs
        return self._spa_cache[path]

    def prepare(self):
        st = self.structure
        global_spa = (st.get("source") or {}).get("file")
        mods = st.get("modules")
        if not mods:
            die("structure JSON has no \"modules\" array")
        if self.args.only:
            want = norm(self.args.only)
            mods = [m for m in mods if want in norm(m.get("name", ""))]
            if not mods:
                die("--only %r matched no modules in the structure" % self.args.only)
        self.struct_modules = mods

        strip_tags = tuple(self.cfg.get("strip_tags",
                           ["script", "link", "meta", "title", "base"]))
        seen_titles = {}
        fp_map = {}

        for mi, mod in enumerate(mods, 1):
            name = (mod.get("name") or "").strip()
            if not name:
                die("module #%d is missing \"name\"" % mi)
            mod["_publish"] = bool(mod.get("published",
                                  self.defaults.get("published", self.publish_default)))
            for ii, raw in enumerate(mod.get("items") or [], 1):
                where = "%s > item %d" % (name, ii)
                title = (raw.get("title") or "").strip()
                link_url = (raw.get("page_url") or "").strip()
                if not title and not link_url:
                    die("%s: needs \"title\" (with content) or \"page_url\"" % where)
                if title and len(title) > 255:
                    die("%s: title longer than 255 chars" % where)

                html = None
                base_dir = None
                src_desc = None
                if raw.get("html_file"):
                    p = self._resolve_path(raw["html_file"])
                    html = read_text(p)
                    base_dir = os.path.dirname(p) or "."
                    src_desc = raw["html_file"]
                elif raw.get("section_id"):
                    spa = raw.get("source_file") or global_spa
                    if not spa:
                        die("%s: has section_id but no SPA file (set structure "
                            "\"source\": {\"file\": ...} or item \"source_file\")" % where)
                    p = self._resolve_path(spa)
                    secs = self._sections(p)
                    if raw["section_id"] not in secs:
                        die("%s: section id %r not found in %s.\n  Available ids: %s"
                            % (where, raw["section_id"], spa, ", ".join(list(secs)[:30])))
                    html = secs[raw["section_id"]]
                    base_dir = os.path.dirname(p) or "."
                    src_desc = "%s#%s" % (os.path.basename(spa), raw["section_id"])
                elif not link_url:
                    die("%s: provide \"html_file\", \"section_id\", or \"page_url\"" % where)

                if html is not None:
                    html = C.strip_unwanted(html, strip_tags)
                    for d in self.cfg.get("drop_elements", []):
                        if d.get("attr_pattern"):
                            html = C.remove_elements_matching(html, d["tag"], d["attr_pattern"])
                        else:
                            html = C.remove_elements(html, d["tag"])
                    html = html.strip()
                    if not html:
                        die("%s: content is empty after cleanup" % where)

                if title:
                    k = norm(title)
                    if k in seen_titles:
                        die("duplicate page title in structure: %r (%s and %s) — "
                            "would create duplicate Canvas pages"
                            % (title, seen_titles[k], where))
                    seen_titles[k] = where

                expected_url = (raw.get("expected_url") or "").strip() or None
                item = {
                    "module": name,
                    "title": title,
                    "html": html,
                    "base_dir": base_dir,
                    "source": src_desc,
                    "indent": int(raw.get("indent", 0)),
                    "published": bool(raw.get("published", mod["_publish"])),
                    "expected_url": expected_url,
                    "predicted": expected_url or (C.slugify(title) if title else None),
                    "link_url": link_url or None,
                    "_target_url": None,
                }
                if html is not None:
                    fp = C.fingerprint(html)
                    if fp in fp_map:
                        self.guard_findings.append({
                            "severity": G.SEV_WARN, "code": "duplicate-content",
                            "source": where,
                            "message": "content is byte-identical to %s" % fp_map[fp]})
                    else:
                        fp_map[fp] = where
                    self.guard_findings.extend(G.run_guards(html, src_desc or where))
                self.items.append(item)

        n_content = sum(1 for i in self.items if i["html"] is not None)
        print("  %d module(s), %d page item(s) (%d with content, %d link-only)"
              % (len(self.struct_modules), len(self.items), n_content,
                 len(self.items) - n_content))

    # -------------------------- guards ------------------------------- #
    def gate_guards(self):
        conv = self.args.convert_svg or self.cfg.get("convert_svg")
        findings = list(self.guard_findings)
        if conv:
            # svg errors will be fixed by conversion during execute
            for f in findings:
                if f["code"] == "svg-stripped":
                    f["severity"] = G.SEV_WARN
                    f["message"] += "  [will be converted by --convert-svg]"
        errors = [f for f in findings if f["severity"] == G.SEV_ERROR]
        warns = [f for f in findings if f["severity"] == G.SEV_WARN]
        if findings:
            print("== Guards (Canvas sanitizer compatibility) ==")
            for f in findings:
                say(f["severity"], "%s: %s" % (f["source"], f["message"]))
        else:
            print("== Guards: clean — no sanitizer hazards detected ==")
        self.guard_findings = findings
        if errors and not self.args.force:
            die("%d guard ERROR(s) — content would be broken by the Canvas sanitizer.\n"
                "  Fix the content (or use --convert-svg for SVGs; --force to override)."
                % len(errors), code=2)
        if self.args.strict and warns:
            die("--strict: %d guard warning(s) treated as fatal" % len(warns), code=2)

    # -------------------------- preflight ----------------------------- #
    def preflight(self):
        cfg = self.cfg
        token, tsrc = resolve_token(cfg, self.cfg_dir)
        self.client = CanvasClient(cfg["base_url"], token, cfg["course_id"],
                                   delay_ms=int(cfg.get("request_delay_ms", 150)))
        try:
            me = self.client.get_self()
            self.course = self.client.get_course()
        except CanvasAPIError as e:
            die("Canvas authentication/preflight failed (%s).\n  %s" % (tsrc, e))
        print("  Authenticated as %r (token via %s)" % (me.get("name") or me.get("id"), tsrc))
        print("  Course %s: %r" % (self.course.get("id"), self.course.get("name")))

        print("  Fetching ALL existing pages / modules / items (per_page=100, "
              "Link-header pagination)...")
        self.pages = self.client.list_pages()
        self.modules = self.client.list_modules()
        for m in self.modules:
            self.mod_items[m["id"]] = self.client.list_module_items(m["id"])
        n_items = sum(len(v) for v in self.mod_items.values())
        print("  Found %d page(s), %d module(s), %d module item(s)"
              % (len(self.pages), len(self.modules), n_items))

        self.pages_by_url = {p["url"]: p for p in self.pages}
        self.pages_by_norm = {}
        for p in self.pages:
            self.pages_by_norm.setdefault(norm(p["title"]), []).append(p)
        self.mods_by_norm = {}
        for m in self.modules:
            self.mods_by_norm.setdefault(norm(m["name"]), []).append(m)

        dups = {t: ps for t, ps in self.pages_by_norm.items() if len(ps) > 1}
        if dups:
            say("WARN", "%d title(s) ALREADY duplicated in Canvas:" % len(dups))
            for t, ps in list(dups.items())[:10]:
                say("WARN", "    %r -> %s" % (ps[0]["title"], ", ".join(p["url"] for p in ps)))

    # -------------------------- plan ---------------------------------- #
    def _match_page(self, it):
        """Find the existing Canvas page this item should update (or None)."""
        if it["expected_url"] and it["expected_url"] in self.pages_by_url:
            return self.pages_by_url[it["expected_url"]]
        cands = self.pages_by_norm.get(norm(it["title"]), [])
        if cands:
            exact = [p for p in cands if p["title"].strip() == it["title"]]
            pool = exact or cands
            slug_hit = [p for p in pool if p["url"] == it["predicted"]]
            if slug_hit:
                return slug_hit[0]
            return sorted(pool, key=lambda p: len(p["url"]))[0]
        # same slug already taken by a page with a different title:
        # update it (retitle) instead of creating a suffixed duplicate
        return self.pages_by_url.get(it["predicted"])

    def _module_struct_items(self, mod):
        return [i for i in self.items if i["module"] == mod["name"]]

    def build_plan(self):
        plan = []
        for mod in self.struct_modules:
            cands = self.mods_by_norm.get(norm(mod["name"]), [])
            if cands:
                if len(cands) > 1:
                    say("WARN", "module name %r exists %d times — using the first by position"
                        % (mod["name"], len(cands)))
                mod["_existing"] = sorted(cands, key=lambda m: m.get("position") or 0)[0]
                plan.append({"op": "KEEP", "kind": "module", "name": mod["name"],
                             "id": mod["_existing"]["id"]})
            else:
                mod["_existing"] = None
                plan.append({"op": "CREATE", "kind": "module", "name": mod["name"]})

        for it in self.items:
            label = it["title"] or it["link_url"]
            if it["html"] is None:  # link-only item
                if it["link_url"] not in self.pages_by_url:
                    die("item %r: page_url %r does not exist in the course" % (label, it["link_url"]))
                it["_target_url"] = it["link_url"]
                plan.append({"op": "LINK", "kind": "page", "title": label, "url": it["link_url"]})
                continue
            page = self._match_page(it)
            if page:
                it["_target_url"] = page["url"]
                note = "" if norm(page["title"]) == norm(it["title"]) else \
                       " (retitling %r)" % page["title"]
                plan.append({"op": "UPDATE", "kind": "page", "title": it["title"],
                             "url": page["url"], "note": note})
                extra = [p for p in self.pages_by_norm.get(norm(it["title"]), [])
                         if p["url"] != page["url"]]
                for p in extra:
                    op = "DELETE" if self.args.delete_duplicate_pages else "DUPL"
                    plan.append({"op": op, "kind": "page", "title": p["title"], "url": p["url"]})
            else:
                plan.append({"op": "CREATE", "kind": "page", "title": it["title"],
                             "url": it["predicted"]})

        for mod in self.struct_modules:
            existing = self.mod_items.get((mod["_existing"] or {}).get("id"), []) \
                if mod["_existing"] else []
            by_purl = {x.get("page_url"): x for x in existing if x.get("type") == "Page"}
            for idx, it in enumerate(self._module_struct_items(mod), 1):
                label = it["title"] or it["link_url"]
                purl = it["_target_url"]
                if purl and purl in by_purl:
                    x = by_purl[purl]
                    moved = (x.get("position") != idx
                             or int(x.get("indent") or 0) != it["indent"])
                    plan.append({"op": "ORDER" if moved else "KEEP", "kind": "item",
                                 "module": mod["name"], "title": label, "pos": idx})
                else:
                    plan.append({"op": "ADD", "kind": "item", "module": mod["name"],
                                 "title": label, "pos": idx})
        self.plan = plan

    def print_plan(self):
        print("== Plan ==")
        counts = {}
        for e in self.plan:
            counts[e["op"]] = counts.get(e["op"], 0) + 1
            if e["kind"] == "module":
                say(e["op"], "module %r" % e["name"])
            elif e["kind"] == "page":
                if e["op"] == "DUPL":
                    say("DUPL", "pre-existing duplicate page %r (%s) — pass "
                        "--delete-duplicate-pages to remove" % (e["title"], e["url"]))
                else:
                    say(e["op"], "page %r -> /%s%s" % (e["title"], e["url"], e.get("note", "")))
            else:
                say(e["op"], "item  %s > %r @%d" % (e["module"], e["title"], e["pos"]))
        print("  Summary: " + ", ".join("%s=%d" % kv for kv in sorted(counts.items())))

    # -------------------------- execute ------------------------------- #
    def _convert_svgs(self, html, it):
        blocks = C.extract_blocks(html, "svg")
        if not blocks:
            return html, 0
        folder = self.cfg.get("asset_folder", "page-assets")
        repls = []
        for n, (s, e) in enumerate(blocks, 1):
            svg = html[s:e]
            open_end = svg.find(">")
            if "xmlns" not in svg[:open_end + 1]:
                svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
            fname = "%s-fig%02d.svg" % (it["predicted"] or "page", n)
            tmp = tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False,
                                              encoding="utf-8")
            try:
                tmp.write(svg)
                tmp.close()
                fj = self.client.upload_file(tmp.name, parent_folder_path=folder, name=fname)
            finally:
                os.unlink(tmp.name)
            url = (fj or {}).get("url") or ""
            if "verifier=" not in url:
                say("WARN", "uploaded %s came back without a verifier token in its URL" % fname)
            tm = re.search(r"<title[^>]*>(.*?)</title>", svg, re.I | re.S)
            alt = (re.sub(r"\s+", " ", htmllib.unescape(tm.group(1))).strip()
                   if tm else fname)
            img = '<img src="%s" alt="%s" data-deployed-svg="%s" />' \
                  % (url, alt.replace('"', "&quot;"), fname)
            repls.append((s, e, img))
        for s, e, img in reversed(repls):
            html = html[:s] + img + html[e:]
        return html, len(repls)

    _SRC_RE = re.compile(r"""\b(src|href)\s*=\s*(["'])([^"']+)\2""", re.I)

    def _upload_local_assets(self, html, it, folder):
        count = [0]

        def repl(m):
            attr, q, src = m.group(1), m.group(2), m.group(3)
            if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|/|#)", src, re.I):
                return m.group(0)  # absolute / data: / anchor — leave alone
            path = os.path.normpath(os.path.join(it["base_dir"] or ".",
                                                 urllib.parse.unquote(src)))
            if not os.path.isfile(path):
                say("WARN", "%s: local asset not found on disk: %s" % (it["title"], src))
                return m.group(0)
            fj = self.client.upload_file(path, parent_folder_path=folder)
            count[0] += 1
            return "%s=%s%s%s" % (attr, q, (fj or {}).get("url") or src, q)

        out = self._SRC_RE.sub(repl, html)
        return out, count[0]

    def execute(self):
        print("== Execute ==")
        cfg, cl = self.cfg, self.client
        folder = cfg.get("asset_folder", "page-assets")
        conv = self.args.convert_svg or cfg.get("convert_svg")
        upa = self.args.upload_assets or cfg.get("upload_assets")

        # 1. modules (new ones appended — existing order preserved)
        for mod in self.struct_modules:
            if mod["_existing"]:
                continue
            m = cl.create_module(mod["name"])
            mod["_existing"] = m
            self.modules.append(m)
            self.mod_items[m["id"]] = []
            self.mods_by_norm.setdefault(norm(m["name"]), []).append(m)
            say("CREATE", "module %r (id %s)" % (mod["name"], m["id"]))
            self.actions.append({"op": "create-module", "name": mod["name"], "id": m["id"]})

        # 2. pages
        for it in self.items:
            if it["html"] is None:
                continue
            body = it["html"]
            if conv and re.search(r"<svg\b", body, re.I):
                body, n = self._convert_svgs(body, it)
                if n:
                    say("ASSET", "%s: converted %d SVG(s) -> uploaded image files"
                        % (it["title"], n))
            if upa:
                body, n = self._upload_local_assets(body, it, folder)
                if n:
                    say("ASSET", "%s: uploaded %d local asset(s)" % (it["title"], n))
            it["_final_body"] = body

            if it["_target_url"]:
                p = cl.update_page(it["_target_url"],
                                   {"title": it["title"], "body": body,
                                    "published": it["published"]})
                it["_target_url"] = p["url"]
                say("UPDATE", "page %r -> /%s (%d chars)" % (it["title"], p["url"], len(body)))
                self.actions.append({"op": "update-page", "title": it["title"], "url": p["url"]})
            else:
                p = cl.create_page(it["title"], body, it["published"])
                it["_target_url"] = p["url"]
                if p["url"] != it["predicted"] and \
                        re.fullmatch(re.escape(it["predicted"] or "") + r"-\d+", p["url"] or ""):
                    say("WARN", "page %r was given SUFFIXED url /%s — a (possibly deleted) "
                        "page already holds /%s" % (it["title"], p["url"], it["predicted"]))
                else:
                    say("CREATE", "page %r -> /%s (%d chars)" % (it["title"], p["url"], len(body)))
                self.actions.append({"op": "create-page", "title": it["title"], "url": p["url"]})
            self.pages_by_url[p["url"]] = p
            self.pages_by_norm.setdefault(norm(p["title"]), []).append(p)

        # 3. optional duplicate cleanup (explicitly flag-gated)
        if self.args.delete_duplicate_pages:
            for e in [e for e in self.plan if e["op"] == "DELETE"]:
                cl.delete_page(e["url"])
                say("DELETE", "duplicate page %r (/%s)" % (e["title"], e["url"]))
                self.actions.append({"op": "delete-page", "url": e["url"]})

        # 4. module items — phase A: add missing (in structure order)
        for mod in self.struct_modules:
            mid = mod["_existing"]["id"]
            existing = self.mod_items.get(mid) or []
            by_purl = {x.get("page_url"): x for x in existing if x.get("type") == "Page"}
            for idx, it in enumerate(self._module_struct_items(mod), 1):
                purl = it["_target_url"]
                if purl in by_purl:
                    continue
                cl.create_module_item(mid, {"type": "Page", "page_url": purl,
                                            "position": idx, "indent": it["indent"]})
                say("ADD", "item  %s > %r @%d" % (mod["name"], it["title"] or purl, idx))
                self.actions.append({"op": "add-item", "module": mod["name"], "page_url": purl})

        # 5. module items — phase B: normalize order/indent
        if cfg.get("enforce_item_order", True):
            for mod in self.struct_modules:
                mid = mod["_existing"]["id"]
                fresh = cl.list_module_items(mid)
                self.mod_items[mid] = fresh
                by_purl = {x.get("page_url"): x for x in fresh if x.get("type") == "Page"}
                for idx, it in enumerate(self._module_struct_items(mod), 1):
                    x = by_purl.get(it["_target_url"])
                    if not x:
                        continue  # verify() will flag this
                    fields = {}
                    if x.get("position") != idx:
                        fields["position"] = idx
                    if int(x.get("indent") or 0) != it["indent"]:
                        fields["indent"] = it["indent"]
                    if fields:
                        cl.update_module_item(mid, x["id"], fields)
                        say("ORDER", "item  %s > %r -> pos %d" % (mod["name"], it["title"], idx))
                        self.actions.append({"op": "reorder-item", "module": mod["name"],
                                             "page_url": it["_target_url"], "pos": idx})

        # 6. publish modules (pages were published via their own param)
        for mod in self.struct_modules:
            m = mod["_existing"]
            if mod["_publish"] and not m.get("published"):
                cl.update_module(m["id"], {"published": True})
                m["published"] = True
                say("PUBLSH", "module %r" % mod["name"])
                self.actions.append({"op": "publish-module", "name": mod["name"]})

    # -------------------------- verify -------------------------------- #
    def verify(self):
        print("== Verify ==")
        ok = True
        cl = self.client
        pages = cl.list_pages()
        by_url = {p["url"]: p for p in pages}
        by_norm = {}
        for p in pages:
            by_norm.setdefault(norm(p["title"]), []).append(p)

        # pages: existence, content integrity, publish state, clean URLs
        for it in self.items:
            if it["html"] is None:
                continue
            label = it["title"]
            purl = it["_target_url"] or self._match_or_none(by_url, by_norm, it)
            res = {"page": label, "url": purl, "problems": []}
            self.verify_results.append(res)
            if not purl or purl not in by_url:
                res["problems"].append("page not found in Canvas")
                ok = False
                say("FAIL", "%s: page not found" % label)
                continue
            full = cl.get_page(purl)
            body = full.get("body") or ""
            uploaded = it.get("_final_body", it["html"])
            # signature over content the sanitizer is ALLOWED to keep
            up_cmp = C.remove_elements(uploaded, "svg")
            sig_up = C.text_signature(up_cmp)
            sig_st = C.text_signature(body)
            head, tail = sig_up[:80], sig_up[-80:]
            if not body.strip():
                res["problems"].append("stored body is empty")
            else:
                if head and head not in sig_st:
                    res["problems"].append("start-of-content marker missing (content mismatch)")
                if len(sig_up) > 160 and tail not in sig_st:
                    res["problems"].append("end-of-content marker missing (page truncated?)")
                delta = (len(body) - len(uploaded)) / max(1, len(uploaded)) * 100.0
                res["size_delta_pct"] = round(delta, 1)
                if delta < -30:
                    res["problems"].append("body shrank %.0f%% after sanitizing" % -delta)
            if bool(full.get("published")) != it["published"]:
                res["problems"].append("published=%s, expected %s"
                                       % (full.get("published"), it["published"]))
            if it["predicted"] and purl != it["predicted"] and \
                    re.fullmatch(re.escape(it["predicted"]) + r"-\d+", purl):
                res["problems"].append("URL carries duplicate suffix: /%s" % purl)
            if res["problems"]:
                ok = False
                say("FAIL", "%s (/%s): %s" % (label, purl, "; ".join(res["problems"])))
            else:
                say("OK", "page %s -> /%s (Δsize %+.1f%%)"
                    % (label, purl, res.get("size_delta_pct", 0.0)))

        # modules: existence, membership, ordering, publish state
        mods = cl.list_modules()
        mods_by_norm = {}
        for m in mods:
            mods_by_norm.setdefault(norm(m["name"]), []).append(m)
        for mod in self.struct_modules:
            cands = mods_by_norm.get(norm(mod["name"]), [])
            res = {"module": mod["name"], "problems": []}
            self.verify_results.append(res)
            if not cands:
                res["problems"].append("module not found")
                ok = False
                say("FAIL", "module %r: not found" % mod["name"])
                continue
            m = sorted(cands, key=lambda x: x.get("position") or 0)[0]
            items = cl.list_module_items(m["id"])
            purls = [x.get("page_url") for x in items if x.get("type") == "Page"]
            want = [i["_target_url"] or i["link_url"]
                    for i in self._module_struct_items(mod)]
            missing = [w for w in want if w and w not in purls]
            if missing:
                res["problems"].append("missing items: %s" % ", ".join(missing))
            wantset = set(want)
            seq = [u for u in purls if u in wantset]
            if not missing and seq != want and self.cfg.get("enforce_item_order", True):
                res["problems"].append("item order mismatch (have %s, want %s)"
                                       % (seq, want))
            if mod["_publish"] and not m.get("published"):
                res["problems"].append("module is unpublished")
            if res["problems"]:
                ok = False
                say("FAIL", "module %r: %s" % (mod["name"], "; ".join(res["problems"])))
            else:
                say("OK", "module %r: %d/%d items present, in order"
                    % (mod["name"], len(want), len(want)))

        # global duplicate / suffix audit over the FULL paginated page list
        dup_titles = []
        for it in self.items:
            if it["title"] and len(by_norm.get(norm(it["title"]), [])) > 1:
                dup_titles.append(it["title"])
        if dup_titles:
            ok = False
            say("FAIL", "duplicate pages exist for: %s" % ", ".join(dup_titles))
        suffixed = []
        for it in self.items:
            if not it["predicted"]:
                continue
            pat = re.compile(re.escape(it["predicted"]) + r"-\d+$")
            hits = [u for u in by_url if pat.fullmatch(u)]
            suffixed.extend(hits)
        if suffixed:
            say("WARN", "suffixed sibling URLs exist (review): %s"
                % ", ".join(sorted(set(suffixed))))
        if not dup_titles:
            say("OK", "no duplicate pages among deployed titles")
        return ok

    def _match_or_none(self, by_url, by_norm, it):
        if it["expected_url"] and it["expected_url"] in by_url:
            return it["expected_url"]
        cands = by_norm.get(norm(it["title"]), [])
        if cands:
            return sorted(cands, key=lambda p: len(p["url"]))[0]["url"]
        if it["predicted"] in by_url:
            return it["predicted"]
        return None

    # -------------------------- report -------------------------------- #
    def report(self):
        if not self.args.report:
            return
        data = {
            "course": {"id": self.cfg.get("course_id"),
                       "name": (self.course or {}).get("name")},
            "guards": self.guard_findings,
            "plan": self.plan,
            "actions": self.actions,
            "verify": self.verify_results,
            "api_requests": self.client.request_count if self.client else 0,
        }
        with open(self.args.report, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("  Report written to %s" % self.args.report)


# --------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(
        description="Deploy course HTML content to Canvas LMS (idempotent, "
                    "duplicate-safe, fully paginated).")
    ap.add_argument("--config", default="deploy/config.json")
    ap.add_argument("--structure", default="deploy/structure.json")
    ap.add_argument("--dry-run", action="store_true",
                    help="validate + plan only; make no changes")
    ap.add_argument("--verify-only", action="store_true",
                    help="skip execute; re-verify an earlier deployment")
    ap.add_argument("--strict", action="store_true",
                    help="treat guard warnings as fatal")
    ap.add_argument("--force", action="store_true",
                    help="proceed despite guard ERRORs (content may break)")
    ap.add_argument("--convert-svg", action="store_true",
                    help="upload inline <svg> as course files and embed as <img>")
    ap.add_argument("--upload-assets", action="store_true",
                    help="upload relative-path images/files and rewrite links")
    ap.add_argument("--only", metavar="NAME",
                    help="limit run to modules whose name contains NAME")
    ap.add_argument("--delete-duplicate-pages", action="store_true",
                    help="DELETE pre-existing duplicate pages that share a deployed title")
    ap.add_argument("--report", metavar="PATH", help="write JSON deployment report")
    args = ap.parse_args()

    cfg = load_json(args.config)
    for k in ("base_url", "course_id"):
        if not cfg.get(k):
            die("config %s is missing required key %r" % (args.config, k))
    structure = load_json(args.structure)

    d = Deployer(cfg, structure, args,
                 cfg_dir=os.path.dirname(os.path.abspath(args.config)),
                 struct_dir=os.path.dirname(os.path.abspath(args.structure)))
    print("== Prepare ==")
    d.prepare()
    d.gate_guards()
    print("== Preflight ==")
    d.preflight()
    d.build_plan()
    d.print_plan()

    if args.dry_run:
        print("== Dry run complete — no changes were made ==")
        d.report()
        return

    if not args.verify_only:
        d.execute()
    ok = d.verify()
    d.report()
    print("  API requests made: %d" % d.client.request_count)
    if not ok:
        die("verification FAILED — see [FAIL] lines above", code=3)
    print("== Deployment complete — all checks passed ==")


if __name__ == "__main__":
    main()
