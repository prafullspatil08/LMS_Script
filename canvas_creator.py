"""
Canvas Course Content Creator
A Python utility to create course modules, pages, quizzes, and assignments using Canvas API
"""

import requests
import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import time

SKIP_UPDATING = False  # Set to True to skip updating existing content

@dataclass
class CanvasConfig:
    """Configuration for Canvas API connection"""
    base_url: str
    api_token: str
    course_id: str
    
    @property
    def headers(self) -> Dict[str, str]:
        return {
            'Authorization': f'Bearer {self.api_token}',
            'Content-Type': 'application/json'
        }

class CanvasAPI:
    """Canvas API wrapper for course content creation"""
    
    def __init__(self, config: CanvasConfig):
        self.config = config
        self.base_url = f"{config.base_url}/api/v1/courses/{config.course_id}"
        
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """Make API request to Canvas"""
        if endpoint:
            url = f"{self.base_url}/{endpoint}"
        else:
            url = self.base_url.rstrip('/')
        
        try:
            if method.upper() == 'GET':
                response = requests.get(url, headers=self.config.headers)
            elif method.upper() == 'POST':
                response = requests.post(url, headers=self.config.headers, json=data)
            elif method.upper() == 'PUT':
                response = requests.put(url, headers=self.config.headers, json=data)
            elif method.upper() == 'DELETE':
                response = requests.delete(url, headers=self.config.headers)
            
            response.raise_for_status()
            return response.json() if response.content else {}
            
        except requests.exceptions.RequestException as e:
            print(f"API Request failed: {e}")
            if hasattr(e, 'response') and e.response:
                print(f"Response: {e.response.text}")
            raise
    
    def get_all_pages(self, endpoint: str, params: dict = None) -> list:
        """Fetch all pages of results from a Canvas API endpoint."""
        results = []
        url = f"{self.base_url}/{endpoint}"
        params = params or {}
        params['per_page'] = 100
        while url:
            response = requests.get(url, headers=self.config.headers, params=params)
            response.raise_for_status()
            results.extend(response.json())
            link = response.headers.get('Link', '')
            next_url = None
            for part in link.split(','):
                if 'rel="next"' in part:
                    next_url = part[part.find('<')+1:part.find('>')]
                    break
            url = next_url
            params = {}  # Only needed for first request
        return results
    
    def create_module(self, module_data: Dict) -> Dict:
        """Create a course module"""
        return self._make_request('POST', 'modules', {'module': module_data})
    
    def create_page(self, page_data: Dict) -> Dict:
        """Create a wiki page"""
        return self._make_request('POST', 'pages', {'wiki_page': page_data})
    
    def create_assignment(self, assignment_data: Dict) -> Dict:
        """Create an assignment"""
        return self._make_request('POST', 'assignments', {'assignment': assignment_data})
    
    def create_quiz(self, quiz_data: Dict) -> Dict:
        """Create a quiz"""
        return self._make_request('POST', 'quizzes', {'quiz': quiz_data})
    
    def create_quiz_question(self, quiz_id: str, question_data: Dict) -> Dict:
        """Add a question to a quiz"""
        return self._make_request('POST', f'quizzes/{quiz_id}/questions', {'question': question_data})
    
    def create_discussion_topic(self, discussion_data: Dict) -> Dict:
        """Create a discussion topic"""
        return self._make_request('POST', 'discussion_topics', discussion_data)
    
    def create_module_item(self, module_id: str, item_data: Dict) -> Dict:
        """Add an item to a module"""
        return self._make_request('POST', f'modules/{module_id}/items', {'module_item': item_data})
    
    def publish_module(self, module_id: str) -> Dict:
        """Publish a module"""
        return self._make_request('PUT', f'modules/{module_id}', {'module': {'published': True}})

    def get_modules(self) -> list:
        """Fetch all modules for the course, handling pagination."""
        return self.get_all_pages('modules')

    def get_module_items(self, module_id: int) -> list:
        """Fetch all items for a given module, handling pagination."""
        return self.get_all_pages(f'modules/{module_id}/items')

    def get_page(self, url: str) -> dict:
        """Fetch a page by its url"""
        return self._make_request('GET', f'pages/{url}')

    def get_quiz(self, quiz_id: int) -> dict:
        """Fetch a quiz by its id"""
        return self._make_request('GET', f'quizzes/{quiz_id}')

    def get_quiz_questions(self, quiz_id: int) -> list:
        """Fetch all questions for a quiz, handling pagination."""
        return self.get_all_pages(f'quizzes/{quiz_id}/questions')

    def get_assignment(self, assignment_id: int) -> dict:
        """Fetch an assignment by its id"""
        return self._make_request('GET', f'assignments/{assignment_id}')

    def get_discussion(self, discussion_id: int) -> dict:
        """Fetch a discussion topic by its id"""
        return self._make_request('GET', f'discussion_topics/{discussion_id}')

