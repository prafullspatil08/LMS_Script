#!/usr/bin/env python3
"""HTML content processing for Canvas deployment (stdlib only).

* SPA-style splitting: extract top-level <section id="..."> blocks
* Cleanup: strip SPA chrome / scripts / dead tags, drop wrapper elements
* Dedup detection via content fingerprints
* Canvas-ish slug prediction + text normalization used by verification
"""

import hashlib
import html as htmllib
import re
from collections import OrderedDict

_SECTION_TAG = re.compile(r"<section\b[^>]*>|</section\s*>", re.I)
_ID_ATTR = re.compile(r"""\bid\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)


def extract_sections(html, inner=False):
    """Split SPA-style HTML into its top-level <section id=...> blocks.

    Nesting-aware: nested <section> elements stay inside their parent.
    Returns (OrderedDict{section_id: html}, [warnings]).
    """
    sections = OrderedDict()
    warnings = []
    stack = []  # (section_id, open_tag_start, content_start)
    anon = 0

    for m in _SECTION_TAG.finditer(html):
        tok = m.group(0)
        if not tok.startswith("</"):
            idm = _ID_ATTR.search(tok)
            sid = None
            if idm:
                sid = idm.group(1) or idm.group(2) or idm.group(3)
            stack.append((sid, m.start(), m.end()))
        else:
            if not stack:
                warnings.append("stray </section> at offset %d ignored" % m.start())
                continue
            sid, ostart, cstart = stack.pop()
            if not stack:  # a top-level section just closed
                if not sid:
                    anon += 1
                    sid = "_unnamed_%d" % anon
                if sid in sections:
                    warnings.append("duplicate section id '%s' — keeping first occurrence" % sid)
                    continue
                sections[sid] = html[cstart:m.start()] if inner else html[ostart:m.end()]

    if stack:
        # unterminated top-level section: take everything to EOF
        sid, ostart, cstart = stack[0]
        if not sid:
            anon += 1
            sid = "_unnamed_%d" % anon
        warnings.append("section '%s' never closed — captured to end of file" % sid)
        if sid not in sections:
            sections[sid] = html[cstart:] if inner else html[ostart:]
    return sections, warnings


# HTML void elements: no closing tag, so plain tag-removal applies
_VOID = frozenset({"area", "base", "br", "col", "embed", "hr", "img", "input",
                   "link", "meta", "param", "source", "track", "wbr"})


def remove_elements(html, tag):
    """Remove every <tag ...>...</tag> block (nesting-aware) and bare <tag/>."""
    if tag.lower() in _VOID:
        return re.sub(r"</?%s\b[^>]*>" % re.escape(tag), "", html, flags=re.I)
    pat = re.compile(r"<%s\b[^>]*>|</%s\s*>" % (re.escape(tag), re.escape(tag)), re.I)
    out = []
    last = 0
    depth = 0
    block_start = None
    for m in pat.finditer(html):
        tok = m.group(0)
        if not tok.startswith("</"):
            if tok.rstrip().endswith("/>") and depth == 0:
                out.append(html[last:m.start()])
                last = m.end()
                continue
            if depth == 0:
                block_start = m.start()
            depth += 1
        else:
            if depth > 0:
                depth -= 1
                if depth == 0:
                    out.append(html[last:block_start])
                    last = m.end()
    out.append(html[last:])
    return "".join(out)


def remove_elements_matching(html, tag, attr_pattern):
    """Remove <tag ...>...</tag> blocks whose OPENING tag matches attr_pattern
    (regex tested against the opening-tag string). Nesting-aware."""
    attr_re = re.compile(attr_pattern, re.I)
    if tag.lower() in _VOID:
        return re.sub(r"<%s\b[^>]*>" % re.escape(tag),
                      lambda m: "" if attr_re.search(m.group(0)) else m.group(0),
                      html, flags=re.I)
    pat = re.compile(r"<%s\b[^>]*>|</%s\s*>" % (re.escape(tag), re.escape(tag)), re.I)
    out = []
    last = 0
    depth = 0          # depth inside a matched block
    block_start = None
    for m in pat.finditer(html):
        tok = m.group(0)
        if not tok.startswith("</"):
            if depth > 0:
                depth += 1
            elif attr_re.search(tok):
                if tok.rstrip().endswith("/>"):
                    out.append(html[last:m.start()])
                    last = m.end()
                    continue
                block_start = m.start()
                depth = 1
        else:
            if depth > 0:
                depth -= 1
                if depth == 0:
                    out.append(html[last:block_start])
                    last = m.end()
    out.append(html[last:])
    return "".join(out)


def extract_blocks(html, tag):
    """Return [(start, end)] spans of every top-level <tag ...>...</tag> block
    (nesting-aware; includes self-closing <tag .../>)."""
    pat = re.compile(r"<%s\b[^>]*>|</%s\s*>" % (re.escape(tag), re.escape(tag)), re.I)
    blocks = []
    depth = 0
    start = None
    for m in pat.finditer(html):
        tok = m.group(0)
        if not tok.startswith("</"):
            if tok.rstrip().endswith("/>") and depth == 0:
                blocks.append((m.start(), m.end()))
                continue
            if depth == 0:
                start = m.start()
            depth += 1
        else:
            if depth > 0:
                depth -= 1
                if depth == 0:
                    blocks.append((start, m.end()))
    return blocks


def strip_unwanted(html, tags=("script", "link", "meta", "title", "base")):
    """Drop tags Canvas strips anyway (or that belong to the SPA shell).
    NOTE: <style> and <iframe> are intentionally preserved."""
    for t in tags:
        if t in ("style", "iframe"):
            continue  # never strip these — styling + embedded video
        html = remove_elements(html, t)
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)       # comments
    html = re.sub(r"\n{3,}", "\n\n", html)                    # blank-line runs
    return html.strip()


def fingerprint(html):
    """Whitespace-insensitive content hash — used to detect duplicate sections."""
    norm = re.sub(r"\s+", " ", html).strip().lower()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()


def slugify(title):
    """Approximate Canvas's title -> page URL slug conversion."""
    t = str(title).strip().lower()
    t = re.sub(r"[‘’']", "", t)          # drop apostrophes
    t = re.sub(r"[^a-z0-9]+", "-", t)              # everything else -> hyphen
    return t.strip("-")


_TAG_RE = re.compile(r"<[^>]+>")
_STYLE_BLOCK_RE = re.compile(r"<style\b[^>]*>.*?</style\s*>", re.I | re.S)
_SCRIPT_BLOCK_RE = re.compile(r"<script\b[^>]*>.*?</script\s*>", re.I | re.S)


def visible_text(html):
    """Rough visible-text extraction (tags removed, entities decoded)."""
    s = _STYLE_BLOCK_RE.sub(" ", html)
    s = _SCRIPT_BLOCK_RE.sub(" ", s)
    s = _TAG_RE.sub(" ", s)
    s = htmllib.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def text_signature(html):
    """Alphanumeric-only lowercase stream — robust marker for verification
    (immune to whitespace/entity/markup differences after sanitizing)."""
    return re.sub(r"[^a-z0-9]+", "", visible_text(html).lower())
