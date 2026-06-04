# Canvas LMS Deployment Pipeline

Self-contained, zero-dependency (Python 3 stdlib) pipeline that deploys course
HTML content into Canvas LMS — idempotently, duplicate-safe, and with full
pagination on every lookup.

```
deploy/
├── deploy.py                 # orchestrator CLI (plan → execute → verify)
├── canvas_api.py             # Canvas REST client (auth, pagination, retries, uploads)
├── content.py                # SPA section splitting, HTML cleanup, slugs, fingerprints
├── guards.py                 # Canvas-sanitizer compatibility checks
├── config.example.json       # copy to config.json and fill in
└── structure.example.json    # copy to structure.json and fill in
```

## Quick start

```bash
cp deploy/config.example.json deploy/config.json        # edit base_url + course_id
printf '%s' 'YOUR_CANVAS_TOKEN' > .canvas_token          # gitignored
# describe modules/pages in deploy/structure.json, put HTML under content/

python3 deploy/deploy.py --dry-run     # validate + show the full plan, change nothing
python3 deploy/deploy.py               # deploy + verify
python3 deploy/deploy.py --verify-only # re-check an earlier deployment
```

Default flag values: `--config deploy/config.json --structure deploy/structure.json`.

## Token resolution (in priority order)

1. env var `CANVAS_API_TOKEN` (name configurable via `token_env`)
2. one-line file `.canvas_token` (configurable via `token_file`; **gitignored**)
3. `"token"` field in config.json (discouraged)

## Structure file

* `source.file` — optional SPA-style HTML containing `<section id="...">` blocks
* each module item is **one** of:
  * `"section_id"` — extracted from the SPA file (or per-item `"source_file"`)
  * `"html_file"` — standalone page HTML
  * `"page_url"` — link an already-existing Canvas page into the module
* optional per item: `indent`, `published`, `expected_url`

## What the pipeline guarantees

| Requirement | How |
|---|---|
| Pagination exhausted | every list call sends `per_page=100` and follows `Link: rel="next"` to the end (`canvas_api.get_all`) |
| No duplicate pages | full page inventory fetched first; match by exact → normalized title → predicted slug; matches are **updated**, never re-created |
| No `-2`/`-3` URL suffixes | creation result compared against predicted slug; any suffix is flagged loudly in execute **and** verify |
| Module/page ordering | new modules appended (existing order untouched); item order normalized to the structure (`enforce_item_order`) |
| Idempotent re-runs | re-running produces `UPDATE`/`KEEP` only |
| Rate limits | request pacing, `X-Rate-Limit-Remaining` awareness, exponential backoff on 429/403-throttle/5xx |
| Content integrity proven | after deploy, every page is re-fetched and checked: start + end text markers present, size delta, publish state, clean URL |

## Canvas sanitizer constraints (observed on this instance — enforced by `guards.py`)

| Content | Sanitizer behavior | What to do instead |
|---|---|---|
| `<svg>` | stripped entirely | `--convert-svg` uploads each SVG as a course file and embeds `<img>` (verifier URL included) |
| inline `style="..."` | stripped | put styling in a `<style>` block |
| `<style>` blocks | kept, but **property-filtered** | see next rows |
| `font-weight` | removed | use `<strong>`/`<b>` |
| `display:grid`, `grid-*` | removed | `inline-block` / `calc()` layouts (both survive) |
| `@media`, `--vars`, `var()` | removed | fixed fluid layouts; no breakpoints |
| literal `</style` inside CSS | **FATAL** — truncates the page | guard blocks deployment |
| `<script>`, `<link>`, `<meta>` | stripped | cleaner removes them pre-upload |
| course-file embeds | need `verifier=` URLs | uploads use the API-returned verifier URL |

Guard **ERRORs** abort the run (override with `--force`); `--strict` promotes
warnings to fatal.

## Useful flags

| Flag | Effect |
|---|---|
| `--dry-run` | full validation + plan, zero changes |
| `--verify-only` | re-run the verification suite only |
| `--convert-svg` | inline SVG → uploaded image files |
| `--upload-assets` | relative `src`/`href` files → course files |
| `--only "Module 2"` | restrict run to matching module names |
| `--delete-duplicate-pages` | remove pre-existing duplicates of deployed titles (destructive, off by default) |
| `--report out.json` | write machine-readable deployment report |

Exit codes: `0` ok · `1` config/input error · `2` guard errors · `3` verification failed.
