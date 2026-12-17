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


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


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
        # Keep the inventory shape for readers of the former installation export.
        plugins.append(
            {
                "name": name,
                "version": manifest["version"],
                "author": manifest["author"]["name"],
                "description": manifest["description"],
                "repository": manifest["repository"],
                "homepage": manifest["homepage"],
                "license": manifest["license"],
                "installed_from": "",
                "skills": skills,
                "agents": [],
                "commands": [],
                "mcp_servers": [],
                "hook_events": [],
            }
        )
    return plugins


def write_page(slug, lines):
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
        "See [overlap decisions](overlaps.md) for the earlier selection process.",
    ]
    write_page("", index)
    history = "https://github.com/frzxw/supercharger/blob/04dab60c214fdb90ce2b67eb9733a61328dede21/catalog/overlaps.md"
    decisions = [
        "# Overlap decisions",
        "",
        "The [catalog](README.md) lists every skill shipped by Supercharger once under its plugin.",
        "The [original comparison][history] explains which alternatives were considered and why.",
        "It includes external plugins and built-in skills that Supercharger does not ship.",
        "",
        f"[history]: {history}",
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
    export = commands.add_parser("export")
    export.add_argument("plugins_dir", type=Path, nargs="?", default=PLUGINS)
    args = parser.parse_args()
    if args.command == "export" and args.plugins_dir.resolve() != PLUGINS:
        parser.error("Only this repository's plugins/ directory can populate the catalog")
    plugins = inventory()
    (CATALOG / "inventory.json").write_text(
        json.dumps(plugins, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    if args.command == "build":
        build(plugins)


if __name__ == "__main__":
    main()
