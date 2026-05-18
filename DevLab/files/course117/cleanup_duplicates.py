"""
Find and remove duplicate modules on Canvas course (e.g., duplicate
Acronyms / References created by an earlier redeploy that didn't paginate
the existing-modules list).

Keeps the OLDEST module per name (lowest id) and deletes newer duplicates.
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
    with open(config_path, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)

    canvas_cfg = CanvasConfig(
        base_url=cfg["canvas_config"]["base_url"],
        api_token=cfg["canvas_config"]["api_token"],
        course_id=cfg["canvas_config"]["course_id"],
    )
    api = CanvasAPI(canvas_cfg)

    modules = api.get_modules()
    print(f"Found {len(modules)} modules on course {canvas_cfg.course_id}\n")

    by_name = {}
    for m in modules:
        by_name.setdefault(m["name"], []).append(m)

    deletions = []
    for name, mods in by_name.items():
        if len(mods) > 1:
            mods.sort(key=lambda x: x["id"])
            keep = mods[0]
            for dup in mods[1:]:
                deletions.append((name, keep["id"], dup["id"]))

    if not deletions:
        print("No duplicates found.")
        return

    for name, keep_id, dup_id in deletions:
        print(f"  ✂ deleting duplicate '{name}' id={dup_id} (keeping {keep_id})")
        api._make_request("DELETE", f"modules/{dup_id}")

    print(f"\nRemoved {len(deletions)} duplicate module(s).")


if __name__ == "__main__":
    main()
