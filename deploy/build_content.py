#!/usr/bin/env python3
"""Assemble Canvas-ready pages: <style>(shared css)</style> + section body
   <sections dir>/<slug>.html  ->  <out dir>/<slug>.html

Usage:
  python3 deploy/build_content.py                       # default: content/sections -> content/pages
  python3 deploy/build_content.py --sections content/<course>/sections --out content/<course>/pages
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ap = argparse.ArgumentParser()
ap.add_argument("--css", default=os.path.join(ROOT, "content", "_shared.css"))
ap.add_argument("--sections", default=os.path.join(ROOT, "content", "sections"))
ap.add_argument("--out", default=os.path.join(ROOT, "content", "pages"))
args = ap.parse_args()

with open(args.css, encoding="utf-8") as f:
    css = f.read().strip()
if "</style" in css.lower():
    sys.exit("FATAL: literal '</style' inside the shared CSS (breaks Canvas)")

os.makedirs(args.out, exist_ok=True)
count = 0
for name in sorted(os.listdir(args.sections)):
    if not name.endswith(".html"):
        continue
    with open(os.path.join(args.sections, name), encoding="utf-8") as f:
        body = f.read().strip()
    page = "<style>\n%s\n</style>\n%s\n" % (css, body)
    with open(os.path.join(args.out, name), "w", encoding="utf-8") as f:
        f.write(page)
    print("  built %-46s %6d chars" % (os.path.join(os.path.basename(args.out), name), len(page)))
    count += 1
print("OK: %d page(s) built" % count)
