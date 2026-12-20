#!/usr/bin/env python3
"""Validator and deterministic generator for IranRouter/awesome-ai-iran.

Single source of truth: data/resources.json
Generates:
  - README.md (bilingual Awesome-list format)
  - site/resources.json (clean JSON consumed by GitHub Pages)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

BAD_BRAND_RE = re.compile("ایران[\u200c\u200d\u200e\u200f]+روتر|ایرانروتر")
CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]")
ALLOWED_TYPES = {"library", "model", "dataset", "hub", "project", "service", "data", "resource", "list", "guide"}


def load_catalog(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _validate_url(url: str, label: str) -> list[str]:
    issues: list[str] = []
    if not isinstance(url, str) or not url.strip():
        return [f"{label}: missing URL."]
    if CONTROL_CHAR_RE.search(url):
        return [f"{label}: URL contains invalid control characters."]
    parsed = urlparse(url.strip())
    if parsed.scheme.lower() != "https" or not parsed.netloc:
        issues.append(f"{label}: URL must use HTTPS ({url!r}).")
    if parsed.username or parsed.password:
        issues.append(f"{label}: URL must not include embedded credentials.")
    return issues


def validate_catalog(data: Any) -> list[str]:
    issues: list[str] = []
    if not isinstance(data, dict):
        return ["Catalog root must be a JSON object."]

    categories = data.get("categories")
    resources = data.get("resources")
    if not isinstance(categories, list) or not categories:
        return ["Catalog must contain a non-empty 'categories' list."]
    if not isinstance(resources, list) or not resources:
        return ["Catalog must contain a non-empty 'resources' list."]

    category_ids: set[str] = set()
    for idx, cat in enumerate(categories):
        label = f"categories[{idx}]"
        if not isinstance(cat, dict):
            issues.append(f"{label}: must be an object.")
            continue
        cid = str(cat.get("id") or "").strip()
        if not cid:
            issues.append(f"{label}: missing 'id'.")
            continue
        if cid in category_ids:
            issues.append(f"{label}: duplicate category id {cid!r}.")
        category_ids.add(cid)
        for field in ("title_fa", "title_en", "description_fa"):
            val = str(cat.get(field) or "").strip()
            if not val:
                issues.append(f"{label}: missing {field!r}.")
            elif BAD_BRAND_RE.search(val):
                issues.append(f"{label}.{field}: use 'ایران روتر' with a regular space.")

    seen_urls: set[str] = set()
    seen_names: set[str] = set()
    for idx, res in enumerate(resources):
        label = f"resources[{idx}]"
        if not isinstance(res, dict):
            issues.append(f"{label}: must be an object.")
            continue
        name = str(res.get("name") or "").strip()
        if not name:
            issues.append(f"{label}: missing 'name'.")
        else:
            key_name = name.lower()
            if key_name in seen_names:
                issues.append(f"{label}: duplicate resource name {name!r}.")
            seen_names.add(key_name)

        url = str(res.get("url") or "").strip()
        issues.extend(_validate_url(url, f"{label} ({name or 'unnamed'})"))
        canonical = url.rstrip("/").lower()
        if canonical:
            if canonical in seen_urls:
                issues.append(f"{label}: duplicate URL {url!r}.")
            seen_urls.add(canonical)

        cat_id = str(res.get("category") or "").strip()
        if cat_id not in category_ids:
            issues.append(f"{label}: unknown category {cat_id!r}.")

        res_type = str(res.get("type") or "").strip()
        if res_type not in ALLOWED_TYPES:
            issues.append(f"{label}: unsupported type {res_type!r}.")

        for field in ("desc_fa", "desc_en"):
            val = str(res.get(field) or "").strip()
            if not val:
                issues.append(f"{label}: missing {field!r}.")
            elif BAD_BRAND_RE.search(val):
                issues.append(f"{label}.{field}: use 'ایران روتر' with a regular space.")

        if BAD_BRAND_RE.search(name):
            issues.append(f"{label}.name: use 'ایران روتر' with a regular space.")

        tags = res.get("tags")
        if not isinstance(tags, list) or not tags or not all(isinstance(t, str) and t.strip() for t in tags):
            issues.append(f"{label}: 'tags' must be a non-empty list of strings.")

    return issues


def safe_json_for_script(obj: Any) -> str:
    """Serialize JSON safely so it can never break out of a <script> element."""
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def render_readme(data: dict[str, Any]) -> str:
    categories = data["categories"]
    resources = data["resources"]
    grouped: dict[str, list[dict[str, Any]]] = {cat["id"]: [] for cat in categories}
    for res in resources:
        grouped[res["category"]].append(res)

    total = len(resources)
    updated_at = str(data.get("updated_at") or "")

    lines: list[str] = [
        '<p align="center">',
        '  <a href="https://iranrouter.github.io/awesome-ai-iran/"><img src="./assets/icon.svg" alt="Awesome AI Iran" width="68" height="68"></a>',
        "</p>",
        "",
        '<h1 align="center">Awesome AI Iran | منابع منتخب هوش مصنوعی در ایران</h1>',
        "",
        '<p align="center">',
        '  <a href="https://iranrouter.github.io/awesome-ai-iran/"><img alt="Interactive Directory" src="https://img.shields.io/badge/Interactive%20Directory-iranrouter.github.io-c7682b?style=flat-square"></a>',
        f'  <img alt="Verified Resources" src="https://img.shields.io/badge/Resources-{total}%20verified-27457f?style=flat-square">',
        '  <a href="https://github.com/IranRouter/awesome-ai-iran/issues/new?template=add-resource.yml"><img alt="Suggest a Resource" src="https://img.shields.io/badge/PRs-welcome-176b43?style=flat-square"></a>',
        "</p>",
        "",
        '<div dir="rtl">',
        "",
        "فهرست جامع، ساختاریافته و راستی‌آزمایی‌شده از **کتابخانه‌ها، مدل‌های زبانی فارسی، دیتاست‌ها، ابزارهای گفتار، فونت و منابع یادگیری هوش مصنوعی در ایران**.",
        "",
        "- **جست‌وجو و مرور آنلاین:** [iranrouter.github.io/awesome-ai-iran](https://iranrouter.github.io/awesome-ai-iran/) (با فونت وزیرمتن و فیلتر دسته‌ای)",
        f"- **منبع واحد داده:** [`data/resources.json`](data/resources.json) ({total} منبع بررسی‌شده — آخرین به‌روزرسانی: `{updated_at}`)",
        "- **پیشنهاد منبع جدید:** یک [Issue با فرم آماده](https://github.com/IranRouter/awesome-ai-iran/issues/new?template=add-resource.yml) باز کنید یا مستقیم Pull Request بفرستید.",
        "- این فهرست با همکاری جامعه متن‌باز و توسط [ایران روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=readme-intro-fa) (`iranrouter.com`) نگهداری می‌شود.",
        "",
        "## فهرست دسته‌ها",
        "",
    ]

    for cat in categories:
        count = len(grouped[cat["id"]])
        lines.append(f"- [{cat['title_fa']} — {cat['title_en']}](#{cat['id']}) ({count})")

    lines.append("")

    for cat in categories:
        items = grouped[cat["id"]]
        lines.extend(
            [
                f'<a id="{cat["id"]}"></a>',
                f"## {cat['title_fa']}",
                "",
                cat["description_fa"],
                "",
                "| منبع | توضیح | برچسب‌ها |",
                "|---|---|---|",
            ]
        )
        for item in items:
            tags = " · ".join(f"`{t}`" for t in item["tags"])
            safe_name = item["name"].replace("|", "\\|")
            safe_desc = item["desc_fa"].replace("|", "\\|")
            lines.append(f"| [{safe_name}]({item['url']}) | {safe_desc} | {tags} |")
        lines.append("")

    lines.extend(
        [
            "## مشارکت",
            "",
            "برای افزودن منبع جدید فقط فایل [`data/resources.json`](data/resources.json) را ویرایش کنید و اسکریپت زیر را اجرا کنید تا `README.md` و `site/resources.json` به‌صورت خودکار به‌روزرسانی شوند:",
            "",
            "</div>",
            "",
            "```bash",
            "python3 scripts/build_and_validate.py",
            "python3 -m unittest discover -s tests -v",
            "```",
            "",
            "---",
            "",
            "## English Summary",
            "",
            "A curated, schema-validated, bilingual directory of open-source **Persian & Iranian AI resources**: NLP toolkits (`Hazm`, `Hezar`, `DadmaTools`, `Parsivar`, `Shekar`), Persian models & labs (`ParsBERT`, `Dorna`, `Maral`, `HooshvareLab`, `PartAI`, `ViraIntelligentDataMining`), datasets & benchmarks (`ParsiNLU`, `PersianQA`, `FarsTail`), speech tools, fonts (`Vazirmatn`), infrastructure, and learning resources.",
            "",
            "- Browse interactively: [iranrouter.github.io/awesome-ai-iran](https://iranrouter.github.io/awesome-ai-iran/)",
            "- Maintained openly by [IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=readme-en) (`iranrouter.com`) — the official AI API gateway for Iran (one `ir-` key, 570+ models, Rial billing).",
            "- Related repositories: [`examples`](https://github.com/IranRouter/examples) · [`ai-coding-setup`](https://github.com/IranRouter/ai-coding-setup) · [`telegram-ai-bot-template`](https://github.com/IranRouter/telegram-ai-bot-template) · [`models.dev`](https://github.com/IranRouter/models.dev)",
            "",
            '<div dir="rtl">',
            "",
            "> تنها وب‌سایت رسمی برند ایران روتر **iranrouter.com** است.",
            "",
            "</div>",
            "",
            "## Contributing & Security",
            "",
            "See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).",
            "",
            "## License",
            "",
            "MIT. See [LICENSE](LICENSE).",
            "",
        ]
    )

    return "\n".join(lines)


def sync_outputs(root: Path, check_only: bool = False) -> int:
    catalog_path = root / "data" / "resources.json"
    data = load_catalog(catalog_path)
    issues = validate_catalog(data)
    if issues:
        for issue in issues:
            print(f"[FAIL] {issue}", file=sys.stderr)
        return 1

    expected_readme = render_readme(data)
    expected_site_json = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    readme_path = root / "README.md"
    site_json_path = root / "site" / "resources.json"

    if check_only:
        drift = False
        if not readme_path.is_file() or readme_path.read_text(encoding="utf-8") != expected_readme:
            print("[DRIFT] README.md is out of sync with data/resources.json", file=sys.stderr)
            drift = True
        if not site_json_path.is_file() or site_json_path.read_text(encoding="utf-8") != expected_site_json:
            print("[DRIFT] site/resources.json is out of sync with data/resources.json", file=sys.stderr)
            drift = True
        return 1 if drift else 0

    readme_path.write_text(expected_readme, encoding="utf-8")
    site_json_path.parent.mkdir(parents=True, exist_ok=True)
    site_json_path.write_text(expected_site_json, encoding="utf-8")
    print(f"[OK] Generated README.md and site/resources.json ({len(data['resources'])} resources).")
    return 0


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Block HTTPS-to-HTTP downgrade redirects while checking resource links."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old_scheme = urlparse(req.full_url).scheme.lower()
        new_scheme = urlparse(newurl).scheme.lower()
        if old_scheme == "https" and new_scheme != "https":
            raise ValueError(f"Refusing insecure redirect from HTTPS to {new_scheme or 'unknown'}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _format_http_error_or_fetch(url: str, timeout: float) -> int:
    opener = urllib.request.build_opener(SafeRedirectHandler())
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "awesome-ai-iran-link-checker/1.0"},
    )
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as exc:
        if exc.code not in {403, 405}:
            return exc.code
    get_req = urllib.request.Request(
        url,
        method="GET",
        headers={"User-Agent": "awesome-ai-iran-link-checker/1.0"},
    )
    try:
        with opener.open(get_req, timeout=timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as get_exc:
        return get_exc.code


def check_links(data: dict[str, Any], timeout: float = 12.0) -> int:
    failures = 0
    for item in data["resources"]:
        url = item["url"]
        if not url.startswith("https://"):
            print(f"[FAIL] {item['name']}: non-HTTPS URL {url}", file=sys.stderr)
            failures += 1
            continue
        try:
            status = _format_http_error_or_fetch(url, timeout)
        except OSError as exc:
            print(f"[FAIL] {item['name']}: {url} -> {exc}", file=sys.stderr)
            failures += 1
            continue

        if status >= 400:
            print(f"[FAIL] {item['name']}: {url} -> HTTP {status}", file=sys.stderr)
            failures += 1
        else:
            print(f"[OK] {status} {item['name']}")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and build awesome-ai-iran outputs.")
    parser.add_argument("--check", action="store_true", help="Fail if generated outputs are out of sync.")
    parser.add_argument("--check-links", action="store_true", help="Opt-in HTTP check for all resource URLs.")
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    code = sync_outputs(root, check_only=args.check)
    if code != 0:
        return code
    if args.check_links:
        return check_links(load_catalog(root / "data" / "resources.json"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
