from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import unittest
from copy import deepcopy
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_validator():
    path = ROOT / "scripts" / "validate_catalog.py"
    spec = importlib.util.spec_from_file_location("catalog_validator", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data" / "catalog.json").read_text(encoding="utf-8")
        )

    def test_catalog_contract(self):
        self.assertEqual(load_validator().validate(self.data), [])

    def test_catalog_date_allows_the_global_timezone_boundary(self):
        validator = load_validator()
        tomorrow_utc = datetime.now(UTC).date() + timedelta(days=1)
        boundary_data = deepcopy(self.data)
        boundary_data["project"]["updated"] = tomorrow_utc.isoformat()
        self.assertNotIn(
            "project.updated cannot be in the future",
            validator.validate(boundary_data),
        )
        boundary_data["project"]["updated"] = (
            tomorrow_utc + timedelta(days=1)
        ).isoformat()
        self.assertIn(
            "project.updated cannot be in the future",
            validator.validate(boundary_data),
        )

    def test_published_schema_matches_catalog_version(self):
        schema = json.loads(
            (ROOT / "data" / "catalog.schema.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            schema["properties"]["schema_version"]["const"], self.data["schema_version"]
        )
        self.assertEqual(
            schema["$defs"]["project"]["properties"]["slug"]["const"],
            self.data["project"]["slug"],
        )

    def test_catalog_has_distinct_world_model_routes(self):
        levels = {item["level"] for item in self.data["items"]}
        tracks = {item["track"] for item in self.data["items"]}
        self.assertEqual(levels, {"start", "deepen", "build"})
        self.assertTrue(
            {
                "control",
                "representations",
                "interactive-video",
                "robotics",
                "driving",
                "evaluation",
            }.issubset(tracks)
        )

    def test_generated_files_are_current(self):
        result = subprocess.run(
            [sys.executable, "scripts/render_catalog.py", "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_public_interfaces_are_bilingual(self):
        english = (ROOT / "README.md").read_text(encoding="utf-8")
        chinese = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        for snippet in (
            "10 minutes",
            "Learning paths",
            "Scope and labels",
            "Contributing",
        ):
            self.assertIn(snippet, english)
        for snippet in ("10 分钟", "学习路径", "范围与标签", "参与贡献"):
            self.assertIn(snippet, chinese)
        self.assertEqual(english.count("\n## "), chinese.count("\n## "))

    def test_site_is_dependency_free_and_accessible(self):
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        app = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
        self.assertIn('id="search"', html)
        self.assertIn('aria-live="polite"', html)
        self.assertIn("application/ld+json", html)
        self.assertNotIn("https://cdn", html)
        self.assertNotIn("analytics", html.lower())
        self.assertIn("applyLanguage(false); restoreFilters(); render();", app)


if __name__ == "__main__":
    unittest.main()
