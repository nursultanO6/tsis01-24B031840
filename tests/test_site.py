#!/usr/bin/env python3
"""Static checks for the TSIS #01 website. Uses only Python's standard library."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Callable


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
HTML_PATH = SRC / "index.html"
CSS_PATH = SRC / "css" / "styles.css"
APP_PATH = SRC / "js" / "app.js"
CONTENT_PATH = SRC / "js" / "content.js"
REQUIRED_SECTIONS = (
    "intro",
    "education",
    "subjects",
    "activities",
    "projects",
    "plans",
    "contact",
    "privacy",
)
LANGUAGE_TEST_IDS = ("lang-kk", "lang-ru", "lang-en")
EXPECTED_CONTACT_URLS = {
    "https://github.com/nursultanO6/wine-ml-fastapi-docker",
    "https://www.linkedin.com/in/nursultan-ken/",
    "https://github.com/nursultanO6/",
    "https://www.instagram.com/kenzhegaliyev_n/",
}


class SiteHTMLParser(HTMLParser):
    """Collect only the HTML facts needed by these static checks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.sections: list[tuple[str | None, str | None]] = []
        self.ids: list[str] = []
        self.test_ids: list[str] = []
        self.navigation_links: list[str] = []
        self.links: list[dict[str, str]] = []
        self.asset_references: list[str] = []
        self.interactive_attributes: list[dict[str, str]] = []
        self.form_count = 0
        self.nav_depth = 0
        self.external_script_count = 0
        self.heading_levels: list[int] = []
        self.h1_count = 0
        self.localized_text: dict[str, list[str]] = {}
        self.localized_aria: dict[str, list[str]] = {}
        self.localized_lists: dict[str, list[list[str]]] = {}
        self._text_capture_stack: list[list[object]] = []
        self._list_capture_stack: list[dict[str, object]] = []
        self._active_list_item: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        if tag == "nav":
            self.nav_depth += 1
        if tag == "section":
            self.sections.append((values.get("data-section"), values.get("id")))
        if values.get("data-i18n"):
            self._text_capture_stack.append([tag, values["data-i18n"], []])
        if values.get("data-i18n-aria"):
            key = values["data-i18n-aria"]
            self.localized_aria.setdefault(key, []).append(values.get("aria-label", ""))
        if values.get("data-list"):
            self._list_capture_stack.append({"tag": tag, "key": values["data-list"], "items": []})
        if tag == "li" and self._list_capture_stack:
            self._active_list_item = []
        if values.get("id"):
            self.ids.append(values["id"])
        if values.get("data-testid"):
            self.test_ids.append(values["data-testid"])
        if tag == "a":
            href = values.get("href", "")
            self.links.append(values)
            if self.nav_depth and href.startswith("#"):
                self.navigation_links.append(href[1:])
        if tag in {"link", "script"}:
            reference = values.get("href", "") if tag == "link" else values.get("src", "")
            if reference:
                self.asset_references.append(reference)
            if tag == "script" and reference.startswith(("http://", "https://")):
                self.external_script_count += 1
        if tag == "form":
            self.form_count += 1
        if tag in {"input", "textarea", "select", "button"}:
            self.interactive_attributes.append(values)
        if re.fullmatch(r"h[1-6]", tag):
            self.heading_levels.append(int(tag[1]))
            if tag == "h1":
                self.h1_count += 1

    def handle_data(self, data: str) -> None:
        for capture in self._text_capture_stack:
            capture[2].append(data)
        if self._active_list_item is not None:
            self._active_list_item.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "nav":
            self.nav_depth = max(0, self.nav_depth - 1)
        if tag == "li" and self._active_list_item is not None and self._list_capture_stack:
            items = self._list_capture_stack[-1]["items"]
            items.append("".join(self._active_list_item))
            self._active_list_item = None
        if self._text_capture_stack and self._text_capture_stack[-1][0] == tag:
            _, key, pieces = self._text_capture_stack.pop()
            self.localized_text.setdefault(key, []).append("".join(pieces))
        if self._list_capture_stack and self._list_capture_stack[-1]["tag"] == tag:
            capture = self._list_capture_stack.pop()
            self.localized_lists[capture["key"]] = capture["items"]


