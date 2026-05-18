"""
Force-update every page in course117_content.json directly via the Canvas
pages API. Bypasses the module-item existence check in canvas_creator.py,
which incorrectly short-circuits page-content updates.

Also handles pagination when listing modules (the bare _make_request used by
canvas_creator only returns the first page).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, REPO_ROOT)

from canvas_creator import CanvasConfig, CanvasAPI  # noqa: E402


def main():
    config_path = os.path.join(REPO_ROOT, "canvas_config.json")
    content_path = os.path.join(HERE, "course117_content.json")

    with open(config_path, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)
    with open(content_path, "r", encoding="utf-8") as fh:
        content = json.load(fh)

    canvas_cfg = CanvasConfig(
        base_url=cfg["canvas_config"]["base_url"],
        api_token=cfg["canvas_config"]["api_token"],
        course_id=cfg["canvas_config"]["course_id"],
    )
    api = CanvasAPI(canvas_cfg)

    print(f"Updating pages on course {canvas_cfg.course_id} ({canvas_cfg.base_url})\n")

    # List ALL pages with pagination
    all_pages = api.get_all_pages("pages")
    pages_by_url = {p["url"]: p for p in all_pages}
    pages_by_title = {p["title"]: p for p in all_pages}

    updated = 0
    created = 0
    for module in content["modules"]:
        for item in module["items"]:
            if item["type"] != "page":
                continue
            url = item.get("url")
            title = item["title"]
            body = item["content"]

            existing = pages_by_url.get(url) or pages_by_title.get(title)
            payload = {
                "wiki_page": {
                    "title": title,
                    "body": body,
                    "published": True,
                }
            }
            if existing:
                page_url = existing["url"]
                api._make_request("PUT", f"pages/{page_url}", payload["wiki_page"]
                                  if False else payload)
                # Note: canvas_creator wraps in {'wiki_page': ...} already via PUT body
                print(f"  ✔ updated: {title}")
                updated += 1
            else:
                payload["wiki_page"]["url"] = url
                api.create_page(payload["wiki_page"])
                print(f"  ✚ created: {title}")
                created += 1

    print(f"\nDone. Updated: {updated}, Created: {created}")


if __name__ == "__main__":
    main()
