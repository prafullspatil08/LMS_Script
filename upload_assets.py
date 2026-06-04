#!/usr/bin/env python3
"""
Upload assets/*.svg to Canvas course files (folder: smart-on-fhir-assets)
and record file IDs + embeddable URLs in assets/file_ids.json.

Usage: CANVAS_TOKEN=... python3 upload_assets.py
Idempotent: re-running overwrites files with the same name (on_duplicate).
"""

import json
import os
import sys

import requests

BASE_URL = os.environ.get("CANVAS_BASE_URL", "https://lms.mindbowser.com")
COURSE_ID = os.environ.get("CANVAS_COURSE_ID", "124")
TOKEN = os.environ.get("CANVAS_TOKEN")
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FOLDER = "smart-on-fhir-assets"

if not TOKEN:
    print("[FATAL] CANVAS_TOKEN env var not set")
    sys.exit(1)

s = requests.Session()
s.headers.update({"Authorization": f"Bearer {TOKEN}"})


def upload_one(path: str) -> dict:
    name = os.path.basename(path)
    size = os.path.getsize(path)
    # step 1: tell Canvas about the file
    r = s.post(
        f"{BASE_URL}/api/v1/courses/{COURSE_ID}/files",
        data={
            "name": name,
            "size": size,
            "content_type": "image/svg+xml",
            "parent_folder_path": FOLDER,
            "on_duplicate": "overwrite",
        },
    )
    r.raise_for_status()
    pre = r.json()
    upload_url = pre["upload_url"]
    params = pre.get("upload_params", {})

    # step 2: POST the bytes (no auth header; params first, file last)
    with open(path, "rb") as f:
        up = requests.post(
            upload_url,
            data=params,
            files={"file": (name, f, "image/svg+xml")},
            allow_redirects=False,
        )
    # step 3: confirm
    if up.status_code in (301, 302, 303):
        conf = s.get(up.headers["Location"])
        conf.raise_for_status()
        info = conf.json()
    else:
        up.raise_for_status()
        info = up.json()
    att = info.get("attachment", info)
    return {"id": att["id"],
            "url": f"{BASE_URL}/courses/{COURSE_ID}/files/{att['id']}/preview"}


def main():
    needed_path = os.path.join(ASSETS, "needed.json")
    if not os.path.exists(needed_path):
        print("[FATAL] assets/needed.json missing — run build_fragments.py extract")
        sys.exit(1)
    with open(needed_path) as f:
        needed = json.load(f)

    out = {}
    for fn in sorted(needed):
        path = os.path.join(ASSETS, fn)
        if not os.path.exists(path):
            print(f"[FATAL] missing asset file {fn}")
            sys.exit(1)
        info = upload_one(path)
        out[fn] = info
        print(f"[up] {fn} -> file {info['id']}")

    with open(os.path.join(ASSETS, "file_ids.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"[done] {len(out)} files uploaded; ids in assets/file_ids.json")

    # smoke-check one URL serves SVG bytes
    probe = next(iter(out.values()))
    r = s.get(probe["url"], allow_redirects=True)
    print(f"[check] GET {probe['url']} -> {r.status_code} "
          f"{r.headers.get('Content-Type','?')} ({len(r.content)}B)")


if __name__ == "__main__":
    main()
