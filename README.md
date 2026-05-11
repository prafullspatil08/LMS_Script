# Canvas LMS Content Creation Toolkit

## Overview
This project provides a set of tools and scripts to automate the creation, processing, and export of course content for the Canvas LMS. It is designed to help educators, instructional designers, and developers efficiently generate, clean, and manage large volumes of Canvas modules, assignments, quizzes, and discussions—especially when leveraging AI/LLMs (Large Language Models) to generate content at scale.

## Key Features
- **Batch export/import of Canvas modules and items**
- **Automated cleaning and title formatting of module JSON files**
- **Support for day-wise and module-wise content organization**
- **Filtering for published modules only**
- **Pagination support for large Canvas courses**
- **Easy integration with LLM-generated content**

## Directory Structure
```
.
├── batch_canvas_creator.py         # Export and import Canvas content in batch
├── rebuild_processed_from_override.py # Clean and reformat JSON files
├── canvas_creator.py               # Canvas API wrapper and helpers
├── DevLab/                         # Directory for JSON content files
│   ├── live/                       # Exported/processed files for Canvas import
│   └── ...                         # Day/module JSON files
├── requirements.txt                # Python dependencies
└── README.md                       # This documentation
```

## Generating Canvas JSON Content with LLMs
You can use LLMs (like GPT-4, Claude, etc.) to generate course modules, assignments, quizzes, and discussions in the JSON format expected by Canvas and these scripts.

### Example LLM Prompt
```
You are an expert instructional designer. Generate a JSON file for a Canvas LMS module on "AI in Healthcare". The module should include:
- A module name and position
- 3 pages (with HTML content)
- 1 assignment (with a detailed description, points, and submission types)
- 1 quiz (with 3 questions)
- 1 discussion (with a prompt and threaded type)
Format the output as a single valid JSON object, with all strings properly escaped for JSON. Example structure:
{
  "modules": [
    {
      "name": "...",
      "position": 1,
      "published": true,
      "items": [ ... ]
    }
  ]
}
```

**Tips:**
- Always ask the LLM to escape double quotes and newlines for JSON.
- Validate the output with a JSON linter before using it in this project.
- Use the provided example files in `DevLab/` as templates.

## Using the Toolkit

### 1. Place Your JSON Files
- Save your LLM-generated JSON files in the `DevLab/` directory.
- Each file should represent a module or set of modules (see examples in `DevLab/`).

### 2. Clean and Format JSON Files
- Use `rebuild_processed_from_override.py` to clean, reformat, and standardize titles in your JSON files:
  ```bash
  python rebuild_processed_from_override.py
  ```
- This will process all `.json` files in `DevLab/` and output cleaned versions (e.g., `*_cleaned_title.json`).

### 3. Export to Canvas Format
- Use `batch_canvas_creator.py` to export modules/items to Canvas-compatible JSON files, grouped by day/module:
  ```bash
  python batch_canvas_creator.py
  ```
- Exported files will be saved in `DevLab/live/` as `dayX_moduleY_content.json`.

### 4. Import to Canvas LMS
- Use the Canvas LMS import tools to upload the exported JSON files.
- Only published modules are exported by default.

## Best Practices for LLM-Generated Educational Content
- **Manual Review:** Always review LLM-generated content for accuracy, clarity, and appropriateness.
- **Chunking:** Break large modules into smaller, day-wise files for easier management.
- **Consistent Structure:** Use the same JSON schema for all modules and items.
- **Compliance:** Ensure content meets institutional and accessibility standards.
- **Version Control:** Keep your JSON files under version control for easy updates and rollbacks.

## Prerequisites & Setup
- Python 3.8+
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- Obtain a Canvas API token and course ID for API-based operations (see `canvas_creator.py` for details).

## Troubleshooting
- **JSON Errors:** Use a JSON linter to validate files before processing.
- **Linter Errors:** Ensure all strings are properly escaped and no trailing commas exist in JSON files.
- **Pagination:** The toolkit supports pagination for large courses—no manual intervention needed.

## Contributing
Pull requests and suggestions are welcome! Please ensure all new features are documented and tested.

## License
MIT License 