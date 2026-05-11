#!/usr/bin/env python3
"""
Batch Canvas Content Creator\nCreate multiple modules from a directory of JSON files
"""

import json
import sys
import os
import glob
from canvas_creator import CanvasAPI, CanvasConfig, CourseContentCreator
import shutil

def load_config(config_file='canvas_config.json'):
    """Load Canvas configuration from JSON file"""
    try:
        with open(config_file, 'r') as f:
            config_data = json.load(f)
        return config_data['canvas_config']
    except FileNotFoundError:
        print(f"❌ Configuration file '{config_file}' not found!")
        sys.exit(1)

def get_content_files(pattern='DevLab/day*_module*_content.json'):
    """Get all content files matching pattern in DevLab folder"""
    files = glob.glob(pattern)
    return sorted(files)

def create_all_day1_content():
    """Create all Day 1 modules"""
    print("🎓 Canvas Batch Content Creator - Day 1")
    print("=" * 50)
    
    # Load configuration
    print("📋 Loading configuration...")
    config_data = load_config()
    
    # Create Canvas API instance
    config = CanvasConfig(
        base_url=config_data['base_url'],
        api_token=config_data['api_token'],
        course_id=config_data['course_id']
    )
    
    canvas_api = CanvasAPI(config)
    creator = CourseContentCreator(canvas_api)
    
    # Test connection
    print("🔗 Testing Canvas connection...")
    try:
        print(f"[DEBUG] Testing connection with endpoint: 'courses' (GET {canvas_api.base_url})")
        print(f"[DEBUG] Request headers: {canvas_api.config.headers}")
        response = canvas_api._make_request('GET', '')
        print(f"[DEBUG] Raw response: {response}")
        print(f"✅ Connected to course: {response.get('name', 'Unknown')}")
    except Exception as e:
        print(f"❌ Failed to connect to Canvas: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    # Find all Day 1 content files
    content_files = get_content_files('DevLab/day1_*_content.json')
    
    if not content_files:
        print("❌ No Day 1 content files found!")
        print("📝 Expected files like: day1_module1_content.json, day1_module2_content.json, etc.")
        sys.exit(1)
    
    print(f"📚 Found {len(content_files)} content file(s):")
    for file in content_files:
        print(f"   📄 {file}")
    
    # Create content from each file
    total_modules = 0
    total_items = 0
    
    for content_file in content_files:
        print(f"\n🚀 Processing {content_file}...")
        try:
            print(f"[DEBUG] Creating content from file: {content_file}")
            results = creator.create_from_json(content_file)
            print(f"[DEBUG] Results: {results}")
            file_modules = len(results['modules'])
            file_items = sum(len(m['items']) for m in results['modules'])
            total_modules += file_modules
            total_items += file_items
            print(f"✅ {content_file}: {file_modules} module(s), {file_items} item(s)")
            # Move file to processed folder
            processed_dir = os.path.join(os.path.dirname(content_file), 'processed')
            os.makedirs(processed_dir, exist_ok=True)
            dest_file = os.path.join(processed_dir, os.path.basename(content_file))
            shutil.move(content_file, dest_file)
            print(f"[INFO] Moved {content_file} to {dest_file}")
        except Exception as e:
            print(f"❌ Error processing {content_file}: {e}")
            import traceback
            traceback.print_exc()
            continue
    
    print(f"\n🎉 Batch creation completed!")
    print(f"📊 Total created: {total_modules} modules, {total_items} items")
    print("🌐 Check your Canvas course to see all new content.")

# For adding contents for all days in one go
def create_all_content_for_all_days():
    for day_num in range(6, 7):  # Assuming 30 days
        print(f"\n🎯 Processing Day {day_num}...")
        create_all_day_content(day_num)

def create_all_day_content(day_num):
    """Create all modules for a given day (e.g., day2)"""
    print(f"🎓 Canvas Batch Content Creator - Day {day_num}")
    print("=" * 50)
    # Load configuration
    print("📋 Loading configuration...")
    config_data = load_config()
    config = CanvasConfig(
        base_url=config_data['base_url'],
        api_token=config_data['api_token'],
        course_id=config_data['course_id']
    )
    canvas_api = CanvasAPI(config)
    creator = CourseContentCreator(canvas_api)
    # Test connection
    print("🔗 Testing Canvas connection...")
    try:
        print(f"[DEBUG] Testing connection with endpoint: 'courses' (GET {canvas_api.base_url})")
        print(f"[DEBUG] Request headers: {canvas_api.config.headers}")
        response = canvas_api._make_request('GET', '')
        print(f"[DEBUG] Raw response: {response}")
        print(f"✅ Connected to course: {response.get('name', 'Unknown')}")
    except Exception as e:
        print(f"❌ Failed to connect to Canvas: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    # Find all content files for the given day
    pattern = f'DevLab/day{day_num}_*_content.json'
    content_files = get_content_files(pattern)
    if not content_files:
        print(f"❌ No Day {day_num} content files found!")
        print(f"📝 Expected files like: day{day_num}_module1_content.json, day{day_num}_module2_content.json, etc.")
        sys.exit(1)
    print(f"📚 Found {len(content_files)} content file(s):")
    for file in content_files:
        print(f"   📄 {file}")
    # Create content from each file
    total_modules = 0
    total_items = 0
    for content_file in content_files:
        print(f"\n🚀 Processing {content_file}...")
        try:
            print(f"[DEBUG] Creating content from file: {content_file}")
            results = creator.create_from_json(content_file)
            print(f"[DEBUG] Results: {results}")
            file_modules = len(results['modules'])
            file_items = sum(len(m['items']) for m in results['modules'])
            total_modules += file_modules
            total_items += file_items
            print(f"✅ {content_file}: {file_modules} module(s), {file_items} item(s)")
            # Move file to processed folder
            processed_dir = os.path.join(os.path.dirname(content_file), 'processed')
            os.makedirs(processed_dir, exist_ok=True)
            dest_file = os.path.join(processed_dir, os.path.basename(content_file))
            shutil.move(content_file, dest_file)
            print(f"[INFO] Moved {content_file} to {dest_file}")
        except Exception as e:
            print(f"❌ Error processing {content_file}: {e}")
            import traceback
            traceback.print_exc()
            continue
    print(f"\n🎉 Batch creation completed!")
    print(f"📊 Total created: {total_modules} modules, {total_items} items")
    print("🌐 Check your Canvas course to see all new content.")

def export_canvas_content_to_json():
    """Export current Canvas LMS modules and items to DevLab/live/dayX_moduleY_content.json files"""
    print("\n📝 Exporting Canvas LMS content to JSON...")
    config_data = load_config()
    config = CanvasConfig(
        base_url=config_data['base_url'],
        api_token=config_data['api_token'],
        course_id=config_data['course_id']
    )
    canvas_api = CanvasAPI(config)

    import collections
    import re
    modules = [m for m in canvas_api.get_modules() if m.get('published', True)]
    print(f"[INFO] Found {len(modules)} modules in Canvas.")

    # Group modules by day
    day_modules = collections.defaultdict(list)
    for module in modules:
        match = re.search(r'Day\s*(\d+)', module['name'], re.IGNORECASE)
        if match:
            day = match.group(1)
        else:
            day = 'X'
        day_modules[day].append(module)

    for day, modules_in_day in day_modules.items():
        # Sort by position to keep order
        modules_in_day.sort(key=lambda m: m.get('position', 0))
        for idx, module in enumerate(modules_in_day, start=1):
            name = module['name']
            filename = f"day{day}_module{idx}_content.json"
            out_path = os.path.join('DevLab', 'live', filename)
            module_dict = {
                'name': module['name'],
                'position': module['position'],
                'published': module.get('published', True),
                'items': []
            }
            # Prerequisites and requirements
            if 'prerequisites' in module:
                module_dict['prerequisites'] = module['prerequisites']
            if 'requirements' in module:
                module_dict['requirements'] = module['requirements']
            items = canvas_api.get_module_items(module['id'])
            for item in items:
                item_type = item['type'].lower()
                item_dict = {
                    'type': item_type,
                    'title': item.get('title', ''),
                    'position': item.get('position', 1),
                    'published': item.get('published', True)
                }
                if item_type == 'page':
                    page = canvas_api.get_page(item['page_url'])
                    item_dict['url'] = page['url']
                    item_dict['content'] = page.get('body', '')
                elif item_type == 'quiz':
                    quiz = canvas_api.get_quiz(item['content_id'])
                    item_dict.update({
                        'quiz_type': quiz.get('quiz_type', 'assignment'),
                        'time_limit': quiz.get('time_limit'),
                        'allowed_attempts': quiz.get('allowed_attempts', 1),
                        'points_possible': quiz.get('points_possible', 0),
                        'description': quiz.get('description', ''),
                    })
                    questions = canvas_api.get_quiz_questions(quiz['id'])
                    item_dict['questions'] = []
                    for q in questions:
                        qdict = {
                            'question_type': q['question_type'],
                            'question_text': q['question_text'],
                            'points': q.get('points_possible', 1)
                        }
                        if q['question_type'] == 'multiple_choice_question':
                            qdict['answers'] = [
                                {'text': a['text'], 'correct': a.get('weight', 0) == 100}
                                for a in q.get('answers', [])
                            ]
                        elif q['question_type'] == 'true_false_question':
                            qdict['correct_answer'] = q.get('correct_answer', False)
                        item_dict['questions'].append(qdict)
                elif item_type == 'assignment':
                    assignment = canvas_api.get_assignment(item['content_id'])
                    item_dict['description'] = assignment.get('description', '')
                    item_dict['points_possible'] = assignment.get('points_possible', 10)
                    item_dict['submission_types'] = assignment.get('submission_types', ['online_text_entry'])
                    if 'due_at' in assignment:
                        item_dict['due_at'] = assignment['due_at']
                elif item_type == 'discussion':
                    discussion = canvas_api.get_discussion(item['content_id'])
                    item_dict['discussion_type'] = discussion.get('discussion_type', 'side_comment')
                    item_dict['content'] = discussion.get('message', '')
                    if 'assignment' in discussion:
                        item_dict['graded'] = True
                        item_dict['points_possible'] = discussion['assignment'].get('points_possible', 10)
                elif item_type == 'external_url':
                    item_dict['url'] = item.get('external_url', '')
                    item_dict['new_tab'] = item.get('new_tab', True)
                module_dict['items'].append(item_dict)
            # Write to file
            out_json = {'modules': [module_dict]}
            with open(out_path, 'w', encoding='utf-8') as f:
                json.dump(out_json, f, indent=2, ensure_ascii=False)
            print(f"[EXPORT] {out_path} written.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == 'export':
        export_canvas_content_to_json()
    elif len(sys.argv) > 2 and sys.argv[1] == 'import':
        create_all_day_content(sys.argv[2])
    else:
        create_all_content_for_all_days()

