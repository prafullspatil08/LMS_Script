#!/usr/bin/env python3
"""
Deploy a single HTML fragment to an EXISTING Canvas wiki page (course 124, SMART on FHIR).

Usage:
    CANVAS_TOKEN=... python3 deploy_page.py <page_url> [--publish]

Reads fragment from fragments/<page_url>.html, validates it against the known
lms.mindbowser.com sanitizer behavior, PUTs it to the page, then fetches the
stored body back and verifies nothing was corrupted or stripped.

Sanitizer facts (probed empirically on this instance, June 2026):
  1. Well-formed <style> blocks in page bodies SURVIVE.
  2. Inline style="..." attributes are STRIPPED -> all styling must use classes.
  3. A literal close-style sequence anywhere in CSS (even in a comment) truncates
     the style element and leaks the rest of the CSS as visible text. FATAL.

Note: pages with embedded pre-rendered mermaid SVGs legitimately contain MORE
than one <style> element (the page stylesheet + one inside each <svg>), so the
invariant is opens == closes and no raw '<' inside any style content.
"""

import json
import os
import re
import sys
from collections import Counter

import requests

BASE_URL = os.environ.get("CANVAS_BASE_URL", "https://lms.mindbowser.com")
COURSE_ID = os.environ.get("CANVAS_COURSE_ID", "124")
TOKEN = os.environ.get("CANVAS_TOKEN")

# The ONLY pages we are allowed to touch. A PUT to a non-existent page_url
# would CREATE a page (Canvas upsert semantics) — the brief forbids that,
# so anything outside this list is a hard error.
ALLOWED_PAGES = {
    # module Overview
    "introduction-and-context":           "Introduction & Context",
    "what-is-smart-on-fhir":              "What is SMART on FHIR?",
    "core-standards-deep-dive":           "Core Standards Deep Dive",
    # module Security & Auth
    "smart-configuration-and-discovery":  "SMART Configuration & Discovery",
    "smart-scopes-and-permissions":       "SMART Scopes & Permissions",
    # module Smart Launch
    "smart-launch":                       "SMART Launch",
    "standalone-launch":                  "Standalone Launch",
    "embed-launch-ehr-launch":            "Embed Launch (EHR Launch)",
    "backend-launch":                     "Backend Launch",
    # module Development
    "healthconnect-integration-module":   "Healthconnect Integration Module",
}

STYLE_OPEN_RE = re.compile(r"<style\b[^>]*>", re.I)
STYLE_CLOSE_RE = re.compile(r"</style\s*>", re.I)


def fail(msg: str):
    print(f"[FATAL] {msg}")
    sys.exit(1)


def style_blocks(html: str):
    """Yield (open_match, css_content, close_match) for each style element, in order."""
    pos = 0
    while True:
        m_open = STYLE_OPEN_RE.search(html, pos)
        if not m_open:
            return
        m_close = STYLE_CLOSE_RE.search(html, m_open.end())
        if not m_close:
            yield (m_open, html[m_open.end():], None)
            return
        yield (m_open, html[m_open.end():m_close.start()], m_close)
        pos = m_close.end()


def validate_fragment(html: str, page_url: str):
    """Pre-deploy guards. Hard-fail on anything the sanitizer would corrupt."""
    problems = []

    opens = len(STYLE_OPEN_RE.findall(html))
    closes = len(re.findall(r"</style", html, re.I))
    if opens == 0:
        problems.append("no <style> block found — page would render unstyled")
    if closes != opens:
        problems.append(
            f"close-style count ({closes}) != open count ({opens}) — a stray "
            "literal close-style sequence inside CSS truncates the style element "
            "and leaks CSS as page text"
        )
    else:
        for i, (m_open, css, m_close) in enumerate(style_blocks(html)):
            if m_close is None:
                problems.append(f"style block #{i+1} never closes")
            elif "<" in css:
                problems.append(f"raw '<' inside CSS of style block #{i+1} — "
                                "risky inside a raw-text <style> element")

    inline = re.findall(r"<[a-zA-Z][^>]*\sstyle\s*=", html)
    if inline:
        problems.append(
            f"{len(inline)} inline style= attribute(s) found — the sanitizer strips "
            "these; convert them to classes in the <style> block first"
        )

    if re.search(r"<script\b", html, re.I):
        problems.append("<script> tag found — Canvas strips scripts; remove it")

    if page_url not in ALLOWED_PAGES:
        problems.append(f"page_url {page_url!r} is not one of the 10 existing pages")

    if problems:
        for p in problems:
            print(f"[FATAL] {p}")
        sys.exit(1)
    print(f"[ok] fragment passed pre-deploy validation "
          f"({len(html):,} bytes, {opens} style block(s))")


TAG_RE = re.compile(r"<([a-zA-Z][a-zA-Z0-9-]*)\b")


def tag_histogram(html: str) -> Counter:
    return Counter(t.lower() for t in TAG_RE.findall(html))


