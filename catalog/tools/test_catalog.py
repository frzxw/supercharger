"""Check the generated catalog and the read-only installation export."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

CATALOG = Path(__file__).resolve().parents[1]
ROOT = CATALOG.parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def pairs(plugins):
    return [(p["name"], s["name"]) for p in plugins for s in p["skills"]]


class CatalogTests(unittest.TestCase):
    def test_published_pairs(self):
        source = []
        folders = sorted((ROOT / "plugins").glob("*/"))
        for folder in folders:
            for manifest in ("plugin.json", ".claude-plugin/plugin.json"):
                self.assertEqual(read(folder / manifest)["name"], folder.name)
            for path in folder.glob("skills/*/SKILL.md"):
                fm = yaml.safe_load(path.read_text(encoding="utf-8").split("---\n", 2)[1])
                self.assertEqual(path.parent.name, fm["name"])
                source.append((folder.name, fm["name"]))
        self.assertTrue(source)
        self.assertEqual(len(source), len(set(source)))
        for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            entries = read(ROOT / market)["plugins"]
            self.assertCountEqual([p["name"] for p in entries], [p.name for p in folders])
            published = []
            for entry in entries:
                location = entry["source"]
                folder = ROOT / (location if isinstance(location, str) else location["path"])
                self.assertEqual(folder, ROOT / "plugins" / entry["name"])
                published.extend((entry["name"], f.parent.name) for f in folder.glob("skills/*/SKILL.md"))
            self.assertCountEqual(published, source)
        self.assertCountEqual(pairs(read(CATALOG / "inventory.json")), source)
        pages = []
        for path in CATALOG.glob("*/README.md"):
            text = path.read_text(encoding="utf-8")
            for plugin, skill in re.findall(r"`([\w-]+):([\w-]+)`", text):
                self.assertEqual(path.parent.name, plugin)
                self.assertIn(f"[`{plugin}:{skill}`](../../plugins/{plugin}/skills/{skill}/SKILL.md)", text)
                pages.append((plugin, skill))
        self.assertCountEqual(pages, source)

    def test_retired_bookmarks(self):
        # The old index and field tables linked to these sections at 04dab60.
        bookmarks = {
            "animation": "anidoodle claude-animation-skills gsap-skills svg-animation",
            "claude-tooling": "claude-code-setup plugin-dev",
            "skill-authoring": "claude-code-setup plugin-dev",
            "data-analytics": "data",
            "engineering-workflow": "engineering feature-dev mattpocock-skills pr-review-toolkit",
            "ui-design": "design design-engineering impeccable ui-ux-pro-max ux-system-principles web-design-guidelines",
            "video-tooling": "hyperframes remotion remotion-agent-skills",
        }
        for field, anchors in bookmarks.items():
            page = (CATALOG / field / "README.md").read_text(encoding="utf-8")
            for anchor in anchors.split():
                self.assertEqual(page.count(f'<a name="{anchor}"></a>'), 1, (field, anchor))

    def test_export_is_read_only(self):
        def snapshot():
            return {p: p.read_bytes() for p in CATALOG.rglob("*") if p.suffix in {".md", ".json"}}

        before = snapshot()
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "installed-copy"
            (folder / ".claude-plugin").mkdir(parents=True)
            (folder / ".claude-plugin/plugin.json").write_text('{"name":"demo"}', encoding="utf-8")
            skill = folder / "skills" / "sample"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: sample\ndescription: Example\n---\n", encoding="utf-8"
            )
            cmd = [sys.executable, "-I", str(CATALOG / "tools/catalog.py"), "export"]
            result = subprocess.run([*cmd, tmp], cwd=tmp, capture_output=True, text=True, check=True)
            self.assertEqual(pairs(json.loads(result.stdout)), [("demo", "sample")])
            self.assertNotIn(tmp, result.stdout)
            bad = subprocess.run([*cmd, str(folder / "missing")], cwd=tmp, capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertFalse(bad.stdout)
        self.assertEqual(snapshot(), before)


if __name__ == "__main__":
    unittest.main()
