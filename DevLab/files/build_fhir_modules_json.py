#!/usr/bin/env python3
"""
Build DevLab/files/fhir_fundamentals_canvas_modules.json from HTML fragments.

- Loads shared CSS from html_fragments/fhir_lms_styles.css
- Loads submodule body from html_fragments/<slug>_inner.html when present
- Otherwise uses a minimal placeholder (same visual shell)
"""

from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRAG = ROOT / "html_fragments"
OUT = ROOT / "fhir_fundamentals_canvas_modules.json"


# Canvas renders the page title above the content body, so the leading <h2>
# inside each content-card duplicates it. Strip the first <h2> in each fragment.
_H2_STRIP = re.compile(r"(<div\s+class=\"content-card\"[^>]*>)\s*<h2[^>]*>.*?</h2>\s*", re.S)


def strip_duplicate_title(inner_body: str) -> str:
    return _H2_STRIP.sub(r"\1\n", inner_body, count=1)


def wrap_canvas_page(inner_body: str) -> str:
    css = (FRAG / "fhir_lms_styles.css").read_text(encoding="utf-8")
    return (
        f'<div id="fhir-lms-root" class="fhir-lms">\n'
        f"<style>\n{css}\n</style>\n"
        f"{strip_duplicate_title(inner_body).strip()}\n"
        f"</div>"
    )


def load_inner(slug: str, title: str) -> str:
    path = FRAG / f"{slug}_inner.html"
    if path.is_file():
        return path.read_text(encoding="utf-8")
    return (
        '<div class="content-card">'
        '<div class="highlight">'
        "<p>Learning content for this topic will appear here once the HTML fragment "
        "is added to the course content repository.</p>"
        "</div></div>"
    )


def page_item(title: str, slug: str, position: int) -> dict:
    inner = load_inner(slug, title)
    return {
        "type": "page",
        "title": title,
        "position": position,
        "published": True,
        "url": slug,
        "content": wrap_canvas_page(inner),
    }


MODULES_SPEC = [
    {
        "name": "Introduction",
        "position": 1,
        "published": True,
        "pages": [("Quick Recap", "quick_recap", 1)],
    },
    {
        "name": "Foundation",
        "position": 2,
        "published": True,
        "pages": [
            ("Data Types", "data_types", 1),
            ("Identifier", "identifier", 2),
        ],
    },
    {
        "name": "Terminology",
        "position": 3,
        "published": True,
        "pages": [
            ("Codeable Concepts", "codeable_concepts", 1),
            ("Code Systems", "code_systems", 2),
            ("Value Sets", "value_sets", 3),
        ],
    },
    {
        "name": "Resources & Relationships",
        "position": 4,
        "published": True,
        "pages": [
            ("Resources Overview", "resources_overview", 1),
            ("Resource Categories", "resource_categories", 2),
            ("Patient Resource", "patient_resource", 3),
            ("Practitioner Resource", "practitioner_resource", 4),
            ("PractitionerRole Resource", "practitionerrole_resource", 5),
            ("Organization Resource", "organization_resource", 6),
            ("Observation Resource", "observation_resource", 7),
            ("Appointment Resource", "appointment_resource", 8),
        ],
    },
    {
        "name": "References & Relationships",
        "position": 5,
        "published": True,
        "pages": [("References & Relationships", "references_relationships", 1)],
    },
    {
        "name": "Core Concepts",
        "position": 6,
        "published": True,
        "pages": [
            ("FHIR Interoperability", "fhir_interoperability", 1),
            ("FHIR Profiles", "fhir_profiles", 2),
            ("FHIR Extensions", "fhir_extensions", 3),
        ],
    },
    {
        "name": "Real-World Stories",
        "position": 7,
        "published": True,
        "pages": [("Dengue Fever Case", "dengue_fever_case", 1)],
    },
]


def main() -> None:
    modules = []
    for spec in MODULES_SPEC:
        items = [
            page_item(title, slug, pos) for title, slug, pos in spec["pages"]
        ]
        modules.append(
            {
                "name": spec["name"],
                "position": spec["position"],
                "published": spec["published"],
                "items": items,
            }
        )

    doc = {
        "previous_module_filename": None,
        "next_module_filename": None,
        "course_title": "FHIR Fundamentals — Data Types & Terminology",
        "notes": "Built by build_fhir_modules_json.py. Submodule bodies live in "
        "DevLab/files/html_fragments/<slug>_inner.html (see MODULES_SPEC slugs). "
        "Shared LMS styles: fhir_lms_styles.css (scoped #fhir-lms-root). "
        "Re-run the script after editing fragments, then deploy_fhir_clean.py.",
        "modules": modules,
    }
    OUT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(modules)} modules)")


if __name__ == "__main__":
    main()
