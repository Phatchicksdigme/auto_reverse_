#!/usr/bin/env python3
"""Unit tests for tools/sync_plugin_skills.py (stdlib unittest)."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sync_plugin_skills as sps  # noqa: E402


class BundledSkillsTests(unittest.TestCase):
    def test_bundled_skills_match_skill_md_files(self):
        bundled = sps.load_bundled_skills()
        self.assertGreaterEqual(len(bundled), 1)
        ids = [e["id"] for e in bundled]
        self.assertEqual(ids, sorted(ids, key=lambda i: (
            next(e["domain"] for e in bundled if e["id"] == i), i
        )))
        for entry in bundled:
            self.assertTrue(
                os.path.isfile(entry["skill_md"]),
                msg=f"missing {entry['rel']}/SKILL.md",
            )
            self.assertEqual(entry["rel"], f"skills/{entry['domain']}/{entry['id']}")

    def test_plugin_paths_start_with_brain_then_bundled(self):
        bundled = sps.load_bundled_skills()
        paths = sps.plugin_skill_paths(bundled)
        self.assertEqual(paths[0], "brain")
        self.assertEqual(paths[1:], [e["rel"] for e in bundled])
        self.assertEqual(len(paths), 1 + len(bundled))
        self.assertEqual(len(set(paths)), len(paths))

    def test_cursor_pointer_uses_canonical_path_and_safe_yaml(self):
        entry = {
            "id": "apk-acquire",
            "domain": "android",
            "rel": "skills/android/apk-acquire",
            "capability": "Phase 0",
        }
        body = sps.cursor_pointer_body(
            entry,
            "apk-acquire",
            'Get the APK: pull, local, or download — "no confirm"',
        )
        self.assertTrue(body.startswith("---\n"))
        self.assertIn("`skills/android/apk-acquire/SKILL.md`", body)
        self.assertIn("not from `.cursor/skills/`", body)
        meta_end = body.find("\n---", 3)
        meta = __import__("yaml").safe_load(body[3:meta_end])
        self.assertEqual(meta["name"], "apk-acquire")
        self.assertIn("Get the APK", meta["description"])

    def test_parse_frontmatter_allows_unquoted_colons(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = os.path.join(tmp, "sample-skill")
            os.makedirs(skill_dir)
            path = os.path.join(skill_dir, "SKILL.md")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(
                    "---\n"
                    "name: sample-skill\n"
                    'description: Trigger scenarios: "reverse this app."\n'
                    "---\n\n# Sample\n"
                )
            name, description = sps.parse_frontmatter(path)
        self.assertEqual(name, "sample-skill")
        self.assertIn("Trigger scenarios", description)

    def test_check_detects_missing_marketplace(self):
        bundled = sps.load_bundled_skills()[:1]
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(sps, "MARKETPLACE", os.path.join(tmp, "m.json")), \
                 mock.patch.object(sps, "PLUGIN", os.path.join(tmp, "p.json")), \
                 mock.patch.object(sps, "CURSOR_SKILLS", os.path.join(tmp, "skills")):
                errors = sps.check_all(bundled)
        self.assertTrue(any("marketplace.json" in e for e in errors))
        self.assertTrue(any("plugin.json" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
