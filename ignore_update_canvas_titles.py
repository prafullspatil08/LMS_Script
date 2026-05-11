import json
from canvas_creator import CanvasAPI, CanvasConfig
import re
import os

# Improved regex patterns
MODULE_PREFIX_RE = re.compile(r'(Day\s*\d+:)\s*\d+\.?\s*')
ITEM_PREFIX_RE = re.compile(r'^((\d+\.?)+ )(.*)')

PROCESSED_DIR = 'DevLab/processed'


def load_config(config_file='canvas_config.json'):
    with open(config_file, 'r') as f:
        config_data = json.load(f)
    return config_data['canvas_config']

def strip_module_prefix(name):
    # Remove any existing module prefix like 'Day 1: 1. '
    return MODULE_PREFIX_RE.sub(r'\1 ', name, count=1).strip()

def strip_item_prefix(title):
    m = ITEM_PREFIX_RE.match(title)
    if m:
        return m.group(3).strip()
    return title.strip()

def load_processed_modules_day1():
    processed = []
    for fname in os.listdir(PROCESSED_DIR):
        if fname.endswith('.json') and 'day1' in fname:
            with open(os.path.join(PROCESSED_DIR, fname), 'r') as f:
                data = json.load(f)
                for mod in data.get('modules', []):
                    processed.append(mod)
    return processed

def main():
    config_data = load_config()
    config = CanvasConfig(
        base_url=config_data['base_url'],
        api_token=config_data['api_token'],
        course_id=config_data['course_id']
    )
    canvas_api = CanvasAPI(config)

    processed_modules = load_processed_modules_day1()
    # Build a list of processed items for content matching
    processed_items = []
    for mod in processed_modules:
        for item in mod.get('items', []):
            processed_items.append({
                'module_name': mod['name'],
                'item': item
            })

    modules = canvas_api.get_modules()
    print(f"Found {len(modules)} modules.")
    for module in modules:
        if 'day 1' not in module['name'].lower():
            continue
        print(f"Processing module: {module['name']}")
        items = canvas_api.get_module_items(module['id'])
        for item in items:
            item_type = item['type'].lower()
            orig_title = item.get('title', '')
            matched = False
            if item_type == 'page':
                page_url = item['page_url']
                page = canvas_api.get_page(page_url)
                canvas_content = page.get('body', '')
                for proc in processed_items:
                    proc_item = proc['item']
                    if proc_item['type'].lower() == 'page':
                        proc_content = proc_item.get('content', '')
                        if proc_content.strip() == canvas_content.strip():
                            processed_title = proc_item.get('title', '')
                            if orig_title != processed_title:
                                print(f"  Updating page '{orig_title}' to '{processed_title}'")
                                page_data = {
                                    'title': processed_title,
                                    'body': page.get('body', ''),
                                    'published': page.get('published', True),
                                    'front_page': page.get('front_page', False)
                                }
                                canvas_api._make_request('PUT', f'pages/{page_url}', {'wiki_page': page_data})
                            else:
                                print(f"  Page '{orig_title}' already correct, skipping update.")
                            matched = True
                            break
                if not matched:
                    print(f"  No processed match for page '{orig_title}' (first 100 chars: {canvas_content[:100]!r})")
            elif item_type == 'discussion':
                discussion_id = item['content_id']
                discussion = canvas_api.get_discussion(discussion_id)
                canvas_content = discussion.get('message', '')
                for proc in processed_items:
                    proc_item = proc['item']
                    if proc_item['type'].lower() == 'discussion':
                        proc_content = proc_item.get('content', '')
                        if proc_content.strip() == canvas_content.strip():
                            processed_title = proc_item.get('title', '')
                            if orig_title != processed_title:
                                print(f"  Updating discussion '{orig_title}' to '{processed_title}'")
                                discussion_data = discussion.copy()
                                discussion_data['title'] = processed_title
                                canvas_api._make_request('PUT', f'discussion_topics/{discussion_id}', discussion_data)
                            else:
                                print(f"  Discussion '{orig_title}' already correct, skipping update.")
                            matched = True
                            break
                if not matched:
                    print(f"  No processed match for discussion '{orig_title}' (first 100 chars: {canvas_content[:100]!r})")
            elif item_type == 'externalurl':
                # Find the processed item by matching the url
                canvas_url = item.get('external_url', '')
                for proc in processed_items:
                    proc_item = proc['item']
                    if proc_item['type'].lower() == 'externalurl' and proc_item.get('url', '') == canvas_url:
                        processed_title = proc_item.get('title', '')
                        new_tab = proc_item.get('new_tab', True)
                        if orig_title != processed_title:
                            print(f"  Updating externalurl '{orig_title}' to '{processed_title}'")
                            # Update the module item (PUT to modules/{module_id}/items/{item_id})
                            canvas_api._make_request('PUT', f'modules/{module['id']}/items/{item['id']}', {
                                'module_item': {
                                    'title': processed_title,
                                    'external_url': canvas_url,
                                    'new_tab': new_tab
                                }
                            })
                        else:
                            print(f"  Externalurl '{orig_title}' already correct, skipping update.")
                        matched = True
                        break
                if not matched:
                    print(f"  No processed match for externalurl '{orig_title}' (url: {canvas_url})")
            else:
                print(f"  Skipping item type: {item_type} ('{orig_title}')")
    print("Done updating all day 1 module and item titles by content.")

if __name__ == "__main__":
    main() 