#!/usr/bin/env python3
"""
Build Canvas-ready page fragments from repaired source sections.

The lms.mindbowser.com sanitizer (probed June 2026, course 124):
  - strips ALL <svg> elements                  -> icons/diagrams become uploaded
                                                  .svg files referenced by <img>
  - strips inline style="..." attributes       -> classes only
  - filters CSS property-by-property; DEAD: gap, flex-*/grid-* details,
    --var declarations, font-weight, border-radius, box-shadow, letter-spacing,
    box-sizing, aspect-ratio, @media blocks, !important, url(data:...), filter,
    opacity, column-count
    ALIVE: display (incl. flex/grid/table/inline-block), calc(), color,
    background(-color), border*, width/min/max, height, overflow*, margin/padding
    (incl. negative), line-height, vertical-align, white-space, text-align,
    font-family/size, position, float, border-spacing, child/nth/sibling selectors
  - keeps <img> but strips data: src           -> real course-file URLs only
  - a literal close-style sequence inside CSS is fatal (truncates the element)

Usage:
  python3 build_fragments.py extract   # write assets/*.svg + assets/needed.json
  python3 build_fragments.py build     # needs assets/file_ids.json from upload_assets.py
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")
OUT = os.path.join(HERE, "fragments")
ASSETS = os.path.join(HERE, "assets")

BASE_URL = os.environ.get("CANVAS_BASE_URL", "https://lms.mindbowser.com")
COURSE_ID = os.environ.get("CANVAS_COURSE_ID", "124")

SECTION_TO_PAGE = {
    "section-1": "introduction-and-context",
    "section-2": "what-is-smart-on-fhir",
    "section-3": "core-standards-deep-dive",
    "section-4": "smart-configuration-and-discovery",
    "section-8": "smart-scopes-and-permissions",
    "section-10": "smart-launch",
    "section-5": "standalone-launch",
    "section-6": "embed-launch-ehr-launch",
    "section-7": "backend-launch",
    "section-9": "healthconnect-integration-module",
}

MERMAID_META = {
    "section-5": ("mermaid-standalone", "Standalone launch sequence diagram"),
    "section-6": ("mermaid-embed-launch", "Embed (EHR) launch sequence diagram"),
    "section-7": ("mermaid-backend", "Backend services launch sequence diagram"),
}

# palette (literal — CSS variables are stripped by the sanitizer)
TEAL = "#38b8b3"
PURPLE = "#7234ae"
RED = "#ef4444"
DARKRED = "#b91c1c"
GREEN = "#22c55e"
BLUE = "#3b82f6"
AMBER = "#d97706"
SLATE = "#1e293b"

STYLE_COLOR = {
    "color: #22c55e;": GREEN, "color:#22c55e;": GREEN,
    "color: #ef4444;": RED, "color:#ef4444;": RED,
    "color: #38b8b3;": TEAL,
    "color: #7234ae;": PURPLE,
    "color: #3b82f6;": BLUE,
    "color: var(--color-primary);": TEAL,
    "color: var(--color-secondary);": PURPLE,
    "color: var(--color-danger);": RED,
}


def h3_style_color(style_val: str) -> str:
    if "var(--color-primary)" in style_val: return TEAL
    if "var(--color-secondary)" in style_val: return PURPLE
    if "var(--color-danger)" in style_val: return RED
    if "#b91c1c" in style_val: return DARKRED
    if "#3b82f6" in style_val: return BLUE
    return SLATE


# ---------------------------------------------------------------- inline styles
STYLE_CLASS_MAP = {
    "margin-bottom: 32px;": "mb32",
    "margin-bottom: 24px;": "mb24",
    "margin-bottom: 16px;": "mb16",
    "margin-bottom: 12px;": "mb12",
    "margin-bottom: 8px;": "mb8",
    "margin-top: 48px;": "mt48",
    "margin-top: 32px;": "mt32",
    "margin-top: 24px;": "mt24",
    "margin-top: 16px;": "mt16",
    "margin-top: 12px;": "mt12",
    "margin-top: 8px;": "mt8",
    "margin-top: 0;": "mt0",
    "margin-top:0;": "mt0",
    "margin: 0;": "m0",
    "margin:0;": "m0",
    "margin-top: 12px; margin-bottom: 8px;": "mt12 mb8",
    "margin-top: 12px; margin-bottom: 0;": "mt12 mb0",
    "margin: 16px 0 0 0;": "cb-flush16",
    "margin: 12px 0 0 0;": "cb-flush12",
    "margin: 8px 0 0 0;": "cb-flush8",
    "margin: 0; font-size: 1rem;": "m0 fs1",
    "margin: 8px 0 0 0; color: var(--color-text-muted);": "answer",
    "text-align: left;": "tl",
    "text-align:left;": "tl",
    "text-align: left; padding: 0;": "",
    "padding: 0; margin-top: 8px;": "mt8",
    "padding: 0; margin: 0;": "m0",
    "text-align: left; padding: 20px 24px;": "tl",
    "margin-bottom: 8px; display: block; text-align: left;": "",
    "margin-bottom: 8px; display: block;": "",
    "display:block; padding: 8px 12px;": "",
    "display:block; padding: 8px 12px; background: rgba(239,68,68,0.04); border-color: rgba(239,68,68,0.15);": "hl-red",
    "color: #22c55e;": "i-green",
    "color:#22c55e;": "i-green",
    "color: #ef4444;": "i-red",
    "color:#ef4444;": "i-red",
    "color: #38b8b3;": "i-teal",
    "color: #7234ae;": "i-purple",
    "color: #3b82f6;": "i-blue",
    "color: #b91c1c;": "h-red",
    "color: #ef4444; font-weight: 600;": "i-red",
    "color: #7234ae; font-weight: 600;": "i-purple",
    "color: #3b82f6; font-weight: 600;": "i-blue",
    "color: var(--color-primary);": "c-primary",
    "color: var(--color-secondary);": "c-secondary",
    "color: var(--color-danger);": "c-danger",
    "color: var(--color-text-muted);": "t-muted",
    "color: var(--color-danger); margin-top:0;": "c-danger mt0",
    "color: var(--color-secondary); margin-top:0;": "c-secondary mt0",
    "color: var(--color-primary); margin-top:0;": "c-primary mt0",
    "margin-top: 0; color: var(--color-primary);": "mt0 c-primary",
    "margin-top: 0; color: var(--color-secondary);": "mt0 c-secondary",
    "margin-top: 0; color: var(--color-danger);": "mt0 c-danger",
    "margin-top:0; color: var(--color-primary);": "mt0 c-primary",
    "margin-top:0; color: var(--color-secondary);": "mt0 c-secondary",
    "margin-top: 8px; color: #b91c1c;": "mt8 h-red",
    "margin-top: 8px; color: var(--color-primary);": "mt8 c-primary",
    "margin-top: 0; color: #b91c1c;": "mt0 h-red",
    "background: rgba(239, 68, 68, 0.04); border-color: rgba(239, 68, 68, 0.25);": "card-red",
    "background: rgba(56, 184, 179, 0.04);": "card-teal",
    "text-align: left; background: rgba(239,68,68,0.03); border-color: rgba(239,68,68,0.2);": "tl card-red",
    "text-align: left; background: rgba(56,184,179,0.03); border-color: rgba(56,184,179,0.25);": "tl card-teal",
    "text-align:left; background: rgba(56,184,179,0.03); border-color: rgba(56,184,179,0.25);": "tl card-teal",
    "text-align:left; background: rgba(114,52,174,0.03); border-color: rgba(114,52,174,0.2);": "tl card-purple",
    "margin-top: 16px; padding: 12px 16px; background: rgba(56,184,179,0.06); border-radius: 8px; border: 1px solid rgba(56,184,179,0.2);": "chip chip-teal",
    "margin-top: 16px; padding: 12px 16px; background: rgba(114,52,174,0.06); border-radius: 8px; border: 1px solid rgba(114,52,174,0.2);": "chip chip-purple",
    "margin-top: 16px; padding: 12px; background: rgba(239,68,68,0.06); border-radius: 8px; border: 1px solid rgba(239,68,68,0.15);": "chip chip-red",
    "margin-top: 16px; padding: 12px; background: rgba(56,184,179,0.06); border-radius: 8px; border: 1px solid rgba(56,184,179,0.2);": "chip chip-teal",
    "grid-template-columns: 1fr; gap: 12px;": "grid-1",
    "background-color: #f1f5f9; border: 1px solid #cbd5e1; word-wrap: break-word; color: #334155; margin-top: 24px; margin-bottom: 24px;": "jwt-demo",
    "width:100%; font-size: 0.78em; margin-top:10px; border-collapse: collapse;": "claims claims-red",
    "width:100%; font-size: 0.73em; margin-top:10px; border-collapse: collapse;": "claims claims-purple",
    "border-bottom: 1px solid #fca5a5;": "",
    "border-bottom: 1px solid #d8b4fe;": "",
    "padding:4px 6px; font-weight:600; color:#b91c1c; width:35%;": "k",
    "padding:4px 6px; font-weight:600; color:#b91c1c;": "k",
    "padding:4px 6px; color:#7f1d1d;": "",
    "padding:4px 6px; font-weight:600; color:#7234ae; width:30%;": "k",
    "padding:4px 6px; font-weight:600; color:#7234ae;": "k",
    "padding:4px 6px; color:#581c87;": "",
    "font-size: 0.75rem; font-weight: 500; color: #9ca3af; margin-left: 8px;": "vtag",
    "display: none;": "hidden",
}

# ------------------------------------------------------------------------- CSS
# Only sanitizer-surviving properties below. Keep it that way: the deploy
# verifier asserts the stored CSS is byte-identical to what we send.
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
CSS = f"""\
.sof{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;color:#334155;line-height:1.65;font-size:16px;max-width:1000px;margin:0 auto;padding:4px 2px 24px;}}
.sof h1{{font-size:1.8rem;color:#0f172a;margin:6px 0 12px;line-height:1.3;}}
.sof h1 img.fi{{width:29px;height:29px;vertical-align:-5px;margin-right:10px;}}
.sof .lead{{font-size:1.08rem;color:#64748b;margin:0 0 30px;}}
.sof h3{{font-size:1.26rem;color:#1e293b;margin:36px 0 14px;}}
.sof h3 img.fi{{width:20px;height:20px;vertical-align:-3px;margin-right:6px;}}
.sof h4{{font-size:1.04rem;color:#334155;margin:28px 0 10px;}}
.sof p{{margin:0 0 16px;}}
.sof img.fi{{width:18px;height:18px;vertical-align:-3px;border:0;}}
.sof code{{font-family:{MONO};font-size:.86em;background:#eef2f7;color:#0f172a;padding:2px 6px;}}
.sof pre{{margin:0;}}
.sof pre code{{background:none;color:inherit;padding:0;font-size:inherit;}}
.sof .table-scroll{{overflow-x:auto;margin:0 0 26px;border:1px solid #e2e8f0;}}
.sof table.ref-table{{width:100%;border-collapse:collapse;font-size:.92rem;min-width:640px;margin:0;}}
.sof .ref-table th{{background:#f1f5f9;color:#0f172a;text-align:left;padding:12px 14px;border-bottom:2px solid #e2e8f0;}}
.sof .ref-table td{{padding:11px 14px;border-bottom:1px solid #e2e8f0;vertical-align:top;}}
.sof .ref-table tbody tr:nth-child(even){{background:#fafbfd;}}
.sof .ref-table tr:last-child td{{border-bottom:0;}}
.sof .feature-grid{{margin:20px 0 26px;}}
.sof .feature-card{{display:inline-block;vertical-align:top;width:calc(33.33% - 56px);min-width:262px;background:#fff;border:1px solid #e2e8f0;padding:18px 20px;margin:0 8px 16px 0;text-align:center;}}
.sof .g2>.feature-card{{width:calc(50% - 58px);}}
.sof .g1>.feature-card{{width:calc(100% - 52px);}}
.sof .feature-card>img.fi{{width:26px;height:26px;}}
.sof .feature-card h3{{margin:10px 0;font-size:1.05rem;}}
.sof .feature-card p{{font-size:.93rem;margin:0 0 12px;}}
.sof .feature-card .code-block{{text-align:left;}}
.sof .feature-card .code-block pre{{font-size:.76rem;}}
.sof .tl{{text-align:left;}}
.sof .card-red{{background:#fdf3f3;border-color:#f5c6c6;}}
.sof .card-teal{{background:#f2faf9;border-color:#bce5e3;}}
.sof .card-purple{{background:#f7f3fa;border-color:#ddcdeb;}}
.sof .benefits-list{{list-style:none;padding:0;margin:8px 0;text-align:left;}}
.sof .benefits-list li{{padding:7px 2px;font-size:.92rem;}}
.sof .benefits-list img.fi{{width:17px;height:17px;margin-right:7px;}}
.sof .hl-red{{background:#fdf0f0;border:1px solid #f8d3d3;padding:8px 12px;margin-top:4px;}}
.sof .callout{{border:1px solid;padding:14px 16px;margin:20px 0 28px;}}
.sof .callout img.callout-icon{{width:22px;height:22px;vertical-align:top;margin:2px 0 0;}}
.sof .callout-content{{display:inline-block;width:calc(100% - 42px);vertical-align:top;margin-left:12px;font-size:.95rem;}}
.sof .callout.tip{{background:#eef8f8;border-color:#a9dedb;}}
.sof .callout.warning{{background:#fdf5e7;border-color:#f0d09b;}}
.sof .code-block{{background:#1e293b;border:1px solid #0f172a;margin:18px 0 26px;overflow:hidden;}}
.sof .code-header{{background:#0f172a;color:#94a3b8;font-family:{MONO};font-size:.78rem;padding:8px 14px;}}
.sof .code-block pre{{padding:16px;overflow-x:auto;color:#e2e8f0;font-family:{MONO};font-size:.83rem;line-height:1.6;}}
.sof .code-block code{{background:none;color:inherit;padding:0;}}
.sof .token.comment{{color:#8d9bb3;}}
.sof .token.string,.sof .token.template-string,.sof .token.regex{{color:#7ec699;}}
.sof .token.keyword{{color:#cc99cd;}}
.sof .token.punctuation{{color:#cbd5e1;}}
.sof .token.operator{{color:#67cdcc;}}
.sof .token.number,.sof .token.boolean,.sof .token.constant{{color:#f08d49;}}
.sof .token.property,.sof .token.literal-property,.sof .token.class-name{{color:#f8c555;}}
.sof .token.function{{color:#6196cc;}}
.sof .token.parameter{{color:#e2e8f0;}}
.sof .token.interpolation-punctuation{{color:#e2777a;}}
.sof .jwt-demo{{background:#f1f5f9;border:1px solid #cbd5e1;color:#334155;padding:16px 18px;margin:24px 0;font-family:{MONO};font-size:.85rem;}}
.sof table.claims{{width:100%;border-collapse:collapse;margin-top:10px;font-size:.8em;}}
.sof .claims td{{padding:4px 6px;vertical-align:top;}}
.sof .claims td.k{{white-space:nowrap;}}
.sof .claims-red td{{color:#7f1d1d;border-bottom:1px solid #fca5a5;}}
.sof .claims-red td.k{{color:#b91c1c;width:35%;}}
.sof .claims-red tr:last-child td{{border-bottom:0;}}
.sof .claims-purple td{{color:#581c87;border-bottom:1px solid #d8b4fe;}}
.sof .claims-purple td.k{{color:#7234ae;width:30%;}}
.sof .claims-purple tr:last-child td{{border-bottom:0;}}
.sof .chip{{margin-top:16px;padding:12px 16px;font-size:.92rem;}}
.sof .chip-teal{{background:#eef8f8;border:1px solid #c3e6e4;}}
.sof .chip-purple{{background:#f5f0f9;border:1px solid #ddcdeb;}}
.sof .chip-red{{background:#fdf0f0;border:1px solid #f8d3d3;}}
.sof .c-primary{{color:#38b8b3;}}
.sof .c-secondary{{color:#7234ae;}}
.sof .c-danger{{color:#ef4444;}}
.sof .h-red{{color:#b91c1c;}}
.sof .i-green{{color:#22c55e;}}
.sof .i-red{{color:#ef4444;}}
.sof .i-teal{{color:#38b8b3;}}
.sof .i-purple{{color:#7234ae;}}
.sof .i-blue{{color:#3b82f6;}}
.sof .t-muted{{color:#64748b;}}
.sof .vtag{{font-size:.75rem;color:#9ca3af;margin-left:8px;}}
.sof .answer{{margin:8px 0 0;color:#64748b;}}
.sof .fs1{{font-size:1rem;}}
.sof .ref-divider{{height:1px;background:#e2e8f0;margin:40px 0;}}
.sof .hidden{{display:none;}}
.sof .m0{{margin:0;}}
.sof .mt0{{margin-top:0;}}
.sof .mt8{{margin-top:8px;}}
.sof .mt12{{margin-top:12px;}}
.sof .mt16{{margin-top:16px;}}
.sof .mt24{{margin-top:24px;}}
.sof .mt32{{margin-top:32px;}}
.sof .mt48{{margin-top:48px;}}
.sof .mb0{{margin-bottom:0;}}
.sof .mb8{{margin-bottom:8px;}}
.sof .mb12{{margin-bottom:12px;}}
.sof .mb16{{margin-bottom:16px;}}
.sof .mb24{{margin-bottom:24px;}}
.sof .mb32{{margin-bottom:32px;}}
.sof .cb-flush16{{margin:16px 0 0;}}
.sof .cb-flush12{{margin:12px 0 0;}}
.sof .cb-flush8{{margin:8px 0 0;}}
.sof .diagram-container{{border:1px solid #e2e8f0;background:#fff;padding:12px;margin:18px 0 30px;overflow-x:auto;}}
.sof img.mmd{{width:1500px;max-width:1500px;border:0;display:block;}}
.sof img.mmd-sm{{width:1240px;max-width:1240px;}}
"""

TAG_RE = re.compile(r"<[a-zA-Z][^>]*>")
STYLE_ATTR_RE = re.compile(r'\sstyle="([^"]*)"')
CLASS_ATTR_RE = re.compile(r'class="([^"]*)"')

ICON_SVG_RE = re.compile(
    r'<svg[^>]*?class="feather feather-([a-z0-9-]+)( callout-icon)?"'
    r'(?:\s+style="([^"]*)")?[^>]*>([\s\S]*?)</svg>'
)

needed_icons = {}   # (name, color) -> inner markup
icon_inner = {}     # name -> inner markup


def slug(color: str) -> str:
    return color.lstrip("#")


def icon_filename(name: str, color: str) -> str:
    return f"fi-{name}-{slug(color)}.svg"


class Builder:
    def __init__(self, file_ids):
        self.file_ids = file_ids  # filename -> {"id":..,"url":..}
        self.unmapped = []

    def img_for(self, name, color, extra_class="", size=18):
        fn = icon_filename(name, color)
        needed = needed_icons.setdefault((name, color), icon_inner.get(name))
        if self.file_ids is None:
            url = f"__ASSET__{fn}"
        else:
            if fn not in self.file_ids:
                print(f"[FATAL] no uploaded file for {fn}")
                sys.exit(1)
            url = self.file_ids[fn]["url"]
        cls = ("fi " + extra_class).strip()
        return (f'<img class="{cls}" src="{url}" alt="" '
                f'width="{size}" height="{size}">')

    # ------------------------------------------------------- svg -> img passes
    def replace_icons(self, s: str) -> str:
        # collect inner markup per icon name (first occurrence wins)
        for m in ICON_SVG_RE.finditer(s):
            icon_inner.setdefault(m.group(1), m.group(4))

        # PASS B: callout icons (color from callout flavor)
        def cb(m):
            head, flavor, name = m.group(1), m.group(2), m.group(3)
            color = TEAL if flavor == "tip" else AMBER
            return head + self.img_for(name, color, "callout-icon", 22)
        s = re.sub(
            r'(<div class="callout (tip|warning)"[^>]*>\s*)'
            r'<svg[^>]*?class="feather feather-([a-z0-9-]+) callout-icon"[^>]*>[\s\S]*?</svg>',
            cb, s)

        # PASS A: explicitly styled icons
        def styled(m):
            name, extra, style_val, inner = m.groups()
            if style_val is None:
                return m.group(0)  # handled by contextual passes
            color = STYLE_COLOR.get(style_val) or STYLE_COLOR.get(style_val.strip())
            if color is None:
                self.unmapped.append(f"icon style {style_val!r}")
                return m.group(0)
            icon_inner.setdefault(name, inner)
            return self.img_for(name, color, (extra or "").strip())
        s = ICON_SVG_RE.sub(styled, s)

        # PASS C: h1 icons
        s = re.sub(
            r'(<h1[^>]*>\s*)<svg[^>]*?class="feather feather-([a-z0-9-]+)"[^>]*>[\s\S]*?</svg>',
            lambda m: m.group(1) + self.img_for(m.group(2), TEAL, size=29), s)

        # PASS D: icons inside colored h3 headings (inherit the heading color)
        def h3s(m):
            color = h3_style_color(m.group(2))
            return m.group(1) + self.img_for(m.group(3), color, size=20)
        s = re.sub(
            r'(<h3 style="([^"]*)"[^>]*>\s*)<svg[^>]*?class="feather feather-([a-z0-9-]+)"[^>]*>[\s\S]*?</svg>',
            h3s, s)

        # PASS E: icons in plain h3 headings
        s = re.sub(
            r'(<h3>\s*)<svg[^>]*?class="feather feather-([a-z0-9-]+)"[^>]*>[\s\S]*?</svg>',
            lambda m: m.group(1) + self.img_for(m.group(2), SLATE, size=20), s)

        # PASS F: feature-card top icons
        s = re.sub(
            r'("feature-card[^"]*"[^>]*>\s*)<svg[^>]*?class="feather feather-([a-z0-9-]+)"[^>]*>[\s\S]*?</svg>',
            lambda m: m.group(1) + self.img_for(m.group(2), TEAL, size=26), s)

        # PASS G: anything left (un-styled list icons etc.)
        s = re.sub(
            r'<svg[^>]*?class="feather feather-([a-z0-9-]+)"[^>]*>[\s\S]*?</svg>',
            lambda m: self.img_for(m.group(1), TEAL), s)
        return s

    def replace_mermaid(self, s: str, section: str) -> str:
        meta = MERMAID_META.get(section)
        if not meta:
            return s
        name, alt = meta
        fn = f"{name}.svg"
        small = ' mmd-sm' if section == "section-7" else ''
        if self.file_ids is None:
            url = f"__ASSET__{fn}"
        else:
            if fn not in self.file_ids:
                print(f"[FATAL] no uploaded file for {fn}")
                sys.exit(1)
            url = self.file_ids[fn]["url"]
        repl = (f'<div class="mermaid"><img class="mmd{small}" src="{url}" '
                f'alt="{alt}"></div>')
        out, n = re.subn(
            r'<div class="mermaid" data-processed="true"><svg[\s\S]*?</svg></div>',
            repl, s)
        if n != 1:
            print(f"[FATAL] {section}: expected 1 mermaid block, replaced {n}")
            sys.exit(1)
        return out

    # ------------------------------------------------------------ inline style
    def map_tag_styles(self, m: re.Match) -> str:
        tag = m.group(0)
        sm = STYLE_ATTR_RE.search(tag)
        if not sm:
            return tag
        val = sm.group(1)
        key = val if val in STYLE_CLASS_MAP else val.strip()
        if key not in STYLE_CLASS_MAP:
            self.unmapped.append(val)
            return tag
        classes = STYLE_CLASS_MAP[key]
        tag = STYLE_ATTR_RE.sub("", tag, count=1)
        if classes:
            cm = CLASS_ATTR_RE.search(tag)
            if cm:
                merged = (cm.group(1) + " " + classes).strip()
                tag = tag[:cm.start()] + f'class="{merged}"' + tag[cm.end():]
            else:
                tag = re.sub(r"^<([a-zA-Z][a-zA-Z0-9-]*)",
                             rf'<\1 class="{classes}"', tag, count=1)
        return tag

    # ------------------------------------------------------------------- build
    def build_one(self, section: str) -> str:
        with open(os.path.join(SRC, f"{section}.html"), encoding="utf-8") as f:
            s = f.read()

        # SPA navigation out (Canvas modules provide prev/next)
        s = re.sub(r'<div class="page-navigation"[\s\S]*?</section>', "</section>", s)
        s = re.sub(r"<section\b[^>]*>", '<div class="page-section">', s, count=1)
        s = s.replace("</section>", "</div>")

        s = self.replace_mermaid(s, section)
        s = self.replace_icons(s)

        if re.search(r"<svg\b", s):
            print(f"[FATAL] {section}: an <svg> survived icon replacement")
            sys.exit(1)

        s = TAG_RE.sub(self.map_tag_styles, s)
        if self.unmapped:
            print(f"[FATAL] {section}: unmapped inline styles:")
            for v in sorted(set(self.unmapped)):
                print(f"    {v!r}")
            sys.exit(1)

        # font-weight is sanitized away -> bold must be semantic
        s = re.sub(r'(<td class="k">)([\s\S]*?)(</td>)', r"\1<strong>\2</strong>\3", s)
        s = re.sub(r'(<span class="i-(?:red|purple|blue)">)(Header|Payload|Signature)(</span>)',
                   r"\1<strong>\2</strong>\3", s)

        # responsive table wrapper
        s = re.sub(r'(<table class="ref-table[^"]*"[^>]*>[\s\S]*?</table>)',
                   r'<div class="table-scroll">\1</div>', s)

        # grid column-count classes (g2 = two cards, g1 = stacked)
        def grid_cls(m):
            tag, body = m.group(1), m.group(2)
            n = body.count('class="feature-card')
            cm = CLASS_ATTR_RE.search(tag)
            cls = cm.group(1)
            if "grid-1" in cls:
                extra = "g1"
            elif n == 2:
                extra = "g2"
            else:
                extra = ""
            if extra:
                tag = tag[:cm.start()] + f'class="{cls} {extra}"' + tag[cm.end():]
            return tag + body + "</div>"
        # match each feature-grid div with its direct content (grids contain
        # nested divs, so count cards between this grid tag and its closer by
        # scanning balanced divs)
        s = self.annotate_grids(s)

        body = f"<style>\n{CSS}</style>\n<div class=\"sof\">\n{s.strip()}\n</div>"

        # guards (see canvas-sanitizer-behavior memory — keep these)
        if len(re.findall(r"<style\b", body, re.I)) != 1 or len(re.findall(r"</style", body, re.I)) != 1:
            print(f"[FATAL] {section}: expected exactly one style block")
            sys.exit(1)
        if re.search(r'\sstyle\s*=', body):
            print(f"[FATAL] {section}: style= attribute survived the build")
            sys.exit(1)
        if re.search(r"<script\b|<link\b", body, re.I):
            print(f"[FATAL] {section}: script/link tag in output")
            sys.exit(1)
        if "</style" in CSS:
            print("[FATAL] close-style sequence inside CSS")
            sys.exit(1)
        return body

    def annotate_grids(self, s: str) -> str:
        out = []
        i = 0
        grid_open = re.compile(r'<div class="(feature-grid[^"]*)"[^>]*>')
        while True:
            m = grid_open.search(s, i)
            if not m:
                out.append(s[i:])
                break
            out.append(s[i:m.start()])
            # find the matching close of this div
            depth = 1
            j = m.end()
            for dm in re.finditer(r"<div\b|</div>", s[m.end():]):
                if dm.group(0) == "<div":
                    depth += 1
                else:
                    depth -= 1
                if depth == 0:
                    j = m.end() + dm.end()
                    break
            inner = s[m.end():j]
            n = inner.count('class="feature-card')
            cls = m.group(1)
            if "grid-1" in cls:
                cls += " g1"
            elif n == 2:
                cls += " g2"
            out.append(f'<div class="{cls}">' + inner)
            i = j
        return "".join(out)


def write_icon_assets():
    os.makedirs(ASSETS, exist_ok=True)
    manifest = {}
    for (name, color), inner in sorted(needed_icons.items()):
        if inner is None:
            print(f"[FATAL] no markup captured for icon {name}")
            sys.exit(1)
        fn = icon_filename(name, color)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
               f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" '
               f'stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')
        with open(os.path.join(ASSETS, fn), "w", encoding="utf-8") as f:
            f.write(svg)
        manifest[fn] = {"content_type": "image/svg+xml"}
    return manifest


def write_mermaid_assets():
    manifest = {}
    for section, (name, _alt) in MERMAID_META.items():
        with open(os.path.join(SRC, f"{section}.html"), encoding="utf-8") as f:
            src = f.read()
        m = re.search(r'<div class="mermaid" data-processed="true">(<svg[\s\S]*?</svg>)</div>', src)
        if not m:
            print(f"[FATAL] mermaid svg not found in {section}")
            sys.exit(1)
        svg = m.group(1)
        # give the standalone file intrinsic pixel dimensions (width="100%"
        # has no meaning for an <img> consumer) — derive from the viewBox
        vb = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', svg)
        w, h = vb.group(3), vb.group(4)
        svg = svg.replace('width="100%"', f'width="{w}" height="{h}"', 1)
        fn = f"{name}.svg"
        with open(os.path.join(ASSETS, fn), "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n' + svg)
        manifest[fn] = {"content_type": "image/svg+xml"}
    return manifest


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "build"
    os.makedirs(OUT, exist_ok=True)

    if mode == "extract":
        b = Builder(file_ids=None)
        for section in SECTION_TO_PAGE:
            b.build_one(section)          # dry run: populates needed_icons
        manifest = write_icon_assets()
        manifest.update(write_mermaid_assets())
        with open(os.path.join(ASSETS, "needed.json"), "w") as f:
            json.dump(manifest, f, indent=2)
        print(f"[done] {len(manifest)} asset files written to assets/ "
              f"({len(needed_icons)} icon variants + {len(MERMAID_META)} diagrams)")
        return

    ids_path = os.path.join(ASSETS, "file_ids.json")
    if not os.path.exists(ids_path):
        print("[FATAL] assets/file_ids.json missing — run upload_assets.py first")
        sys.exit(1)
    with open(ids_path) as f:
        file_ids = json.load(f)

    b = Builder(file_ids=file_ids)
    for section, page in SECTION_TO_PAGE.items():
        body = b.build_one(section)
        with open(os.path.join(OUT, f"{page}.html"), "w", encoding="utf-8") as f:
            f.write(body)
        n_img = len(re.findall(r"<img\b", body))
        print(f"[ok] {section:>10} -> fragments/{page}.html ({len(body):,}B, {n_img} imgs)")
    print("[done] all fragments built")


if __name__ == "__main__":
    main()
