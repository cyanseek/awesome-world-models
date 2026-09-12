from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from copy import deepcopy
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "discovery", ROOT / "scripts/render_discovery.py"
)
discovery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(discovery)


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "a" and "href" in attributes:
            self.links.append(attributes["href"])


class DiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
        cls.updates = json.loads(
            (ROOT / "data/updates.json").read_text(encoding="utf-8")
        )

    def test_published_pages_feed_and_sitemap_resolve_to_the_same_resources(self):
        artifacts = discovery.build_artifacts(self.data, self.updates)
        base = discovery.base_url(self.data)
        sitemap = ET.fromstring(artifacts["sitemap.xml"])
        locations = {node.text for node in sitemap.findall("{*}url/{*}loc")}
        index = PageLinks()
        index.feed(artifacts["resources/index.html"])
        for item in self.data["items"]:
            path = f"resources/{item['id']}.html"
            self.assertIn(base + path, locations)
            self.assertIn(f"{item['id']}.html", index.links)
            self.assertIn(discovery.escape(item["summary_en"]), artifacts[path])
            self.assertIn(discovery.escape(item["summary_zh"]), artifacts[path])
            page = PageLinks()
            page.feed(artifacts[path])
            self.assertTrue(
                {link["url"] for link in item["links"]}.issubset(page.links)
            )
        feed = ET.fromstring(artifacts["updates.xml"])
        self.assertEqual(feed.tag, "{http://www.w3.org/2005/Atom}feed")
        self.assertEqual(len(feed.findall("{*}entry")), len(self.updates["entries"]))
        for entry in feed.findall("{*}entry"):
            self.assertIn(
                entry.find("{*}id").text.split("#")[-1], artifacts["updates.html"]
            )
            self.assertEqual(entry.find("{*}content").get("type"), "html")

    def test_source_text_is_escaped_in_html_and_structured_metadata(self):
        item = deepcopy(self.data["items"][0])
        item["title"] = '</script><script>alert("title")</script>'
        item["summary_en"] = '<img src=x onerror="alert(1)"> & notes'
        page = discovery.resource_page(self.data, item)
        self.assertNotIn('<script>alert("title")', page)
        self.assertNotIn("<img src=x", page)
        self.assertIn("&lt;img", page)
        self.assertIn("\\u003c/script>", page)

    def test_update_history_rejects_unknown_resources_and_invalid_dates(self):
        updates = deepcopy(self.updates)
        updates["entries"][0]["added"].append("unknown-resource")
        with self.assertRaisesRegex(ValueError, "unknown catalog item"):
            discovery.validate_updates(self.data, updates)
        updates = deepcopy(self.updates)
        updates["entries"][0]["date"] = "2099-01-01"
        with self.assertRaisesRegex(ValueError, "review date"):
            discovery.validate_updates(self.data, updates)

    def test_pruning_only_removes_generated_resource_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            (root / "data/updates.json").write_text(
                json.dumps(self.updates), encoding="utf-8"
            )
            discovery.sync_discovery(root, self.data, False)
            stale = root / "site/resources/removed.html"
            stale.write_text(discovery.SIGNATURE, encoding="utf-8")
            self.assertIn(stale, discovery.sync_discovery(root, self.data, True))
            discovery.sync_discovery(root, self.data, False)
            self.assertFalse(stale.exists())
            stale.write_text("A manually authored page", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "non-generated"):
                discovery.sync_discovery(root, self.data, False)
            self.assertTrue(stale.exists())

    def test_homepage_asset_versions_track_content_across_line_endings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            (root / "data/updates.json").write_text(
                json.dumps(self.updates), encoding="utf-8"
            )
            (root / "site").mkdir()
            index = root / "site/index.html"
            index.write_text(
                '<link href="styles.css"><script src="app.js"></script>',
                encoding="utf-8",
            )
            app = root / "site/app.js"
            app.write_bytes(b"const version = 1;\r\n")
            (root / "site/styles.css").write_text("body {}\n", encoding="utf-8")
            discovery.sync_discovery(root, self.data, False)
            self.assertIn("app.js?v=", index.read_text(encoding="utf-8"))
            app.write_bytes(b"const version = 1;\n")
            self.assertEqual(discovery.sync_discovery(root, self.data, True), [])
            app.write_bytes(b"const version = 2;\n")
            self.assertIn(index, discovery.sync_discovery(root, self.data, True))


if __name__ == "__main__":
    unittest.main()