class CourseContentCreator:
    """Main class for creating structured course content"""
    
    def __init__(self, canvas_api: CanvasAPI):
        self.api = canvas_api
        self.created_items = {}
    
    def create_from_json(self, content_file: str) -> Dict:
        """Create course content from JSON configuration, supporting prerequisites and requirements"""
        with open(content_file, 'r', encoding='utf-8') as f:
            content_config = json.load(f)
        results = {
            'modules': [],
            'pages': [],
            'quizzes': [],
            'assignments': [],
            'discussions': []
        }
        module_name_to_id = {}
        module_results = []
        # First pass: create modules and items
        for module_config in content_config.get('modules', []):
            print(f"Creating module: {module_config['name']}")
            module_result = self.create_module_with_content(module_config)
            module_results.append((module_config, module_result))
            module_name_to_id[module_config['name']] = module_result['module']['id']
            results['modules'].append(module_result)
            time.sleep(0.5)
        # Second pass: set prerequisites and requirements
        for module_config, module_result in module_results:
            module_id = module_result['module']['id']
            update_data = {}
            # Prerequisites
            if 'prerequisites' in module_config:
                prereq_ids = [module_name_to_id[name] for name in module_config['prerequisites'] if name in module_name_to_id]
                update_data['prerequisite_module_ids'] = prereq_ids
            # Requirements
            if 'requirements' in module_config:
                # Fetch module items to resolve item_title to item_id
                module_items = self.api._make_request('GET', f'modules/{module_id}/items')
                requirements = []
                for req in module_config['requirements']:
                    item = next((i for i in module_items if i.get('title') == req['item_title']), None)
                    if item:
                        req_obj = {'type': req['type'], 'module_item_id': item['id']}
                        if 'min_score' in req:
                            req_obj['min_score'] = req['min_score']
                        requirements.append(req_obj)
                if requirements:
                    update_data['requirements'] = requirements
            if update_data:
                print(f"[INFO] Updating module {module_config['name']} with prerequisites/requirements: {update_data}")
                self.api._make_request('PUT', f'modules/{module_id}', {'module': update_data})
        return results
    
    def create_module_with_content(self, module_config: Dict) -> Dict:
        """Create or update a module and all its content items"""
        # Check if module exists
        existing_modules = self.api._make_request('GET', 'modules')
        module = next((m for m in existing_modules if m['name'] == module_config['name']), None)
        if module:
            module_id = module['id']
            if not SKIP_UPDATING:
                print(f"[INFO] Module '{module_config['name']}' exists. Updating...")
                self.api._make_request('PUT', f'modules/{module_id}', {'module': module_config})
            else:
                print(f"[INFO] Module '{module_config['name']}' exists. Skipping update due to SKIP_UPDATING.")
        else:
            print(f"[INFO] Creating new module '{module_config['name']}'")
            module = self.api.create_module(module_config)
            module_id = module['id']
        
        # Create content items
        items = []
        # Fetch existing module items for this module
        existing_module_items = self.api._make_request('GET', f'modules/{module_id}/items')
        for item_config in module_config.get('items', []):
            print(f"  Creating or updating {item_config['type']}: {item_config['title']}")
            # Check if item with same title and type exists in the module
            exists = next((i for i in existing_module_items if i.get('title') == item_config['title'] and i.get('type', '').lower() == self.get_canvas_item_type(item_config['type']).lower()), None)
            if exists:
                print(f"[INFO] Item '{item_config['title']}' of type '{item_config['type']}' already exists in module. Skipping creation.")
                continue
            item = self.create_content_item(item_config, module_id)
            if item:
                module_item_data = {
                    'title': item_config['title'],
                    'type': self.get_canvas_item_type(item_config['type']),
                    'position': item_config.get('position', len(items) + 1)
                }
                if item_config['type'] == 'page':
                    module_item_data['page_url'] = item['url']
                elif item_config['type'] == 'quiz':
                    module_item_data['content_id'] = item['id']
                elif item_config['type'] == 'assignment':
                    module_item_data['content_id'] = item['id']
                elif item_config['type'] == 'discussion':
                    module_item_data['content_id'] = item['id']
                elif item_config['type'] == 'external_url':
                    module_item_data['external_url'] = item_config['url']
                    module_item_data['new_tab'] = item_config.get('new_tab', True)
                module_item = self.api.create_module_item(module_id, module_item_data)
                items.append(module_item)
                time.sleep(0.2)
        
        # Publish module if specified
        if module_config.get('published', True):
            self.api.publish_module(module_id)
        
        return {
            'module': module,
            'items': items
        }
    
    def create_content_item(self, item_config: Dict, module_id=None) -> Optional[Dict]:
        """Create or update individual content items based on type"""
        item_type = item_config['type']
        
        if item_type == 'page':
            return self.create_or_update_page_item(item_config)
        elif item_type == 'quiz':
            return self.create_or_update_quiz_item(item_config)
        elif item_type == 'assignment':
            return self.create_or_update_assignment_item(item_config)
        elif item_type == 'discussion':
            return self.create_or_update_discussion_item(item_config)
        elif item_type == 'external_url':
            return {'url': item_config['url']}
        else:
            print(f"Unknown item type: {item_type}")
            return None
    
    def create_or_update_page_item(self, item_config: Dict) -> Dict:
        """Create or update a wiki page"""
        # Check if page exists
        pages = self.api._make_request('GET', 'pages')
        page = next((p for p in pages if p['title'] == item_config['title']), None)
        page_data = {
            'title': item_config['title'],
            'body': item_config['content'],
            'published': item_config.get('published', True),
            'front_page': item_config.get('front_page', False)
        }
        if 'url' in item_config:
            page_data['url'] = item_config['url']
        if page:
            if not SKIP_UPDATING:
                print(f"[INFO] Page '{item_config['title']}' exists. Updating...")
                return self.api._make_request('PUT', f"pages/{page['url']}", {'wiki_page': page_data})
            else:
                print(f"[INFO] Page '{item_config['title']}' exists. Skipping update due to SKIP_UPDATING.")
                return page
        else:
            print(f"[INFO] Creating new page '{item_config['title']}'")
            return self.api.create_page(page_data)
    
    def create_or_update_quiz_item(self, item_config: Dict) -> Dict:
        """Create or update a quiz with questions"""
        quizzes = self.api._make_request('GET', 'quizzes')
        quiz = next((q for q in quizzes if q['title'] == item_config['title']), None)
        quiz_data = {
            'title': item_config['title'],
            'description': item_config.get('description', ''),
            'quiz_type': item_config.get('quiz_type', 'assignment'),
            'time_limit': item_config.get('time_limit'),
            'allowed_attempts': item_config.get('allowed_attempts', 1),
            'points_possible': item_config.get('points_possible', 0),
            'published': item_config.get('published', True)
        }
        if quiz:
            if not SKIP_UPDATING:
                print(f"[INFO] Quiz '{item_config['title']}' exists. Updating...")
                quiz = self.api._make_request('PUT', f"quizzes/{quiz['id']}", {'quiz': quiz_data})
            else:
                print(f"[INFO] Quiz '{item_config['title']}' exists. Skipping update due to SKIP_UPDATING.")
        else:
            print(f"[INFO] Creating new quiz '{item_config['title']}'")
            quiz = self.api.create_quiz(quiz_data)
        quiz_id = quiz['id']
        for question_config in item_config.get('questions', []):
            question_data = {
                'question_name': question_config.get('name', 'Question'),
                'question_text': question_config['question_text'],
                'question_type': question_config['question_type'],
                'points_possible': question_config.get('points', 1)
            }
            if question_config['question_type'] == 'multiple_choice_question':
                question_data['answers'] = []
                for answer in question_config['answers']:
                    question_data['answers'].append({
                        'answer_text': answer['text'],
                        'answer_weight': 100 if answer.get('correct', False) else 0
                    })
            elif 'correct_answer' in question_config:
                question_data['correct_comments'] = "Correct!"
                question_data['incorrect_comments'] = "Incorrect."
                if question_config['question_type'] == 'true_false_question':
                    question_data['answers'] = [
                        {'answer_text': 'True', 'answer_weight': 100 if question_config['correct_answer'] else 0},
                        {'answer_text': 'False', 'answer_weight': 100 if not question_config['correct_answer'] else 0}
                    ]
            # Always add or update questions (Canvas API does not support update by text, so just add)
            self.api.create_quiz_question(quiz_id, question_data)
            time.sleep(0.1)
        return quiz
    
    def create_or_update_assignment_item(self, item_config: Dict) -> Dict:
        """Create or update an assignment"""
        assignments = self.api._make_request('GET', 'assignments')
        assignment = next((a for a in assignments if a['name'] == item_config['title']), None)
        assignment_data = {
            'name': item_config['title'],
            'description': item_config.get('description', ''),
            'points_possible': item_config.get('points_possible', 10),
            'submission_types': item_config.get('submission_types', ['online_text_entry']),
            'published': item_config.get('published', True)
        }
        if 'due_at' in item_config:
            assignment_data['due_at'] = item_config['due_at']
        if assignment:
            if not SKIP_UPDATING:
                print(f"[INFO] Assignment '{item_config['title']}' exists. Updating...")
                return self.api._make_request('PUT', f"assignments/{assignment['id']}", {'assignment': assignment_data})
            else:
                print(f"[INFO] Assignment '{item_config['title']}' exists. Skipping update due to SKIP_UPDATING.")
                return assignment
        else:
            print(f"[INFO] Creating new assignment '{item_config['title']}'")
            return self.api.create_assignment(assignment_data)
    
    def create_or_update_discussion_item(self, item_config: Dict) -> Dict:
        """Create or update a discussion topic"""
        discussions = self.api._make_request('GET', 'discussion_topics')
        discussion = next((d for d in discussions if d['title'] == item_config['title']), None)
        discussion_data = {
            'title': item_config['title'],
            'message': item_config['content'],
            'discussion_type': item_config.get('discussion_type', 'side_comment'),
            'published': item_config.get('published', True)
        }
        if item_config.get('graded', False):
            discussion_data['assignment'] = {
                'points_possible': item_config.get('points_possible', 10),
                'grading_type': 'points'
            }
        if discussion:
            if not SKIP_UPDATING:
                print(f"[INFO] Discussion '{item_config['title']}' exists. Updating...")
                return self.api._make_request('PUT', f"discussion_topics/{discussion['id']}", discussion_data)
            else:
                print(f"[INFO] Discussion '{item_config['title']}' exists. Skipping update due to SKIP_UPDATING.")
                return discussion
        else:
            print(f"[INFO] Creating new discussion '{item_config['title']}'")
            return self.api.create_discussion_topic(discussion_data)
    
    def get_canvas_item_type(self, item_type: str) -> str:
        """Map our item types to Canvas module item types"""
        type_mapping = {
            'page': 'Page',
            'quiz': 'Quiz',
            'assignment': 'Assignment',
            'discussion': 'Discussion',
            'external_url': 'ExternalUrl'
        }
        return type_mapping.get(item_type, 'Page')

def main():
    """Deploy course content from canvas_config.json + DevLab/files/course117_module*.json"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, 'canvas_config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        cfg = json.load(f)['canvas_config']

    config = CanvasConfig(
        base_url=cfg['base_url'],
        api_token=cfg['api_token'],
        course_id=cfg['course_id']
    )
    canvas_api = CanvasAPI(config)
    creator = CourseContentCreator(canvas_api)

    files_dir = os.path.join(script_dir, 'DevLab', 'files')
    module_files = [f'course117_module{i}_content.json' for i in range(1, 11)]

    total_modules = 0
    for fname in module_files:
        fpath = os.path.join(files_dir, fname)
        if not os.path.exists(fpath):
            print(f"[WARN] {fname} not found, skipping")
            continue
        print(f"\n========== Deploying {fname} ==========")
        try:
            results = creator.create_from_json(fpath)
            total_modules += len(results['modules'])
        except Exception as e:
            print(f"[ERROR] Failed to deploy {fname}: {e}")
    print(f"\n✓ Deployment complete. {total_modules} module(s) created/updated on course {cfg['course_id']}.")

if __name__ == "__main__":
    main()