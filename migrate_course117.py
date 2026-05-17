"""
One-shot migration for course117 module JSON files:
  1. Strip "Module N:" prefix from module names and any in-content references
  2. Remove the opening hero block (was the duplicate title and used #1A0F2C bg)
  3. Replace any remaining #1A0F2C dark backgrounds with bordered light styling
"""
import json
import os
import re

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'DevLab', 'files')

# --- Style swaps: replace dark bg with bordered light styling ----------------

REPLACEMENTS = [
    # Code block header (with bottom border variant)
    (
        'background: #1A0F2C; padding: 8px 14px; color: #61D7CF; font-family: monospace; font-size: 12px; border-bottom: 1px solid rgba(255,255,255,0.08);',
        'background: #faf9ff; padding: 8px 14px; color: #7133AE; font-family: monospace; font-size: 12px; border-bottom: 1px solid rgba(113,51,174,0.18); font-weight: 600;'
    ),
    # Code block header (no border-bottom variant)
    (
        'background: #1A0F2C; padding: 8px 14px; color: #61D7CF; font-family: monospace; font-size: 12px;',
        'background: #faf9ff; padding: 8px 14px; color: #7133AE; font-family: monospace; font-size: 12px; border-bottom: 1px solid rgba(113,51,174,0.18); font-weight: 600;'
    ),
    # Code block <pre> body
    (
        'background: #1A0F2C; color: #d6deeb; padding: 14px; margin: 0; overflow-x: auto; font-size: 13px; line-height: 1.6;',
        'background: #ffffff; color: #1A0F2C; padding: 14px; margin: 0; overflow-x: auto; font-size: 13px; line-height: 1.6;'
    ),
    # Compact code chip (search-context cards)
    (
        'background: #1A0F2C; padding: 10px 14px; border-radius: 6px;',
        'border: 1.5px solid #7133AE; padding: 10px 14px; border-radius: 6px; background: #ffffff;'
    ),
    # Inline code color inside the compact chip
    (
        'color: #61D7CF; font-size: 13px; font-family: monospace;',
        'color: #7133AE; font-size: 13px; font-family: monospace;'
    ),
    # Course Complete hero in Module 10 — swap gradient bg for border
    (
        'margin-top: 40px; padding: 24px; background: linear-gradient(135deg, #1A0F2C 0%, #2D1A4A 50%, #1A0F2C 100%); border-radius: 12px; color: #ffffff; text-align: center;',
        'margin-top: 40px; padding: 24px; border: 2px solid #7133AE; border-radius: 12px; color: #1a1a2e; text-align: center; background: #ffffff;'
    ),
    # Heading inside that hero (white -> brand purple)
    (
        '<h3 style="color: #ffffff; margin: 0 0 8px 0;">🎉 Course Complete!</h3>',
        '<h3 style="color: #7133AE; margin: 0 0 8px 0;">🎉 Course Complete!</h3>'
    ),
    # Paragraph inside that hero
    (
        '<p style="color: rgba(255,255,255,0.75); margin: 0; font-size: 14px;">',
        '<p style="color: #555; margin: 0; font-size: 14px;">'
    ),
]


def transform_html(html: str) -> str:
    # 1. Remove the opening hero block (greedy until the first blank line, which separates hero from rest)
    if html.startswith('<div style="background: linear-gradient(135deg, #1A0F2C'):
        idx = html.find('\n\n')
        if idx > 0:
            html = html[idx + 2:]

    # 2. Apply style replacements
    for old, new in REPLACEMENTS:
        html = html.replace(old, new)

    # 3. Update "Module N:" navigation references in footer callouts
    html = re.sub(r'<em>Module \d+:\s*([^<]+)</em>', r'<em>\1</em>', html)

    return html


def main():
    for i in range(1, 11):
        path = os.path.join(DIR, f'course117_module{i}_content.json')
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        mod = data['modules'][0]
        # Strip "Module N: " from module name
        old_name = mod['name']
        mod['name'] = re.sub(r'Module \d+:\s*', '', mod['name'])
        if old_name != mod['name']:
            print(f"  Module {i}: name '{old_name}' → '{mod['name']}'")

        for item in mod['items']:
            if 'content' in item:
                item['content'] = transform_html(item['content'])

        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"  Module {i}: ✓ written")


if __name__ == '__main__':
    main()