def verify_stored(sent: str, stored: str):
    """Post-deploy verification: style integrity + what the sanitizer changed."""
    ok = True

    sent_opens = len(STYLE_OPEN_RE.findall(sent))
    opens = len(STYLE_OPEN_RE.findall(stored))
    closes = len(re.findall(r"</style", stored, re.I))
    if opens != sent_opens or closes != sent_opens:
        print(f"[FAIL] stored body has {opens} <style> opens / {closes} closes "
              f"(sent {sent_opens}/{sent_opens})")
        ok = False
    else:
        # CSS leakage heuristic: rule-like text after the LAST close-style
        last = None
        for m in STYLE_CLOSE_RE.finditer(stored):
            last = m
        if last:
            tail = stored[last.end():]
            if re.search(r"[.#][\w-]+\s*\{[^{}<>]*:[^{}<>]*\}", tail[:4000]):
                print("[FAIL] CSS-like text found AFTER the last style block — "
                      "truncation/leak suspected")
                ok = False
        # the stylesheet is written using ONLY sanitizer-surviving properties,
        # so the stored CSS must be byte-identical to what we sent
        sent_css = list(style_blocks(sent))[0][1]
        stored_css = list(style_blocks(stored))[0][1]
        if sent_css != stored_css:
            print("[FAIL] CSS was modified by the sanitizer:")
            for a, b in zip(sent_css.split("\n"), stored_css.split("\n")):
                if a != b:
                    print(f"        sent:   {a[:120]}")
                    print(f"        stored: {b[:120]}")
            ok = False

    # every <img> must keep its src (the sanitizer strips disallowed protocols)
    sent_imgs = len(re.findall(r"<img\b", sent))
    stored_srcs = len(re.findall(r'<img[^>]+src="https?://', stored))
    if stored_srcs < sent_imgs:
        print(f"[FAIL] only {stored_srcs}/{sent_imgs} <img> tags kept an http(s) src")
        ok = False

    sent_tags, stored_tags = tag_histogram(sent), tag_histogram(stored)
    diff = {t: (sent_tags[t], stored_tags.get(t, 0))
            for t in sent_tags if stored_tags.get(t, 0) != sent_tags[t]}
    extra = {t: (0, stored_tags[t]) for t in stored_tags if t not in sent_tags}
    diff.update(extra)
    if diff:
        print("[warn] tag count changes after sanitization (sent -> stored):")
        for t, (a, b) in sorted(diff.items()):
            print(f"        <{t}>: {a} -> {b}")
        # any tag fully removed is a real problem for rendering
        if any(b == 0 for _, b in diff.values()):
            ok = False

    stripped_inline = (len(re.findall(r"\sstyle\s*=", sent))
                       - len(re.findall(r"\sstyle\s*=", stored)))
    if stripped_inline > 0:
        print(f"[FAIL] {stripped_inline} inline style attribute(s) were stripped")
        ok = False

    delta = len(stored) - len(sent)
    print(f"[info] size sent={len(sent):,}B stored={len(stored):,}B (delta {delta:+,}B)")
    return ok


def main():
    if not TOKEN:
        fail("CANVAS_TOKEN env var not set")
    if len(sys.argv) < 2:
        fail(f"usage: deploy_page.py <page_url> [--publish]\nknown pages: {', '.join(ALLOWED_PAGES)}")

    page_url = sys.argv[1]
    publish = "--publish" in sys.argv
    if page_url not in ALLOWED_PAGES:
        fail(f"page_url {page_url!r} not in the 10 existing pages — refusing (would create a new page)")

    frag_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fragments", f"{page_url}.html")
    if not os.path.exists(frag_path):
        fail(f"fragment not found: {frag_path}")
    with open(frag_path, "r", encoding="utf-8") as f:
        html = f.read()

    validate_fragment(html, page_url)

    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {TOKEN}"})
    api = f"{BASE_URL}/api/v1/courses/{COURSE_ID}/pages/{page_url}"

    # Confirm the page actually exists before PUT (upsert protection, belt & braces)
    r = s.get(api)
    if r.status_code != 200:
        fail(f"GET {api} -> {r.status_code}; page must already exist")
    print(f"[ok] target page exists: {r.json()['title']!r}")

    payload = {"wiki_page": {"body": html}}
    if publish:
        payload["wiki_page"]["published"] = True
    r = s.put(api, json=payload)
    if r.status_code != 200:
        fail(f"PUT failed: {r.status_code} {r.text[:500]}")
    print(f"[ok] deployed to {page_url!r}" + (" (published)" if publish else ""))

    stored = s.get(api).json().get("body") or ""
    if verify_stored(html, stored):
        print(f"[PASS] {page_url}: stored body verified clean")
    else:
        print(f"[FAIL] {page_url}: stored body has issues — inspect before continuing")
        sys.exit(2)


if __name__ == "__main__":
    main()
