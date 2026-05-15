#!/usr/bin/env python3
"""
Wipe all modules (and all quizzes) from the configured Canvas course, then import
DevLab/files/fhir_fundamentals_canvas_modules.json so only that structure remains.

Use only on a course dedicated to this FHIR content: deleting quizzes removes every
quiz in the course, not only FHIR-titled ones.

The FHIR JSON is submodule-only (external URLs); quizzes are cleared on wipe so no
legacy assessments remain in the course unless you re-add them in Canvas or JSON.
"""

import json
import sys
import time

from canvas_creator import CanvasAPI, CanvasConfig, CourseContentCreator


def load_canvas_config(path: str = "canvas_config.json") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)["canvas_config"]


def wipe_modules(api: CanvasAPI) -> None:
    modules = api.get_modules()
    print(f"[wipe] Found {len(modules)} module(s). Clearing prerequisites, then deleting…")
    for m in modules:
        mid = m["id"]
        try:
            api.update_module(mid, {"prerequisite_module_ids": []})
        except Exception as e:
            print(f"[wipe] warn: could not clear prerequisites on module {mid}: {e}")
        time.sleep(0.1)
    for m in sorted(modules, key=lambda x: -x.get("position", 0)):
        mid = m["id"]
        name = m.get("name", "")
        try:
            api.delete_module(mid)
            print(f"[wipe]   deleted module {mid}: {name}")
        except Exception as e:
            print(f"[wipe]   FAILED module {mid} ({name}): {e}")
        time.sleep(0.25)


def wipe_quizzes(api: CanvasAPI) -> None:
    quizzes = api.get_all_pages("quizzes")
    print(f"[wipe] Found {len(quizzes)} quiz(zes). Deleting…")
    for q in quizzes:
        qid = q["id"]
        title = q.get("title", "")
        try:
            api.delete_quiz(qid)
            print(f"[wipe]   deleted quiz {qid}: {title}")
        except Exception as e:
            print(f"[wipe]   FAILED quiz {qid} ({title}): {e}")
        time.sleep(0.2)


def main() -> int:
    config_path = sys.argv[1] if len(sys.argv) > 1 else "canvas_config.json"
    content_path = (
        sys.argv[2]
        if len(sys.argv) > 2
        else "DevLab/files/fhir_fundamentals_canvas_modules.json"
    )

    cfg = load_canvas_config(config_path)
    config = CanvasConfig(
        base_url=cfg["base_url"].rstrip("/"),
        api_token=cfg["api_token"],
        course_id=str(cfg["course_id"]),
    )
    api = CanvasAPI(config)

    course = api._make_request("GET", "")
    print(
        "[info] Course:",
        course.get("name"),
        "| id:",
        course.get("id"),
        "| base:",
        config.base_url,
    )

    wipe_modules(api)
    wipe_quizzes(api)

    remaining = api.get_modules()
    if remaining:
        print(f"[warn] {len(remaining)} module(s) still present; retrying delete…")
        wipe_modules(api)

    creator = CourseContentCreator(api)
    print(f"[deploy] Importing {content_path}…")
    results = creator.create_from_json(content_path)
    print("[deploy] Done. Modules created:", len(results.get("modules", [])))
    for m in results.get("modules", []):
        mod = m.get("module") or {}
        n = len(m.get("items") or [])
        print(f"         {mod.get('name')} — {n} new module item(s) linked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