def matching_brace(source: str, opening: int) -> int:
    """Return the closing brace while ignoring braces inside quoted strings."""
    depth = 0
    quote: str | None = None
    escaped = False
    for index in range(opening, len(source)):
        char = source[index]
        if quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            continue
        if char in {"\"", "'", "`"}:
            quote = char
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index
    raise ValueError("Unclosed locale object in content.js")


def extract_locale_objects(source: str) -> dict[str, dict[str, object]]:
    locale_starts = list(re.finditer(r"(?m)^ {2}(kk|ru|en):\s*\{", source))
    result: dict[str, dict[str, object]] = {}
    for match in locale_starts:
        locale = match.group(1)
        opening = source.find("{", match.start(), match.end())
        closing = matching_brace(source, opening)
        object_source = source[opening : closing + 1]
        object_source = re.sub(
            r"(?m)^(\s*)([A-Za-z][A-Za-z0-9]*)(\s*:)" ,
            r'\1"\2"\3',
            object_source,
        )
        object_source = re.sub(r",(\s*[}\]])", r"\1", object_source)
        result[locale] = json.loads(object_source)
    return result


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def build_checks(html: str, css: str, app: str, content_source: str) -> list[tuple[str, Callable[[], None]]]:
    parser = SiteHTMLParser()
    parser.feed(html)
    parser.close()
    locales = extract_locale_objects(content_source)
    source_files = (html, css, app, content_source)
    all_source = "\n".join(source_files)

    def check_english_fallback_matches_locale() -> None:
        normalize = lambda value: re.sub(r"\s+", " ", value).strip()
        title = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
        description = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\']([^"\']*)', html, re.I)
        assert_true(bool(title and description), "Static title or description is missing")
        assert_true(normalize(title.group(1)) == locales["en"]["title"], "Static title differs from content.en")
        assert_true(normalize(description.group(1)) == locales["en"]["description"], "Static description differs from content.en")
        for key, fallback_values in parser.localized_text.items():
            expected = normalize(str(locales["en"].get(key, "")))
            assert_true(bool(expected), f"English locale value missing for data-i18n={key!r}")
            assert_true(all(normalize(value) == expected for value in fallback_values), f"Static data-i18n fallback differs from content.en for {key!r}: {fallback_values}")
        for key, fallback_values in parser.localized_aria.items():
            expected = normalize(str(locales["en"].get(key, "")))
            assert_true(bool(expected), f"English locale value missing for data-i18n-aria={key!r}")
            assert_true(all(normalize(value) == expected for value in fallback_values), f"Static aria-label fallback differs from content.en for {key!r}")
        for key, fallback_items in parser.localized_lists.items():
            expected = locales["en"].get(key)
            assert_true(isinstance(expected, list), f"English locale list missing for data-list={key!r}")
            actual_items = [normalize(item) for item in fallback_items]
            expected_items = [normalize(str(item)) for item in expected]
            assert_true(actual_items == expected_items, f"Static data-list fallback differs from content.en for {key!r}")
        expected_text_keys = {key for key, value in locales["en"].items() if isinstance(value, str)}
        expected_list_keys = {key for key, value in locales["en"].items() if isinstance(value, list)}
        assert_true(set(parser.localized_text) <= expected_text_keys, "Unexpected static text localization key")
        assert_true(set(parser.localized_lists) <= expected_list_keys, "Unexpected static list localization key")

    def check_neutral_kazakh_robotics_recognition() -> None:
        achievements = locales["kk"].get("achievements")
        assert_true(isinstance(achievements, list) and len(achievements) > 4, "Kazakh achievement list is missing")
        text = achievements[4]
        award_word = "\u043c\u0430\u0440\u0430\u043f\u0430\u0442\u0442\u0430\u043b\u0434\u044b"
        neutral_wording = "\u049a\u044b\u0442\u0430\u0439\u0434\u0430\u0493\u044b \u0445\u0430\u043b\u044b\u049b\u0430\u0440\u0430\u043b\u044b\u049b \u0440\u043e\u0431\u043e\u0442\u043e\u0442\u0435\u0445\u043d\u0438\u043a\u0430 \u0436\u0430\u0440\u044b\u0441\u044b\u043d\u0430 \u049b\u0430\u0442\u044b\u0441\u049b\u0430\u043d\u044b \u04af\u0448\u0456\u043d \u0442\u0430\u043d\u044b\u043b\u0434\u044b"
        assert_true(award_word not in text, "Kazakh robotics wording still implies an award")
        assert_true(text == neutral_wording, "Kazakh robotics wording differs from the approved neutral participation recognition")

    def check_charset() -> None:
        assert_true(bool(re.search(r'<meta\s+charset=["\']utf-8["\']', html, re.I)), "UTF-8 charset declaration missing")

    def check_viewport() -> None:
        assert_true(bool(re.search(r'<meta\s+name=["\']viewport["\'][^>]*content=["\']width=device-width,\s*initial-scale=1', html, re.I)), "Responsive viewport meta tag missing")

    def check_title() -> None:
        title = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
        assert_true(bool(title and len(re.sub(r"\s+", " ", title.group(1)).strip()) > 10), "Meaningful document title missing")

    checks: list[tuple[str, Callable[[], None]]] = [
        ("UTF-8 charset is declared", check_charset),
        ("Viewport supports device width", check_viewport),
        ("Default page title is meaningful", check_title),
        ("All static English fallbacks match content.en", check_english_fallback_matches_locale),
        ("Kazakh robotics recognition does not imply an award", check_neutral_kazakh_robotics_recognition),
    ]

    for section in REQUIRED_SECTIONS:
        def check_section(section: str = section) -> None:
            matches = [value for value, _ in parser.sections if value == section]
            assert_true(len(matches) == 1, f"Expected one data-section={section!r}; found {len(matches)}")
            ids = [element_id for value, element_id in parser.sections if value == section]
            assert_true(ids == [section], f"Section {section!r} must have matching stable id")

        checks.append((f"Required section exists once: {section}", check_section))

    for test_id in LANGUAGE_TEST_IDS:
        def check_language_marker(test_id: str = test_id) -> None:
            assert_true(parser.test_ids.count(test_id) == 1, f"Expected exactly one {test_id!r} button")

        checks.append((f"Exact language button marker: {test_id}", check_language_marker))

    def check_exact_language_marker_set() -> None:
        actual = {value for value in parser.test_ids if value.startswith("lang-")}
        assert_true(actual == set(LANGUAGE_TEST_IDS), f"Unexpected language markers: {sorted(actual)}")

    def check_menu_marker() -> None:
        assert_true(parser.test_ids.count("menu") == 1, "Expected exactly one data-testid=menu")

    def check_navigation_targets() -> None:
        assert_true(set(parser.navigation_links) == set(REQUIRED_SECTIONS), f"Navigation targets differ: {sorted(set(parser.navigation_links))}")

    def check_html_language() -> None:
        assert_true(bool(re.search(r"document\.documentElement\.lang\s*=\s*selectedLocale", app)), "Language switch does not update document.documentElement.lang")

    def check_locale_objects() -> None:
        assert_true(set(locales) == {"kk", "ru", "en"}, f"Locale objects found: {sorted(locales)}")

    def check_matching_locale_keys() -> None:
        key_sets = [set(locales[locale]) for locale in ("kk", "ru", "en")]
        assert_true(key_sets[0] == key_sets[1] == key_sets[2], "Locale objects do not have identical keys")

    def check_nonempty_locale_content() -> None:
        for locale, messages in locales.items():
            assert_true(all(isinstance(value, str) and value.strip() for value in messages.values() if isinstance(value, str)), f"Empty string in {locale}")
            assert_true(all(isinstance(value, list) and value and all(isinstance(item, str) and item.strip() for item in value) for value in messages.values() if isinstance(value, list)), f"Empty or invalid list content in {locale}")
            assert_true(all(key in messages for key in ("title", "description", "introTitle", "educationTitle", "subjectsTitle", "activitiesTitle", "projectsTitle", "plansTitle", "contactTitle", "privacyTitle")), f"Essential section copy missing in {locale}")

    def check_html_locale_keys() -> None:
        for attribute in ("data-i18n", "data-i18n-aria", "data-list"):
            for key in re.findall(rf'{attribute}=["\']([^"\']+)["\']', html):
                assert_true(all(key in locales[locale] for locale in ("kk", "ru", "en")), f"HTML key {key!r} missing from a locale")

    def check_locale_validation() -> None:
        assert_true(bool(re.search(r'const\s+LOCALES\s*=\s*\[\s*"kk"\s*,\s*"ru"\s*,\s*"en"\s*\]', app)), "Supported locale allowlist missing")
        assert_true("!hasLocale(requestedLocale)" in app and "hasOwnProperty.call(content, requestedLocale)" in app, "Language selection is not validated")

    def check_storage_failures_caught() -> None:
        for function_name in ("readSavedLocale", "writeSavedLocale"):
            match = re.search(rf"function\s+{function_name}\s*\([^)]*\)\s*\{{", app)
            assert_true(bool(match), f"Storage function {function_name} is missing")
            opening = app.find("{", match.start(), match.end())
            closing = matching_brace(app, opening)
            body = app[opening + 1 : closing]
            assert_true("try {" in body and "catch" in body, f"Storage errors are not caught in {function_name}")

    def check_mobile_destination_focus_source() -> None:
        assert_true(all(re.search(rf'<section[^>]*id="{section}"[^>]*tabindex="-1"', html) for section in REQUIRED_SECTIONS), "Every destination section must have tabindex=\"-1\"")
        nav_handler = re.search(r'navigation\.addEventListener\("click", \(event\) => \{(.*?)\n    \}\);', app, re.S)
        assert_true(bool(nav_handler), "Navigation click handler missing")
        body = nav_handler.group(1)
        assert_true("setMenuOpen(false)" in body and "destination.focus()" in body, "Navigation does not close the menu and focus the selected destination")
        assert_true("preventDefault" not in body, "Navigation handler prevents normal anchor navigation")
        escape_listener = re.search(r'document\.addEventListener\("keydown",\s*\(event\)\s*=>\s*\{', app)
        assert_true(bool(escape_listener), "Document keydown handler missing")
        escape_opening = app.find("{", escape_listener.start(), escape_listener.end())
        escape_closing = matching_brace(app, escape_opening)
        escape_body = app[escape_opening + 1:escape_closing]
        escape_condition = re.search(r'event\.key\s*===\s*["\']Escape["\']', escape_body)
        assert_true(bool(escape_condition), "Escape key condition missing")
        assert_true("setMenuOpen(false)" in escape_body and "menuButton.focus()" in escape_body, "Escape must close the menu and return focus to its button")

    def contrast_ratio(foreground: str, background: str) -> float:
        def luminance(color: str) -> float:
            channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
            linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4 for channel in channels]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]
        lighter, darker = sorted((luminance(foreground), luminance(background)), reverse=True)
        return (lighter + 0.05) / (darker + 0.05)

    def css_color_for(selector: str, property_name: str = "color") -> str:
        match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", css)
        assert_true(bool(match), f"CSS selector {selector!r} missing")
        color = re.search(rf"{property_name}\s*:\s*(#[0-9a-fA-F]{{6}})", match.group(1))
        assert_true(bool(color), f"{selector} lacks explicit {property_name}")
        return color.group(1)

    def check_section_index_contrast() -> None:
        foreground = css_color_for(".section-index")
        paper = css_color_for(":root", "--paper")
        mint = css_color_for(":root", "--mint-light")
        ratios = (contrast_ratio(foreground, paper), contrast_ratio(foreground, mint))
        assert_true(min(ratios) >= 4.8, f"Section index contrast ratios need >=4.8:1; found {ratios}")

    def check_activity_ordinal_contrast() -> None:
        foreground = css_color_for(".activity-list li::before")
        paper = css_color_for(":root", "--paper")
        ratio = contrast_ratio(foreground, paper)
        assert_true(ratio >= 4.8, f"Activity ordinal contrast needs >=4.8:1; found {ratio:.2f}:1")

    def check_contact_label_contrast() -> None:
        foreground = css_color_for(".contact-links a span:first-child")
        mint = css_color_for(":root", "--mint-light")
        ratio = contrast_ratio(foreground, mint)
        assert_true(ratio >= 4.8, f"Contact label contrast needs >=4.8:1; found {ratio:.2f}:1")

    def check_safe_dom_operations() -> None:
        assert_true("textContent" in app and "createElement(\"li\")" in app and "replaceChildren" in app, "List/content updates do not use safe DOM text operations")
        assert_true(not re.search(r"\binnerHTML\b|\beval\s*\(|\bdocument\.write\s*\(", app), "Unsafe HTML or code evaluation API found")

    def check_contact_email() -> None:
        assert_true(bool(re.search(r'href=["\']mailto:kenzhe12nur@gmail\.com["\']', html)), "Approved professional email link missing")

    def check_https_profile_and_project_links() -> None:
        external_links = {link.get("href", "") for link in parser.links if link.get("href", "").startswith(("https://", "http://"))}
        assert_true(EXPECTED_CONTACT_URLS <= external_links, f"Expected public profile/project URLs missing: {sorted(EXPECTED_CONTACT_URLS - external_links)}")
        assert_true(all(url.startswith("https://") for url in external_links), "A public external link does not use HTTPS")

    def check_external_links_safe() -> None:
        assert_true(all("noopener" in link.get("rel", "").split() and "noreferrer" in link.get("rel", "").split() for link in parser.links if link.get("target") == "_blank"), "New-tab link missing rel=noopener noreferrer")

    def check_no_forms_or_authentication() -> None:
        assert_true(parser.form_count == 0, "Contact or other form is present")
        assert_true(not re.search(r'<input\b|<textarea\b|type=["\']password|name=["\'](?:password|username|login)', html, re.I), "Authentication or visitor-input control found")

    def check_no_analytics_or_tracking_scripts() -> None:
        assert_true(parser.external_script_count == 0, "External script is present")
        assert_true(not re.search(r"gtag\s*\(|googletagmanager|google-analytics|segment\.io|clarity\.ms|document\.cookie", app + "\n" + html, re.I), "Analytics, tracking script or cookie access found")

    def check_skip_link() -> None:
        assert_true(bool(re.search(r'<a[^>]+class=["\'][^"\']*skip-link[^"\']*["\'][^>]+href=["\']#main-content["\']', html, re.I)), "Skip-to-content link missing")
        assert_true('id="main-content"' in html, "Skip-link destination missing")

    def check_language_pressed_state() -> None:
        assert_true(all(bool(re.search(rf'<button[^>]+data-testid=["\']{test_id}["\'][^>]+aria-pressed=', html, re.I)) for test_id in LANGUAGE_TEST_IDS), "Language buttons must be buttons with aria-pressed")
        assert_true('setAttribute("aria-pressed", String(isSelected))' in app, "Selected language state is not updated")

    def check_menu_expanded_state() -> None:
        assert_true(bool(re.search(r'<button[^>]+data-testid=["\']menu["\'][^>]+aria-expanded=', html, re.I)), "Menu button lacks aria-expanded")
        assert_true('setAttribute("aria-expanded", String(isOpen))' in app, "Menu state does not update aria-expanded")

    def check_visible_focus() -> None:
        assert_true(bool(re.search(r":focus-visible\s*\{[^}]*outline:\s*(?!none)[^;}]+", css, re.S)), "Visible keyboard focus style missing")

    def check_responsive_and_wrapping() -> None:
        assert_true("@media (max-width: 680px)" in css and "@media (max-width: 390px)" in css, "Narrow-screen layout rules missing")
        assert_true(bool(re.search(r"overflow-wrap:\s*anywhere", css)) and "grid-template-columns: minmax(0, 1fr)" in css, "Safe text wrapping or narrow layout rule missing")

    def check_reduced_motion() -> None:
        assert_true("@media (prefers-reduced-motion: reduce)" in css, "Reduced-motion preference is not supported")

    def check_local_assets_exist() -> None:
        missing: list[str] = []
        for reference in parser.asset_references:
            if reference.startswith(("http://", "https://", "data:")):
                continue
            local_path = (SRC / reference.split("?", 1)[0].split("#", 1)[0]).resolve()
            if SRC.resolve() not in local_path.parents and local_path != SRC.resolve():
                missing.append(reference)
            elif not local_path.is_file():
                missing.append(reference)
        assert_true(not missing, f"Broken local CSS/JavaScript source references: {missing}")

    def check_no_http_assets() -> None:
        urls = re.findall(r"https?://[^\s\"'<>]+", all_source)
        assert_true(all(url.startswith("https://") for url in urls), f"Insecure public URL found: {[url for url in urls if url.startswith('http://')]}")

    def check_basic_secret_patterns() -> None:
        patterns = (
            r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
            r"\bgh[pousr]_[A-Za-z0-9]{20,}\b",
            r"\bsk-[A-Za-z0-9]{20,}\b",
            r"\bAKIA[0-9A-Z]{16}\b",
            r"(?i)(?:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*[\"'][^\"']{6,}[\"']",
        )
        result = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
        tracked_paths = [ROOT / item.decode("utf-8") for item in result.stdout.split(b"\0") if item]
        text_extensions = {".md", ".txt", ".csv", ".html", ".css", ".js", ".json", ".py", ".mmd", ".puml", ".yml", ".yaml", ".xml", ".toml", ".ini", ".gitignore"}
        findings: list[str] = []
        for path in tracked_paths:
            if (path.suffix.lower() not in text_extensions and path.name != ".gitignore") or path == Path(__file__).resolve():
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeError, OSError):
                continue  # Binary or unreadable evidence is outside this text scan.
            for pattern in patterns:
                if re.search(pattern, text):
                    findings.append(f"{path.relative_to(ROOT)} ({pattern})")
        assert_true(not findings, f"Possible secret pattern in tracked text file: {findings}")

    def check_no_private_input_fields() -> None:
        sensitive_names = re.compile(r"(?:dob|birth|address|phone|mobile|national.?id|identification|grade|document|credential|password)", re.I)
        matches = [attrs for attrs in parser.interactive_attributes if any(sensitive_names.search(attrs.get(key, "")) for key in ("name", "id", "autocomplete", "aria-label"))]
        assert_true(not matches, f"Prohibited private input field or label found: {matches}")
        assert_true(parser.form_count == 0, "Private-data collection form found")

    def check_no_placeholder_copy() -> None:
        patterns = (r"lorem ipsum", r"\bTODO\b", r"coming soon", r"example\.com", r"your (?:name|email|phone)")
        findings = [pattern for pattern in patterns if re.search(pattern, all_source, re.I)]
        assert_true(not findings, f"Placeholder text found: {findings}")

    def check_document_outline() -> None:
        assert_true(parser.h1_count == 1, f"Expected one h1; found {parser.h1_count}")
        assert_true(parser.heading_levels and parser.heading_levels[0] == 1, "Main page heading is not the first heading")
        assert_true(not any(current - previous > 1 for previous, current in zip(parser.heading_levels, parser.heading_levels[1:])), "Heading hierarchy skips a level")

    def check_source_files_present() -> None:
        missing = [str(path.relative_to(ROOT)) for path in (HTML_PATH, CSS_PATH, APP_PATH, CONTENT_PATH) if not path.is_file()]
        assert_true(not missing, f"Required source files missing: {missing}")

    checks.extend(
        [
            ("Only exact language marker set is present", check_exact_language_marker_set),
            ("Mobile menu test marker exists once", check_menu_marker),
            ("Navigation targets all required section IDs", check_navigation_targets),
            ("All three locale objects exist", check_locale_objects),
            ("Locale content keys match", check_matching_locale_keys),
            ("Essential locale content is nonempty", check_nonempty_locale_content),
            ("HTML translation keys resolve in every locale", check_html_locale_keys),
            ("JavaScript updates the document language", check_html_language),
            ("Language selection is validated", check_locale_validation),
            ("Storage access failures are caught", check_storage_failures_caught),
            ("DOM updates avoid unsafe HTML APIs", check_safe_dom_operations),
            ("Mobile navigation focuses the destination and Escape returns focus", check_mobile_destination_focus_source),
            ("Section-index text contrast has margin above 4.5:1", check_section_index_contrast),
            ("Activity ordinal contrast has margin above 4.5:1", check_activity_ordinal_contrast),
            ("Contact label contrast has margin above 4.5:1", check_contact_label_contrast),
            ("Approved professional email link exists", check_contact_email),
            ("Social and project links use HTTPS", check_https_profile_and_project_links),
            ("New-tab external links use safe rel values", check_external_links_safe),
            ("No contact form or authentication controls", check_no_forms_or_authentication),
            ("No analytics or tracking scripts", check_no_analytics_or_tracking_scripts),
            ("Skip link reaches main content", check_skip_link),
            ("Language controls expose selected state", check_language_pressed_state),
            ("Mobile menu exposes expanded state", check_menu_expanded_state),
            ("Keyboard focus is visibly styled", check_visible_focus),
            ("Responsive layout wraps safely at narrow widths", check_responsive_and_wrapping),
            ("Reduced motion is respected", check_reduced_motion),
            ("Referenced local CSS and JavaScript files exist", check_local_assets_exist),
            ("No insecure HTTP URLs are present", check_no_http_assets),
            ("Tracked repository text secret-pattern scan is clean", check_basic_secret_patterns),
            ("No prohibited private input fields are present", check_no_private_input_fields),
            ("No placeholder copy is present", check_no_placeholder_copy),
            ("Page heading hierarchy is valid", check_document_outline),
            ("All required local source files exist", check_source_files_present),
        ]
    )
    return checks


def main() -> int:
    paths = (HTML_PATH, CSS_PATH, APP_PATH, CONTENT_PATH)
    missing = [path for path in paths if not path.is_file()]
    if missing:
        for path in missing:
            print(f"FAIL  Required source file exists: {path.relative_to(ROOT)}")
        return 1

    try:
        html, css, app, content_source = [path.read_text(encoding="utf-8") for path in paths]
    except (OSError, UnicodeError) as error:
        print(f"FAIL  Source files can be read as UTF-8: {error}")
        return 1

    try:
        checks = build_checks(html, css, app, content_source)
    except Exception as error:
        print(f"FAIL  Static test setup or source parsing: {type(error).__name__}: {error}")
        return 1
    failures = 0
    for number, (description, check) in enumerate(checks, start=1):
        try:
            check()
        except Exception as error:  # Print every failure, then return a failing status.
            failures += 1
            print(f"FAIL  {number:02d}. {description} - {error}")
        else:
            print(f"PASS  {number:02d}. {description}")

    passed = len(checks) - failures
    print(f"RESULT  {passed}/{len(checks)} checks passed; {failures} failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
