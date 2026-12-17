#!/usr/bin/env python3
"""Build the Supercharger catalog from the repository with npm run generate."""

import argparse
import json
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent
ROOT = CATALOG.parent
# npm runs both generators with Python's isolated mode (-I).
sys.path.insert(0, str(ROOT / "tools"))
from plugins import GROUP_TITLES, PLUGINS, frontmatter, short, skills_of, wrap  # noqa: E402

# Preserve old field URLs without publishing duplicate skills.
LEGACY_FIELDS = {
    "claude-tooling": ("Claude tooling", "skill-authoring"),
    "data-analytics": ("Data and analytics", "data-analysis"),
    "documents-office": ("Documents and office files", None),
    "video-tooling": ("Video tooling", None),
}


# Bookmarks from the installation-based catalog point to these retired sections.
LEGACY_ANCHORS = {
    "animation": ["anidoodle", "claude-animation-skills", "gsap-skills", "svg-animation"],
    "claude-tooling": ["claude-code-setup", "plugin-dev"],
    "skill-authoring": ["claude-code-setup", "plugin-dev"],
    "data-analytics": ["data"],
    "engineering-workflow": ["engineering", "feature-dev", "mattpocock-skills", "pr-review-toolkit"],
    "ui-design": [
        "design",
        "design-engineering",
        "impeccable",
        "ui-ux-pro-max",
        "ux-system-principles",
        "web-design-guidelines",
    ],
    "video-tooling": ["hyperframes", "remotion", "remotion-agent-skills"],
}
ARCHIVE = "https://github.com/frzxw/supercharger/blob/04dab60c214fdb90ce2b67eb9733a61328dede21/catalog"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def plugin_entry(manifest, skills):
    author = manifest.get("author", "")
    return {
        "name": manifest["name"],
        "version": manifest.get("version", ""),
        "author": author.get("name", "") if isinstance(author, dict) else author,
        "description": manifest.get("description", ""),
        "repository": manifest.get("repository", ""),
        "homepage": manifest.get("homepage", ""),
        "license": manifest.get("license", ""),
        "installed_from": "",
        "skills": skills,
        "agents": [],
        "commands": [],
        "mcp_servers": [],
        "hook_events": [],
    }


def installed_plugins(root):
    """Merge copies by manifest name without consulting the repository inventory."""
    plugins = {}
    for path in sorted(root.glob("*/.claude-plugin/plugin.json")):
        manifest = read_json(path)
        name = manifest["name"]
        if name not in plugins:
            plugins[name] = plugin_entry(manifest, [])
        skills = plugins[name]["skills"]
        known = {s["name"] for s in skills}
        for directory in skills_of(path.parents[1]):
            fm, _ = frontmatter(directory / "SKILL.md")
            key = (fm or {}).get("name") or directory.name
            if key not in known:
                skills.append({"name": key, "description": (fm or {}).get("description", "").strip()})
                known.add(key)
    return [plugins[name] for name in sorted(plugins)]


def inventory():
    entries = read_json(ROOT / ".claude-plugin/marketplace.json")["plugins"]
    names = [p["name"] for p in entries]
    if sorted(names) != sorted(p.name for p in PLUGINS.iterdir() if p.is_dir()):
        sys.exit("Marketplace names must match plugin folders exactly once")
    agents = read_json(ROOT / ".agents/plugins/marketplace.json")["plugins"]
    if sorted(names) != sorted(p["name"] for p in agents):
        sys.exit("Marketplace plugin lists disagree")
    plugins = []
    for name in sorted(names):
        folder = PLUGINS / name
        manifest = read_json(folder / ".claude-plugin/plugin.json")
        agent = read_json(folder / "plugin.json")
        agent.pop("$schema", None)
        if manifest != agent or manifest["name"] != name:
            sys.exit(f"Inconsistent manifests for {name}")
        skills = []
        for directory in skills_of(folder):
            fm, _ = frontmatter(directory / "SKILL.md")
            if not fm or fm.get("name") != directory.name or not fm.get("description"):
                sys.exit(f"Invalid skill frontmatter in {directory}")
            skills.append({"name": directory.name, "description": fm["description"].strip()})
        plugins.append(plugin_entry(manifest, skills))
    return plugins


