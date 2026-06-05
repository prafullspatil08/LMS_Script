#!/usr/bin/env python3
"""Pre-deployment guards: catch HTML that Canvas's sanitizer will break.

Observed sanitizer behavior on the target Canvas instance:
  * <svg> elements are stripped entirely            -> convert to uploaded images
  * inline style="..." attributes are stripped       -> styling must live in <style> blocks
  * <style> blocks survive but are property-filtered:
      - font-weight, grid layout, @media rules, CSS custom properties
        (--x: / var()) are REMOVED
      - calc() and display:inline-block survive
  * a literal "</style" sequence inside CSS terminates the block early (FATAL:
    the rest of the page renders as garbage)
  * <script>, <link>, <meta> are stripped
  * course-file embeds (src/href containing /files/<id>) need verifier URLs
"""

import re

SEV_ERROR = "ERROR"
SEV_WARN = "WARN"

_STYLE_OPEN = re.compile(r"<style\b", re.I)
_STYLE_CLOSE = re.compile(r"</style", re.I)
_STYLE_BLOCK = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.I | re.S)

_BANNED_CSS = [
    (r"font-weight\s*:", "font-weight (use <strong>/<b> markup instead)"),
    (r"display\s*:\s*(?:inline-)?grid", "display:grid (use inline-block/flex layouts)"),
    (r"\bgrid-(?:template|area|column|row|gap|auto)[a-z-]*\s*:", "grid-* properties"),
    (r"@media\b", "@media rules (no responsive breakpoints survive)"),
    (r"--[A-Za-z][\w-]*\s*:", "CSS custom property definitions (--x:)"),
    (r"var\s*\(", "var() references"),
]

_FILE_LINK = re.compile(r"""(?:src|href)\s*=\s*["']([^"']*/files/\d+[^"']*)["']""", re.I)

MAX_BODY = 400_000  # chars — stay well under Canvas page-body limits


def _f(severity, code, message):
    return {"severity": severity, "code": code, "message": message}


def run_guards(html, source="content"):
    """Return a list of findings ({severity, code, message}) for one page body."""
    findings = []

    # --- fatal: '</style' inside CSS truncates the page ---
    opens = len(_STYLE_OPEN.findall(html))
    closes = len(_STYLE_CLOSE.findall(html))
    residue = _STYLE_BLOCK.sub("", html)
    if opens != closes or _STYLE_CLOSE.search(residue):
        findings.append(_f(SEV_ERROR, "style-close-in-css",
                           "unbalanced/embedded '</style' detected (%d opens vs %d closes) — "
                           "a literal '</style' inside CSS is FATAL in Canvas" % (opens, closes)))

    # --- svg gets stripped ---
    n_svg = len(re.findall(r"<svg\b", html, re.I))
    if n_svg:
        findings.append(_f(SEV_ERROR, "svg-stripped",
                           "%d <svg> element(s) present — Canvas strips SVG entirely. "
                           "Run deploy with --convert-svg to upload them as image files." % n_svg))

    # --- inline style attributes get stripped on this instance ---
    # (negative lookbehind: don't match svg presentation attrs like font-style=)
    n_inline = len(re.findall(r"""(?<![\w-])style\s*=\s*["']""", html, re.I))
    if n_inline:
        findings.append(_f(SEV_WARN, "inline-style-stripped",
                           "%d inline style=\"...\" attribute(s) — stripped by this Canvas "
                           "instance; move styling into a <style> block" % n_inline))

    # --- banned CSS properties inside <style> blocks ---
    css = "\n".join(m.group(1) for m in _STYLE_BLOCK.finditer(html))
    for pattern, label in _BANNED_CSS:
        hits = len(re.findall(pattern, css, re.I))
        if hits:
            findings.append(_f(SEV_WARN, "banned-css",
                               "%d use(s) of %s — removed by the sanitizer" % (hits, label)))

    # --- scripts (informational; the cleaner removes them pre-deploy) ---
    if re.search(r"<script\b", html, re.I):
        findings.append(_f(SEV_WARN, "script-present",
                           "<script> present — Canvas strips scripts; cleaner removes them"))

    # --- course-file embeds must carry verifier tokens ---
    missing_verifier = [u for u in _FILE_LINK.findall(html) if "verifier=" not in u]
    if missing_verifier:
        findings.append(_f(SEV_WARN, "file-link-no-verifier",
                           "%d course-file link(s) without verifier= token (may render "
                           "broken for students): %s"
                           % (len(missing_verifier), ", ".join(missing_verifier[:3]))))

    # --- size sanity ---
    if len(html) > MAX_BODY:
        findings.append(_f(SEV_WARN, "body-too-large",
                           "body is %d chars (> %d) — consider splitting the page"
                           % (len(html), MAX_BODY)))

    for f in findings:
        f["source"] = source
    return findings


def worst_severity(findings):
    if any(f["severity"] == SEV_ERROR for f in findings):
        return SEV_ERROR
    if findings:
        return SEV_WARN
    return None
