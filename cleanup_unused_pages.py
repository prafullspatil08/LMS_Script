#!/usr/bin/env python3
"""Delete Canvas wiki pages in the configured course that are not linked from any module item."""

import json
import sys
import time

from canvas_creator import CanvasAPI, CanvasConfig


def main() -> int:
    cfg = json.load(open("canvas_config.json"))["canvas_config"]
    api = CanvasAPI(CanvasConfig(
        base_url=cfg["base_url"].rstrip("/"),
        api_token=cfg["api_token"],
        course_id=str(cfg["course_id"]),
    ))

    modules = api.get_modules()
    linked_urls = set()
    for m in modules:
        for it in api.get_module_items(m["id"]):
            if it.get("type") == "Page" and it.get("page_url"):
                linked_urls.add(it["page_url"])

    pages = api.get_all_pages("pages")
    print(f"[info] {len(pages)} page(s) total, {len(linked_urls)} linked from modules")

    unused = [p for p in pages if p.get("url") not in linked_urls]

    if not unused:
        print("[info] No unused pages.")
        return 0

    print(f"\n[plan] {len(unused)} unused page(s) will be deleted:")
    for p in unused:
        print(f"  - {p.get('title')!r}  (url: {p.get('url')})")

    if "--dry-run" in sys.argv:
        print("\n[dry-run] No changes made.")
        return 0

    print("\n[delete] Deleting…")
    for p in unused:
        url = p["url"]
        try:
            api._make_request("DELETE", f"pages/{url}")
            print(f"  deleted: {p.get('title')}")
        except Exception as e:
            print(f"  FAILED: {p.get('title')} -> {e}")
        time.sleep(0.2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
