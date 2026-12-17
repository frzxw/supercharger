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
sys.path.insert(0, str(ROOT / "tools"))
from plugins import skill_description  # noqa: E402

SKILL_LINK = re.compile(
    r"^- \[`([\w-]+):([\w-]+)`\]\(\.\./\.\./plugins/\1/skills/\2/SKILL\.md\)$", re.MULTILINE
)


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
            for plugin, skill in SKILL_LINK.findall(text):
                self.assertEqual(path.parent.name, plugin)
                pages.append((plugin, skill))
        self.assertCountEqual(pages, source)

    def test_skill_links_ignore_description_code(self):
        text = "- [`demo:sample`](../../plugins/demo/skills/sample/SKILL.md)\n  Use `git:status`."
        self.assertEqual(SKILL_LINK.findall(text), [("demo", "sample")])
        self.assertFalse(SKILL_LINK.findall(text.replace("/sample/", "/other/")))

    def test_description_requires_nonblank_text(self):
        for value in (None, 5, "  ", [], True):
            self.assertEqual(skill_description({"description": value}), "")
        self.assertEqual(skill_description({"description": " First\nsecond "}), "First\nsecond")

    def test_section_bookmarks(self):
        sections = {
            "3d-scenes": "plugins 3d-scenes-1",
            "animation": "plugins animation-1",
            "cinematography": "plugins cinematography-1",
            "claude-tooling": "plugins",
            "data-analytics": "plugins",
            "documents-office": "built-in-skills",
            "editorial": "plugins editorial-1",
            "engineering-workflow": "plugins",
            "infographics": "plugins infographics-and-data-viz built-in-skills",
            "research-and-writing": "built-in-skills",
            "scriptwriting": "plugins scriptwriting-1",
            "skill-authoring": "plugins skill-and-plugin-authoring",
            "sound-design": "plugins sound-design-1",
            "ui-design": "plugins ui-and-ux-design",
            "video-tooling": "plugins built-in-skills",
            "visual-effects": "plugins visual-effects-1",
        }
        for field, anchors in sections.items():
            page = (CATALOG / field / "README.md").read_text(encoding="utf-8")
            for anchor in anchors.split():
                self.assertEqual(page.count(f'<a name="{anchor}"></a>'), 1, (field, anchor))
        self.assertIn('name="left-out-by-rule"', (CATALOG / "overlaps.md").read_text(encoding="utf-8"))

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
            for label, content in [("broken", "{"), ("missing-name", "{}"), ("blank", '{"name":" "}')]:
                manifest = Path(tmp) / label / ".claude-plugin/plugin.json"
                manifest.parent.mkdir(parents=True)
                manifest.write_text(content, encoding="utf-8")
            (skill / "SKILL.md").write_text("---\nname: sample\ndescription: null\n---\n", encoding="utf-8")
            result = subprocess.run([*cmd, tmp], cwd=tmp, capture_output=True, text=True, check=True)
            exported = json.loads(result.stdout)
            self.assertEqual(pairs(exported), [("demo", "sample")])
            self.assertEqual(exported[0]["skills"][0]["description"], "")
            for label in ("broken", "missing-name", "blank"):
                self.assertIn(label, result.stderr)
            bad = subprocess.run([*cmd, str(folder / "missing")], cwd=tmp, capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertFalse(bad.stdout)
        self.assertEqual(snapshot(), before)


if __name__ == "__main__":
    unittest.main()
