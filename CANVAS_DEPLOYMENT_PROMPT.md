# Canvas LMS Deployment Pipeline Requirements

## Inputs You Will Provide

1. Canvas `base_url`
2. `course_id`
3. API token
4. Module → Submodule structure
5. HTML content (SPA-style `<section>` pages or separate HTML per submodule)

---

## Canvas API Requirements

### Authentication

```http
Authorization: Bearer <token>
```

### Base Course URL

```text
{base_url}/api/v1/courses/{course_id}
```

### Pagination (Mandatory)

For all list endpoints:

```http
?per_page=100
```

Follow the `Link` header (`rel="next"`) until all pages are retrieved.

> Important: Without pagination, page lookups can fail on courses with more than 10 pages, causing Canvas to create duplicate page URLs (`-2`, `-3`, etc.).

### Endpoints Used

#### Modules

```http
GET    /modules
POST   /modules
DELETE /modules/{id}
```

#### Module Items

```http
GET  /modules/{id}/items
POST /modules/{id}/items
```

#### Pages (Wiki Pages)

```http
GET    /pages
POST   /pages
GET    /pages/{url}
PUT    /pages/{url}
DELETE /pages/{url}
```

> Note: `{url}` is the page slug, not the numeric page ID.

#### Quizzes (Optional Cleanup)

```http
GET    /quizzes
DELETE /quizzes/{id}
```

### Deletion Order

1. Clear module prerequisites
2. Delete modules (highest position first)
3. Delete quizzes/pages

> Module deletion does **not** delete pages.

---

## Files to Create

### 1. `canvas_config.json`

```json
{
  "base_url": "",
  "api_token": "",
  "course_id": ""
}
```

All configuration must come from this file.

---

### 2. Fragment Files

Folder example:

```text
fragments/
├── quick_recap.html
├── authentication_flow.html
└── ...
```

Each file contains only:

```html
<div class="content-card">
  ...
</div>
```

One fragment per submodule.

---

### 3. Scoped CSS (`lms_styles.css`)

All selectors must be scoped:

```css
#lms-root.lms-content .grid-box {
  ...
}
```

Wrapper:

```css
#lms-root.lms-content {
  max-width: 100%;
  margin: 0;
  padding: 0;
}
```

Do not add extra page padding or max-width.

---

### 4. Build Script (`build_modules_json.py`)

Generates:

```json
{
  "modules": [
    {
      "name": "Module Name",
      "position": 1,
      "published": true,
      "items": [
        {
          "type": "page",
          "title": "Page Title",
          "url": "page-slug",
          "position": 1,
          "published": true,
          "content": "<wrapped html>"
        }
      ]
    }
  ]
}
```

### Page Wrapping Format

```html
<div id="lms-root" class="lms-content">
  <style>{css}</style>
  {fragment}
</div>
```

### Required Processing

Before wrapping:

* Locate the first `<h2>` inside `.content-card`
* Remove it

This prevents duplicate page titles in Canvas.

---

### 5. Deploy Script (`deploy.py`)

#### Responsibilities

##### Load Configuration

```python
canvas_config.json
```

##### Verify Target Course

Print course name from:

```http
GET /
```

##### Destructive Wipe (Only After Confirmation)

1. Clear prerequisites
2. Delete modules in descending position order

##### Deploy Modules

For each page:

1. Paginated GET `/pages`
2. Find exact title match

If found:

```http
PUT /pages/{slug}
```

Update content only.

If not found:

```http
POST /pages
```

Create page with explicit slug:

```json
{
  "wiki_page": {
    "title": "...",
    "url": "desired-slug"
  }
}
```

##### Link Page Into Module

```http
POST /modules/{id}/items
```

##### Publish Modules

After creation.

---

### 6. Cleanup Script (`cleanup_unused_pages.py`)

#### Features

* Paginated page retrieval
* Paginated module-item retrieval
* Detect orphaned pages
* Support:

```bash
--dry-run
```

Delete pages whose slugs are not referenced by any module item.

---

## HTML Rules

### Allowed

```html
<details>
  <summary>Show Answer</summary>
  ...
</details>
```

### Not Allowed

```html
<script>
```

```html
onclick=""
onchange=""
```

Canvas strips these.

---

### Images

❌ Avoid:

```html
<img src="./image.png">
```

✅ Use:

```html
<img src="https://example.com/image.png">
```

---

### JSON Examples

Prefer styled spans:

```html
<span class="code-line indent-1">
```

with CSS classes:

```css
.bracket
.key
.string
.number
.boolean
```

instead of plain:

```html
<pre><code>
```

---

### Visualize UI Tabs

If source HTML contains JS-powered tabs:

* Remove toggle behavior
* Show JSON only

OR

* Show static visual layout below the JSON

---

### Fragment Titles

Keep:

```html
<h2>Page Title</h2>
```

inside fragments.

The build script removes the first `<h2>` automatically.

---

## Environment

### Python

```bash
python3
```

### Requests

If unavailable:

```bash
python3 -m venv .venv
.venv/bin/pip install requests
```

Run scripts via:

```bash
.venv/bin/python script.py
```

Do not create `requirements.txt` unless requested.

---

## Deployment Workflow

1. Read module structure and HTML.
2. Create/update:

   * `build_modules_json.py`
   * `deploy.py`
   * `cleanup_unused_pages.py`
3. Run build script.
4. Print generated module tree.
5. Wait for approval.
6. Deploy only after explicit confirmation.
7. Run cleanup with:

```bash
python cleanup_unused_pages.py --dry-run
```

8. Show orphan list.
9. Delete orphans after approval.

---

## Critical Constraints

* No duplicate `<h2>` titles in Canvas pages.
* No wrapper padding/max-width beyond:

  ```css
  max-width: 100%;
  margin: 0;
  padding: 0;
  ```

* No `<script>` tags.
* No inline event handlers.
* No deployment without confirmation.
* Always use pagination when listing pages/modules.
