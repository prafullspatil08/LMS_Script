#!/usr/bin/env python3
"""Assemble Canvas-ready pages: <style>(shared css)</style> + section body
   content/sections/<slug>.html  ->  content/pages/<slug>.html
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_PATH = os.path.join(ROOT, "content", "_shared.css")
SRC = os.path.join(ROOT, "content", "sections")
OUT = os.path.join(ROOT, "content", "pages")

with open(CSS_PATH, encoding="utf-8") as f:
    css = f.read().strip()
if "</style" in css.lower():
    sys.exit("FATAL: literal '</style' inside the shared CSS (breaks Canvas)")

os.makedirs(OUT, exist_ok=True)
count = 0
for name in sorted(os.listdir(SRC)):
    if not name.endswith(".html"):
        continue
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        body = f.read().strip()
    page = "<style>\n%s\n</style>\n%s\n" % (css, body)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(page)
    print("  built content/pages/%-36s %6d chars" % (name, len(page)))
    count += 1
print("OK: %d page(s) built" % count)
