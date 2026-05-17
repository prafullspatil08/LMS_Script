"""Delete orphaned modules on course 119 whose names still contain 'Module N:' prefix."""
import json
import os
import re
import requests

script_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(script_dir, 'canvas_config.json')) as f:
    cfg = json.load(f)['canvas_config']

base = f"{cfg['base_url']}/api/v1/courses/{cfg['course_id']}"
headers = {'Authorization': f"Bearer {cfg['api_token']}"}

# List all modules
resp = requests.get(f"{base}/modules", headers=headers, params={'per_page': 100})
resp.raise_for_status()
modules = resp.json()

pattern = re.compile(r'Module \d+:')
to_delete = [m for m in modules if pattern.search(m['name'])]

print(f"Found {len(to_delete)} orphaned module(s) to delete:")
for m in to_delete:
    print(f"  - [{m['id']}] {m['name']}")

for m in to_delete:
    r = requests.delete(f"{base}/modules/{m['id']}", headers=headers)
    if r.ok:
        print(f"  ✓ deleted: {m['name']}")
    else:
        print(f"  ✗ failed ({r.status_code}): {m['name']} — {r.text[:200]}")

print("\n✓ Cleanup complete.")
