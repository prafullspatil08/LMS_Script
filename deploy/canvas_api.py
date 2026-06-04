#!/usr/bin/env python3
"""Canvas LMS REST API client (stdlib only — no external dependencies).

Guarantees enforced here:
  * Authorization: Bearer <token> on every request
  * EVERY list call uses per_page=100 and follows the Link header
    (rel="next") until pagination is fully exhausted
  * Automatic retry with exponential backoff on 429 / rate-limit 403 / 5xx
  * Gentle pacing between requests + X-Rate-Limit-Remaining awareness
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

# Use certifi CA bundle when available; fall back to system trust store.
try:  # pragma: no cover
    import ssl
    import certifi
    _SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except Exception:  # certifi not installed — system default is fine
    _SSL_CTX = None


class CanvasAPIError(Exception):
    """Raised when the Canvas API returns a non-retryable error."""

    def __init__(self, status, message, url):
        self.status = status
        self.url = url
        super().__init__("HTTP %s for %s :: %s" % (status, url, message))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Opener that surfaces 3xx as HTTPError instead of auto-following.

    Needed for the Canvas 3-step file upload: the post-upload redirect must
    be followed manually WITH the Authorization header re-attached.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class CanvasClient:
    def __init__(self, base_url, token, course_id,
                 delay_ms=150, max_retries=5, timeout=60, verbose=True):
        self.base = base_url.rstrip("/")
        self.token = token
        self.course_id = str(course_id)
        self.delay = max(0, delay_ms) / 1000.0
        self.max_retries = max_retries
        self.timeout = timeout
        self.verbose = verbose
        self._last_t = 0.0
        self.request_count = 0

    # ------------------------------------------------------------------ #
    # low-level transport
    # ------------------------------------------------------------------ #
    def _headers(self):
        return {
            "Authorization": "Bearer %s" % self.token,
            "Accept": "application/json",
        }

    def _pace(self):
        wait = self.delay - (time.monotonic() - self._last_t)
        if wait > 0:
            time.sleep(wait)
        self._last_t = time.monotonic()

    def request(self, method, path, params=None, body=None, raw_url=None):
        """One API call. Returns (parsed_json_or_None, response_headers)."""
        if raw_url:
            url = raw_url
        else:
            url = path if path.startswith("http") else self.base + "/api/v1" + path
            if params:
                sep = "&" if "?" in url else "?"
                url = url + sep + urllib.parse.urlencode(params, doseq=True)

        payload = None
        headers = self._headers()
        if body is not None:
            payload = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"

        last_err = None
        for attempt in range(self.max_retries):
            self._pace()
            self.request_count += 1
            req = urllib.request.Request(url, data=payload, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout, context=_SSL_CTX) as resp:
                    text = resp.read().decode("utf-8", "replace")
                    data = json.loads(text) if text.strip() else None
                    # back off proactively when the rate-limit bucket runs low
                    remaining = resp.headers.get("X-Rate-Limit-Remaining")
                    if remaining is not None:
                        try:
                            if float(remaining) < 50:
                                time.sleep(1.0)
                        except ValueError:
                            pass
                    return data, resp.headers
            except urllib.error.HTTPError as e:
                etext = e.read().decode("utf-8", "replace")
                throttled = e.code == 429 or (e.code == 403 and "Rate Limit" in etext)
                transient = throttled or 500 <= e.code < 600
                if transient and attempt < self.max_retries - 1:
                    backoff = min(2 ** attempt, 30) + (1.0 if throttled else 0.0)
                    if self.verbose:
                        print("    [retry] HTTP %s on %s %s — sleeping %.1fs"
                              % (e.code, method, url, backoff), file=sys.stderr)
                    time.sleep(backoff)
                    last_err = e
                    continue
                raise CanvasAPIError(e.code, etext[:600], url) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
                if attempt < self.max_retries - 1:
                    time.sleep(min(2 ** attempt, 30))
                    last_err = e
                    continue
                raise CanvasAPIError(0, str(e), url) from None
        raise CanvasAPIError(0, "retries exhausted: %s" % last_err, url)

    # ------------------------------------------------------------------ #
    # pagination (MANDATORY for all list endpoints)
    # ------------------------------------------------------------------ #
    @staticmethod
    def _next_link(link_header):
        if not link_header:
            return None
        for chunk in link_header.split(","):
            parts = chunk.split(";")
            if len(parts) < 2:
                continue
            url = parts[0].strip().strip("<>")
            for p in parts[1:]:
                if p.strip().replace("'", '"') in ('rel="next"', "rel=next"):
                    return url
        return None

    def get(self, path, params=None):
        data, _ = self.request("GET", path, params=params)
        return data

    def get_all(self, path, params=None):
        """Exhaust pagination: per_page=100 + follow Link rel="next"."""
        p = dict(params or {})
        p["per_page"] = 100
        url = self.base + "/api/v1" + path + "?" + urllib.parse.urlencode(p, doseq=True)
        out = []
        hops = 0
        while url:
            data, headers = self.request("GET", None, raw_url=url)
            if isinstance(data, list):
                out.extend(data)
            elif data is not None:
                out.append(data)
            url = self._next_link(headers.get("Link") or headers.get("link"))
            hops += 1
            if hops > 1000:
                raise CanvasAPIError(0, "pagination runaway (>1000 pages)", path)
        return out

    def post(self, path, body):
        return self.request("POST", path, body=body)[0]

    def put(self, path, body):
        return self.request("PUT", path, body=body)[0]

    def delete(self, path):
        return self.request("DELETE", path)[0]

    # ------------------------------------------------------------------ #
    # course-scoped helpers (every list is fully paginated)
    # ------------------------------------------------------------------ #
    def cpath(self, sub=""):
        return "/courses/%s%s" % (self.course_id, sub)

    def get_self(self):
        return self.get("/users/self")

    def get_course(self):
        return self.get(self.cpath())

    # -- pages --
    def list_pages(self):
        return self.get_all(self.cpath("/pages"))

    def get_page(self, url_or_id):
        return self.get(self.cpath("/pages/%s" % urllib.parse.quote(str(url_or_id), safe="")))

    def create_page(self, title, body, published):
        return self.post(self.cpath("/pages"),
                         {"wiki_page": {"title": title, "body": body, "published": bool(published)}})

    def update_page(self, url_or_id, fields):
        return self.put(self.cpath("/pages/%s" % urllib.parse.quote(str(url_or_id), safe="")),
                        {"wiki_page": fields})

    def delete_page(self, url_or_id):
        return self.delete(self.cpath("/pages/%s" % urllib.parse.quote(str(url_or_id), safe="")))

    # -- modules --
    def list_modules(self):
        return self.get_all(self.cpath("/modules"))

    def create_module(self, name, position=None):
        m = {"name": name}
        if position is not None:
            m["position"] = position
        return self.post(self.cpath("/modules"), {"module": m})

    def update_module(self, module_id, fields):
        return self.put(self.cpath("/modules/%s" % module_id), {"module": fields})

    # -- module items --
    def list_module_items(self, module_id):
        return self.get_all(self.cpath("/modules/%s/items" % module_id))

    def create_module_item(self, module_id, item):
        return self.post(self.cpath("/modules/%s/items" % module_id), {"module_item": item})

    def update_module_item(self, module_id, item_id, fields):
        return self.put(self.cpath("/modules/%s/items/%s" % (module_id, item_id)),
                        {"module_item": fields})

    # -- other lookups (paginated, used by validation) --
    def list_assignments(self):
        return self.get_all(self.cpath("/assignments"))

    def list_files(self):
        return self.get_all(self.cpath("/files"))

    # ------------------------------------------------------------------ #
    # file upload (Canvas 3-step flow)
    # ------------------------------------------------------------------ #
    def upload_file(self, filepath, parent_folder_path="page-assets",
                    name=None, on_duplicate="overwrite"):
        """Upload a local file into course files. Returns the file JSON
        (contains id and a download url that includes the verifier token)."""
        name = name or os.path.basename(filepath)
        size = os.path.getsize(filepath)

        # step 1: tell Canvas about the file
        step1 = self.post(self.cpath("/files"), {
            "name": name,
            "size": size,
            "parent_folder_path": parent_folder_path,
            "on_duplicate": on_duplicate,
        })
        upload_url = step1["upload_url"]
        upload_params = step1.get("upload_params") or {}

        # step 2: multipart POST to the returned URL (no Authorization header;
        # the URL is pre-signed). "file" must be the LAST field.
        boundary = uuid.uuid4().hex
        chunks = []
        for k, v in upload_params.items():
            chunks.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                           % (boundary, k, v)).encode("utf-8"))
        with open(filepath, "rb") as fh:
            blob = fh.read()
        chunks.append(("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
                       "Content-Type: application/octet-stream\r\n\r\n" % (boundary, name)).encode("utf-8"))
        chunks.append(blob)
        chunks.append(("\r\n--%s--\r\n" % boundary).encode("utf-8"))
        payload = b"".join(chunks)

        req = urllib.request.Request(
            upload_url, data=payload, method="POST",
            headers={"Content-Type": "multipart/form-data; boundary=%s" % boundary})
        opener = urllib.request.build_opener(_NoRedirect)
        if _SSL_CTX is not None:
            opener.add_handler(urllib.request.HTTPSHandler(context=_SSL_CTX))
        try:
            with opener.open(req, timeout=300) as resp:
                text = resp.read().decode("utf-8", "replace")
                return json.loads(text) if text.strip() else None
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303):
                # step 3: confirm upload — follow redirect WITH auth
                loc = e.headers.get("Location")
                data, _ = self.request("GET", None, raw_url=loc)
                return data
            raise CanvasAPIError(e.code, e.read().decode("utf-8", "replace")[:600],
                                 upload_url) from None
