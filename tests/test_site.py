import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.landmarks = set()
        self.title_seen = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in {"header", "nav", "main", "footer"}:
            self.landmarks.add(tag)

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_seen = True


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.parser = PageParser()
        self.parser.feed(self.html)

    def test_homepage_has_mobile_metadata_and_accessible_landmarks(self):
        self.assertIn('name="viewport"', self.html)
        self.assertIn('name="description"', self.html)
        self.assertTrue({"header", "nav", "main", "footer"}.issubset(self.parser.landmarks))
        self.assertIn("Skip to content", self.html)
        self.assertIn('id="main"', self.parser.ids)

    def test_homepage_links_resolve_inside_repository(self):
        for href in self.parser.links:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or href.startswith("#"):
                continue
            target = (ROOT / parsed.path).resolve()
            self.assertTrue(target.is_relative_to(ROOT), href)
            self.assertTrue(target.is_file(), f"Broken local link: {href}")

    def test_primary_setup_routes_exist(self):
        self.assertTrue((ROOT / "wizard/index.html").is_file())
        self.assertTrue((ROOT / "wizard/wizard.js").is_file())
        self.assertTrue((ROOT / "wizard/styles.css").is_file())
        self.assertIn('href="wizard/index.html"', self.html)

    def test_release_boundaries_are_disclosed(self):
        for statement in (
            "Automatic device configuration",
            "Automatic macro installation",
            "official export-schema validation",
            "corrected Security Monitor device test",
            "Do not treat the manifest as a verified downloadable package",
        ):
            self.assertIn(statement, self.html)

    def test_no_pro_or_patch_version_gate(self):
        self.assertIn("MacroDroid version 6 and newer", self.html)
        self.assertIn("Free or Pro", self.html)
        self.assertNotIn("6.4.3", self.html)

    def test_site_stylesheet_is_present_and_responsive(self):
        css = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn("@media(max-width:580px)", css)
        self.assertIn("prefers-reduced-motion", css)
        self.assertIn(":focus", css)


if __name__ == "__main__":
    unittest.main()