def write_page(slug, lines):
    if slug in LEGACY_ANCHORS:
        lines.append("")
        lines.extend(f'<a name="{anchor}"></a>' for anchor in LEGACY_ANCHORS[slug])
        lines += [
            "",
            "## Earlier listings",
            "",
            "The previous catalog included plugins from local installations. The current catalog lists only",
            "skills shipped by Supercharger. See the [archived field page][archive] for the original entries.",
            "",
            f"[archive]: {ARCHIVE}/{slug}/README.md",
        ]
    folder = CATALOG / slug
    folder.mkdir(exist_ok=True)
    (folder / "README.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build(plugins):
    total = sum(len(p["skills"]) for p in plugins)
    names = {p["name"] for p in plugins}
    stale = {p.parent.name for p in CATALOG.glob("*/README.md")} - names - LEGACY_FIELDS.keys()
    if stale:
        sys.exit(f"Unmapped catalog pages: {sorted(stale)}")
    index = [
        "# Catalog",
        "",
        f"Supercharger ships {total} skills in {len(plugins)} plugins. Each field lists skills by `plugin:skill`.",
        "Follow a skill name to read its instructions. See [installation](../README.md#install) to get started.",
        "",
        '<a id="fields"></a>',
        "",
        "## Plugin index",
        "",
        "| Field | Plugin | Version | Skills | Scope |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for plugin in plugins:
        name = plugin["name"]
        title = GROUP_TITLES[name]
        count = len(plugin["skills"])
        base = f"../../plugins/{name}"
        index.append(
            f"| [{title}]({name}/README.md) | `{name}` | {plugin['version']} | {count} | {plugin['description']} |"
        )
        page = [
            f"# {title}",
            "",
            wrap(plugin["description"]),
            "",
            f"[Catalog](../README.md) · [Plugin]({base}/README.md) · [Sources and licenses]({base}/THIRD_PARTY.md)",
            "",
            f"## Skills ({count})",
            "",
        ]
        for skill in plugin["skills"]:
            key = skill["name"]
            page.append(f"- [`{name}:{key}`]({base}/skills/{key}/SKILL.md)")
            page.append(wrap(short(skill["description"]), "  ", "  "))
        write_page(name, page)

    index += [
        "",
        "## Refreshing",
        "",
        "Run `npm run generate` from the repository root, then `npm run check`.",
        "The [generator](tools/catalog.py) reads the marketplace, both manifests for each plugin and the",
        "frontmatter in `plugins/<plugin>/skills/<skill>/SKILL.md`. It rebuilds [inventory.json](inventory.json)",
        "and the field pages. Local installations and built-in skills do not affect the catalog.",
        "",
        "The old [builtin.json][builtins] listed skills bundled with Claude. The old [curation.json][rules]",
        "filtered a local installation. Both files are archived. Use `inventory.json` for shipped skills and",
        "see [overlap decisions](overlaps.md) for the selection history.",
        "",
        f"[builtins]: {ARCHIVE}/builtin.json",
        f"[rules]: {ARCHIVE}/curation.json",
        "",
        "## Inspect a local installation",
        "",
        "Pass the directory containing the plugin folders. Each folder needs a Claude manifest at",
        "`.claude-plugin/plugin.json` and skills under `skills/<skill>/SKILL.md`.",
        "",
        "```bash",
        "python3 catalog/tools/catalog.py export /path/to/plugins",
        "```",
        "",
        "Replace `/path/to/plugins` with your directory. The command prints a JSON list to stdout and leaves",
        "the catalog unchanged. It lists skills on disk. Your current session may enable only some of them.",
        "If you save the output, keep it outside the repository.",
    ]
    write_page("", index)
    decisions = [
        "# Overlap decisions",
        "",
        "The [catalog](README.md) lists every skill shipped by Supercharger once under its plugin.",
        "The [original comparison][history] explains which alternatives were considered and why.",
        "It includes external plugins and built-in skills that Supercharger does not ship.",
        "",
        f"[history]: {ARCHIVE}/overlaps.md",
        "",
    ]
    (CATALOG / "overlaps.md").write_text("\n".join(decisions), encoding="utf-8")
    for slug, (title, target) in LEGACY_FIELDS.items():
        if slug in names:
            continue
        message = (
            f"See [{GROUP_TITLES[target]}](../{target}/README.md)."
            if target
            else "Supercharger ships no plugin for this field."
        )
        write_page(slug, [f"# {title}", "", message, "", "Back to the [catalog](../README.md)."])
    print(f"Built {len(plugins)} plugins, {total} skills")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    export = commands.add_parser("export", help="Print installed plugins and skills as JSON to stdout")
    export.add_argument("plugins_dir", type=Path, nargs="?", default=PLUGINS)
    args = parser.parse_args()
    if args.command == "export":
        root = args.plugins_dir.expanduser()
        if not root.is_dir():
            parser.error("Expected a plugin directory")
        print(json.dumps(installed_plugins(root), indent=2, ensure_ascii=False))
        return
    plugins = inventory()
    (CATALOG / "inventory.json").write_text(
        json.dumps(plugins, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    build(plugins)


if __name__ == "__main__":
    main()
