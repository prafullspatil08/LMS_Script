"""
Deploy Course 117 (US Healthcare Market Overview) to Canvas LMS.

Reads canvas config from canvas_config.json and the generated module JSON
from course117_content.json, then drives canvas_creator.CourseContentCreator
to create or update all 12 modules and their pages.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, REPO_ROOT)

from canvas_creator import CanvasConfig, CanvasAPI, CourseContentCreator  # noqa: E402


def main():
    config_path = os.path.join(REPO_ROOT, "canvas_config.json")
    content_path = os.path.join(HERE, "course117_content.json")

    with open(config_path, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)

    canvas_cfg = CanvasConfig(
        base_url=cfg["canvas_config"]["base_url"],
        api_token=cfg["canvas_config"]["api_token"],
        course_id=cfg["canvas_config"]["course_id"],
    )

    if not canvas_cfg.api_token or canvas_cfg.api_token.startswith("<"):
        print("ERROR: Set a real API token in canvas_config.json before deploying.")
        sys.exit(1)

    api = CanvasAPI(canvas_cfg)
    creator = CourseContentCreator(api)

    course = cfg.get("course_info", {})
    print(f"Deploying to Canvas course {canvas_cfg.course_id} on {canvas_cfg.base_url}")
    print(f"Course: {course.get('full_name', '(unknown)')}\n")

    results = creator.create_from_json(content_path)

    print("\n--- DEPLOYMENT SUMMARY ---")
    print(f"Modules created/updated: {len(results['modules'])}")
    print(f"Pages: {sum(len(r.get('items', [])) for r in results['modules'])}")
    print("Done.")


if __name__ == "__main__":
    main()
