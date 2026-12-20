"""Offline unit tests for awesome-ai-iran catalog validation, generator, and site."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_and_validate as bv

BAD_BRAND_RE = re.compile("ایران[\u200c\u200d\u200e\u200f]+روتر|ایرانروتر")


def _sample_catalog() -> dict:
    return {
        "updated_at": "2026-12-20",
        "categories": [
            {
                "id": "nlp",
                "title_fa": "پردازش متن فارسی",
                "title_en": "Persian NLP",
                "icon": "i-text",
                "description_fa": "کتابخانه‌های پردازش زبان فارسی.",
            }
        ],
        "resources": [
            {
                "name": "Hazm",
                "url": "https://github.com/roshan-research/hazm",
                "category": "nlp",
                "desc_fa": "کتابخانه محبوب پردازش متن فارسی.",
                "desc_en": "Popular Python library for Persian NLP.",
                "tags": ["python", "nlp"],
                "type": "library",
            }
        ],
    }


class ValidationTests(unittest.TestCase):
    def test_valid_catalog_passes(self):
        self.assertEqual(bv.validate_catalog(_sample_catalog()), [])

    def test_rejects_insecure_http_url(self):
        data = _sample_catalog()
        data["resources"][0]["url"] = "http://github.com/roshan-research/hazm"
        issues = bv.validate_catalog(data)
        self.assertTrue(any("HTTPS" in msg for msg in issues))

    def test_rejects_embedded_credentials_in_url(self):
        data = _sample_catalog()
        data["resources"][0]["url"] = "https://user:pass@github.com/a/b"
        issues = bv.validate_catalog(data)
        self.assertTrue(any("credentials" in msg for msg in issues))

    def test_rejects_duplicate_urls(self):
        data = _sample_catalog()
        data["resources"].append(dict(data["resources"][0], name="Hazm Dup"))
        issues = bv.validate_catalog(data)
        self.assertTrue(any("duplicate" in msg.lower() for msg in issues))

    def test_rejects_unknown_category(self):
        data = _sample_catalog()
        data["resources"][0]["category"] = "nonexistent"
        issues = bv.validate_catalog(data)
        self.assertTrue(any("category" in msg.lower() for msg in issues))

    def test_rejects_zwnj_in_brand_name(self):
        data = _sample_catalog()
        data["resources"][0]["desc_fa"] = "ساخته شده با ایران\u200cروتر"
        issues = bv.validate_catalog(data)
        self.assertTrue(any("ایران روتر" in msg for msg in issues))

    def test_rejects_javascript_scheme_url(self):
        data = _sample_catalog()
        data["resources"][0]["url"] = "javascript:alert(1)"
        issues = bv.validate_catalog(data)
        self.assertTrue(any("HTTPS" in msg for msg in issues))

    def test_redirect_handler_blocks_https_downgrade(self):
        handler = bv.SafeRedirectHandler()
        req = urllib.request.Request("https://github.com/IranRouter/awesome-ai-iran", method="HEAD")
        with self.assertRaises(ValueError):
            handler.redirect_request(req, None, 302, "Found", {}, "http://example.com/downgrade")


class GenerationTests(unittest.TestCase):
    def test_render_readme_is_deterministic_and_bilingual(self):
        data = _sample_catalog()
        r1 = bv.render_readme(data)
        r2 = bv.render_readme(data)
        self.assertEqual(r1, r2)
        self.assertIn("Hazm", r1)
        self.assertIn("ایران روتر", r1)
        self.assertIn("iranrouter.com", r1)
        self.assertIn("Persian NLP", r1)

    def test_inject_json_escapes_script_breakout(self):
        payload = {"evil": "</script><script>alert(1)</script>"}
        escaped = bv.safe_json_for_script(payload)
        self.assertNotIn("</script>", escaped)
        self.assertNotIn("<script>", escaped)
        self.assertEqual(json.loads(escaped), payload)

    def test_check_drift_detects_outdated_readme(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "site").mkdir()
            catalog = _sample_catalog()
            (root / "data" / "resources.json").write_text(
                json.dumps(catalog, ensure_ascii=False),
                encoding="utf-8",
            )
            (root / "README.md").write_text("stale", encoding="utf-8")
            (root / "site" / "resources.json").write_text("stale", encoding="utf-8")
            self.assertEqual(bv.sync_outputs(root, check_only=True), 1)
            self.assertEqual(bv.sync_outputs(root, check_only=False), 0)
            self.assertEqual(bv.sync_outputs(root, check_only=True), 0)


class RepoIntegrityTests(unittest.TestCase):
    def test_real_catalog_is_valid_and_in_sync(self):
        data = bv.load_catalog(REPO_ROOT / "data" / "resources.json")
        self.assertEqual(bv.validate_catalog(data), [])
        self.assertGreaterEqual(len(data["resources"]), 22)
        self.assertEqual(bv.sync_outputs(REPO_ROOT, check_only=True), 0)

    def test_site_security_font_favicon_and_brand(self):
        html_path = REPO_ROOT / "site" / "index.html"
        html = html_path.read_text(encoding="utf-8")
        self.assertIn("Content-Security-Policy", html)
        self.assertIn("safeHttpsUrl", html)
        self.assertIn("Vazirmatn", html)
        self.assertIn("favicon.svg", html)
        self.assertIn("ایران روتر", html)
        self.assertNotIn("innerHTML", html)
        self.assertNotIn("document.write", html)
        self.assertNotIn("eval(", html)
        self.assertTrue((REPO_ROOT / "site" / "fonts" / "Vazirmatn-Variable.woff2").is_file())
        self.assertTrue((REPO_ROOT / "site" / "favicon.svg").is_file())
        self.assertTrue((REPO_ROOT / "assets" / "icon.svg").is_file())

    def test_no_zwnj_brand_name_anywhere(self):
        for path in REPO_ROOT.rglob("*"):
            if (
                ".git" in path.parts
                or "__pycache__" in path.parts
                or path.is_dir()
                or path.suffix in {".pyc", ".woff2"}
                or path.name in {"test_awesome.py", "build_and_validate.py"}
            ):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertIsNone(BAD_BRAND_RE.search(text), f"Use 'ایران روتر' with plain space in {path}")


if __name__ == "__main__":
    unittest.main()
