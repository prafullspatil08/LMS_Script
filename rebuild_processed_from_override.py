import os
import json
import re

DEVLAB_ROOT = 'DevLab'
PROCESSED_DIR = 'DevLab/processed'

MODULE_DAY_RE = re.compile(r'Day\s*(\d+)', re.IGNORECASE)


def prefix_module_name(name, position):
    # Try to extract day number
    day_match = MODULE_DAY_RE.search(name)
    day_num = day_match.group(1) if day_match else 'X'
    # Remove any existing prefix after Day N:
    base_name = re.sub(r'(Day\s*\d+:)\s*\d+\.?\s*', f'Day {day_num}: ', name, count=1)
    # Add new prefix
    if ':' in base_name:
        parts = base_name.split(':', 1)
        return f"Day {day_num}: {position}. {parts[1].strip()}"
    else:
        return f"Day {day_num}: {position}. {base_name.strip()}"

def prefix_item_title(title, mod_pos, item_pos):
    # Remove any existing N.N prefix
    base_title = re.sub(r'^\d+\.\d+\s*', '', title)
    return f"{mod_pos}.{item_pos} {base_title.strip()}"

def process_file(src_path, dst_path):
    with open(src_path, 'r') as f:
        data = json.load(f)
    for module in data.get('modules', []):
        mod_pos = module.get('position', 0)
        # Correct item positions before prefixing
        for idx, item in enumerate(module.get('items', []), start=1):
            item['position'] = idx
        if 'name' in module:
            module['name'] = prefix_module_name(module['name'], mod_pos)
        else:
            print(f"Warning: module missing 'name' key in {src_path}, skipping title prefixing for this module.")
        for idx, item in enumerate(module.get('items', []), start=1):
            item['title'] = prefix_item_title(item['title'], mod_pos, idx)
    with open(dst_path, 'w') as f:
        json.dump(data, f, indent=2)

def main():
    if not os.path.exists(PROCESSED_DIR):
        os.makedirs(PROCESSED_DIR)
    for fname in os.listdir(DEVLAB_ROOT):
        src_path = os.path.join(DEVLAB_ROOT, fname)
        if os.path.isfile(src_path) and fname.endswith('.json'):
            base, _ = os.path.splitext(fname)
            dst_fname = f"{base}_cleaned_title.json"
            dst_path = os.path.join(DEVLAB_ROOT, dst_fname)
            print(f"Processing {fname} ...")
            process_file(src_path, dst_path)
    print("All files processed and saved to processed folder.")

if __name__ == "__main__":
    main() 