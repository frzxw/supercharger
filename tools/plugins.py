#!/usr/bin/env python3
"""Maintain the plugins in plugins/ and the marketplace that lists them.

  python3 tools/plugins.py build      rewrite plugin.json, README.md, THIRD_PARTY.md, marketplace.json and skills.sh.json
  python3 tools/plugins.py validate   check structure, skill frontmatter and provenance; exit 1 on errors

The rules come from the Claude Code and Agent Plugins formats (components at the plugin root,
kebab-case names, semver) and skill-creator (name and description frontmatter, a
description that says when to use the skill, a lean SKILL.md, no stray docs inside a skill folder).
Run `npm run generate` instead of `build` alone: it also formats the output.
"""

import json
import re
import sys
import textwrap
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
OWNER = {"name": "frzxw", "url": "https://github.com/frzxw"}
REPO = "https://github.com/frzxw/supercharger"
MARKETPLACE = "supercharger"
OPENAI_MARKETPLACE = Path(".agents/plugins/marketplace.json")
AGENT_PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
LICENSE_FIELD = "SEE LICENSE IN THIRD_PARTY.md"

# name: (version, category, description, keywords)
META = {
    "scriptwriting": (
        "1.0.0",
        "video",
        "Scripting for short video: research, ideas, hooks, story structure, storyboards and previs.",
        ["script", "storyboard", "hook", "video"],
    ),
    "editorial": (
        "1.0.0",
        "video",
        "Editing craft: continuity, cuts, pacing, beat sync, transitions, B-roll and shot recipes.",
        ["editing", "cuts", "pacing", "video"],
    ),
    "cinematography": (
        "1.0.0",
        "video",
        "Camera and light: movement, shot size, angle, lenses, composition, lighting, lookdev and exposure.",
        ["camera", "lighting", "blender", "threejs"],
    ),
    "sound-design": (
        "1.0.0",
        "video",
        "Sound for video: cue maps, SFX, music, mix, loudness and licensing.",
        ["sound", "sfx", "mix", "audio"],
    ),
    "visual-effects": (
        "1.0.0",
        "video",
        "Visual effects: fire, smoke, particles, shaders, bloom, physics and simulation.",
        ["vfx", "shaders", "particles", "threejs"],
    ),
    "3d-scenes": (
        "1.0.0",
        "video",
        "3D scene work in Blender and Three.js: blockout, set dressing, environments, cities, vegetation, creatures and sky.",
        ["blender", "threejs", "3d", "environment"],
    ),
    "animation": (
        "1.0.0",
        "video",
        "Animation craft: principles, timing, easing, characters, kinetic text, titles and procedural motion.",
        ["animation", "easing", "motion"],
    ),
    "infographics": (
        "1.0.0",
        "data",
        "Data graphics: charts, infographics, maps and data motion with honest scales.",
        ["charts", "infographics", "dataviz"],
    ),
    "engineering-workflow": (
        "0.1.0",
        "development",
        "Engineering process skills: TDD, debugging, planning and review, git conventions, browser and web-app testing, OWASP security review, API and OpenAPI design, CI/CD and deploy checklists, docs and ADRs, MCP server building.",
        ["tdd", "debugging", "git", "testing", "security", "api-design", "ci-cd", "mcp"],
    ),
    "ui-design": (
        "0.2.0",
        "design",
        "UI design and interface motion: visual direction, design systems, accessibility, animation, layout, "
        "typography, colour, UI review and web artifacts.",
        ["frontend", "design-system", "animation", "accessibility"],
    ),
    "data-analysis": (
        "0.1.0",
        "data",
        "Data work: SQL across dialects, data validation before sharing, and Postgres performance and schema practice.",
        ["sql", "postgres", "data-quality", "analytics"],
    ),
    "skill-authoring": (
        "0.1.0",
        "development",
        "Skills for building skills: create, improve and evaluate Claude skills.",
        ["skills", "evals", "authoring"],
    ),
    "research-and-writing": (
        "0.1.0",
        "productivity",
        "Prose skills: remove AI-writing patterns and answer tersely.",
        ["writing", "humanizer", "style"],
    ),
}

# Provenance for plugins assembled from vendored skills. The eight personal plugins ship their own table.
# skill: (repo, source path, taken, license, license file relative to the skill folder or "-")
SUPERPOWERS = [
    "brainstorming",
    "diagnosing-superpowers",
    "dispatching-parallel-agents",
    "executing-plans",
    "finishing-a-development-branch",
    "receiving-code-review",
    "requesting-code-review",
    "subagent-driven-development",
    "systematic-debugging",
    "test-driven-development",
    "using-git-worktrees",
    "using-superpowers",
    "verification-before-completion",
    "writing-plans",
]
# Upstream commit each vendored copy matches: the newest commit of the source folder whose content equals
# the copy. Fused or merged skills list one commit per source, in the order of the repo column.
COMMITS = {
    "brainstorming": "22f0b46",
    "executing-plans": "22f0b46",
    "subagent-driven-development": "22f0b46",
    "systematic-debugging": "22f0b46",
    "diagnosing-superpowers": "b739a8a",
    "dispatching-parallel-agents": "6dbbbda",
    "finishing-a-development-branch": "b36e082",
    "receiving-code-review": "3fb7597",
    "requesting-code-review": "bb92a77",
    "test-driven-development": "5bf4e78",
    "using-git-worktrees": "bc86802",
    "using-superpowers": "5bf4e78",
    "verification-before-completion": "3be5aad",
    "writing-plans": "8ca22db",
    "ponytail": "df9e899",
    "find-docs": "32dccfd",
    "system-design": "4fa3cb9",
    "design-system": "2d6f7e2",
    "frontend-design": "41bbe19",
    "web-artifacts-builder": "b9e19e6",
    "skill-creator": "b9e19e6",
    "caveman": "2178ed6",
    "humanizer": "unknown; 000650b",
    "playwright": "0b75b58; a33d9e0; a511969",
    "owasp-security": "e6ba0f4",
    "browser-testing-with-devtools": "821b836",
    "webapp-testing": "c82f95b",
    "documentation-and-adrs": "3ae8214",
    "sql-queries": "93a4bd1",
    "validate-data": "93a4bd1",
    "supabase-postgres-best-practices": "1207767",
    "ci-cd-and-automation": "a057815",
    "deploy-checklist": "93a4bd1",
    "api-and-interface-design": "63128d0",
    "writing-openapi-specs": "0a33bbf",
    "accessibility-engineering": "9133aae",
    "accessibility-review": "93a4bd1",
    "mcp-builder": "c82f95b",
}
SOURCES = {
    "engineering-workflow": {
        "engineering-workflow-guide": ("original", "-", "-", "original", "-"),
        **{s: ("obra/superpowers", f"skills/{s}", "2026-10-29", "MIT", "LICENSE") for s in SUPERPOWERS},
        "ponytail": ("DietrichGebert/ponytail", "skills/ponytail/SKILL.md", "2026-10-29", "MIT", "LICENSE"),
        "find-docs": ("upstash/context7", "skills/find-docs/SKILL.md", "2026-10-29", "MIT", "LICENSE"),
        "system-design": (
            "anthropics/knowledge-work-plugins",
            "engineering/skills/system-design/SKILL.md",
            "2026-10-29",
            "Apache-2.0",
            "LICENSE",
        ),
        "playwright": (
            "currents-dev/playwright-best-practices-skill; microsoft/playwright-cli; openai/skills",
            "fused from three upstream skills",
            "2026-10-29",
            "MIT; Apache-2.0",
            "licenses/",
        ),
        "git-conventions": ("original", "-", "-", "original", "licenses/ATTRIBUTION.md"),
        "owasp-security": (
            "agamm/claude-code-owasp",
            ".claude/skills/owasp-security",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "browser-testing-with-devtools": (
            "addyosmani/agent-skills",
            "skills/browser-testing-with-devtools",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "webapp-testing": (
            "anthropics/skills",
            "skills/webapp-testing",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE.txt",
        ),
        "documentation-and-adrs": (
            "addyosmani/agent-skills",
            "skills/documentation-and-adrs",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "ci-cd-and-automation": (
            "addyosmani/agent-skills",
            "skills/ci-cd-and-automation",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "deploy-checklist": (
            "anthropics/knowledge-work-plugins",
            "engineering/skills/deploy-checklist",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE",
        ),
        "api-and-interface-design": (
            "addyosmani/agent-skills",
            "skills/api-and-interface-design",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "writing-openapi-specs": (
            "speakeasy-api/skills",
            "skills/writing-openapi-specs",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE",
        ),
        "mcp-builder": ("anthropics/skills", "skills/mcp-builder", "2026-12-05", "Apache-2.0", "LICENSE.txt"),
    },
    "ui-design": {
        "ui-design-guide": ("original", "-", "-", "original", "-"),
        "accessibility-engineering": (
            "addyosmani/agent-skills",
            "skills/accessibility-engineering",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
        "accessibility-review": (
            "anthropics/knowledge-work-plugins",
            "design/skills/accessibility-review",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE",
        ),
        "frontend-design": (
            "anthropics/skills",
            "skills/frontend-design",
            "2026-10-30",
            "Apache-2.0",
            "LICENSE.txt",
        ),
        "web-artifacts-builder": (
            "anthropics/skills",
            "skills/web-artifacts-builder",
            "2026-10-29",
            "Apache-2.0",
            "LICENSE.txt",
        ),
        "design-system": (
            "anthropics/knowledge-work-plugins",
            "design/skills/design-system/SKILL.md",
            "2026-10-29",
            "Apache-2.0",
            "LICENSE",
        ),
    },
    "data-analysis": {
        "data-analysis-guide": ("original", "-", "-", "original", "-"),
        "sql-queries": (
            "anthropics/knowledge-work-plugins",
            "data/skills/sql-queries",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE",
        ),
        "validate-data": (
            "anthropics/knowledge-work-plugins",
            "data/skills/validate-data",
            "2026-12-05",
            "Apache-2.0",
            "LICENSE",
        ),
        "supabase-postgres-best-practices": (
            "supabase/agent-skills",
            "skills/supabase-postgres-best-practices",
            "2026-12-05",
            "MIT",
            "LICENSE",
        ),
    },
    "skill-authoring": {
        "skill-creator": (
            "anthropics/skills",
            "skills/skill-creator",
            "2026-10-29",
            "Apache-2.0",
            "LICENSE.txt",
        ),
    },
    "research-and-writing": {
        "research-and-writing-guide": ("original", "-", "-", "original", "-"),
        "humanizer": (
            "blader/humanizer; petergyang/no-ai-slop; original",
            "merged, with original patterns",
            "2026-10-30",
            "MIT",
            "licenses/",
        ),
        "caveman": (
            "JuliusBrussee/caveman",
            "skills/caveman/SKILL.md",
            "2026-10-29",
            "Apache-2.0",
            "LICENSE",
        ),
    },
}
# UI skill collections, vendored unedited. repo: {skill: upstream commit of its folder}
UI_COLLECTIONS = {
    "emilkowalski/skills": {
        "animate": "17a3441",
        "animate-expo": "17a3441",
        "animation-performance": "17a3441",
        "animation-vocabulary": "5feb474",
        "apple-design": "5feb474",
        "ask-emil": "fba220c",
        "ask-sonner": "5feb474",
        "break-ui": "17a3441",
        "choreograph": "5feb474",
        "emil-design-eng": "17a3441",
        "find-animation-opportunities": "17a3441",
        "fix-layout-shift": "17a3441",
        "gestures": "3fea8f7",
        "improve-animations": "17a3441",
        "learn-taste": "17a3441",
        "mobile-native": "17a3441",
        "pick-ui-library": "5eb02f7",
        "prototype": "5eb02f7",
        "remove-animations": "17a3441",
        "review-animations": "5eb02f7",
        "write-swift": "5feb474",
    },
    "ibelick/skills": {
        "baseline-ui": "1018bb9",
        "component-canvas": "1018bb9",
        "create-canvas": "1018bb9",
        "create-design-md": "1018bb9",
        "device-frames": "1018bb9",
        "extract-taste": "dfa72b2",
        "filming-software": "1018bb9",
        "fixing-accessibility": "1018bb9",
        "fixing-metadata": "1018bb9",
        "fixing-motion-performance": "1018bb9",
        "improve-ui": "1018bb9",
        "photographing-software": "1018bb9",
        "session-reels": "2a33968",
        "ui-skills-root": "1018bb9",
    },
    "jakubkrehel/make-interfaces-feel-better": {
        "make-interfaces-feel-better": "27355fc",
    },
    "jakubkrehel/skills": {
        "afk": "19ab1fa",
        "better-accessibility": "29944a2",
        "better-colors": "19ab1fa",
        "better-interface": "8d4b209",
        "better-layout": "ee62c73",
        "better-motion": "4e8a06c",
        "better-typography": "8d4b209",
        "better-ui": "8d4b209",
        "better-writing": "19ab1fa",
        "break": "08aa943",
        "build-design": "4e8a06c",
        "explain-interface": "19ab1fa",
        "interface-review": "8d4b209",
        "state-machine": "19ab1fa",
        "upskill": "547d415",
        "variant": "19ab1fa",
    },
}
# Skills re-synced with upstream after their first copy: skill -> date of the sync.
RESYNCED = {
    skill: "2026-12-11"
    for skill in (
        "animate",
        "animate-expo",
        "animation-performance",
        "animation-vocabulary",
        "apple-design",
        "ask-emil",
        "ask-sonner",
        "better-accessibility",
        "better-layout",
        "brainstorming",
        "break",
        "break-ui",
        "choreograph",
        "emil-design-eng",
        "executing-plans",
        "extract-taste",
        "find-animation-opportunities",
        "find-docs",
        "fix-layout-shift",
        "improve-animations",
        "learn-taste",
        "mobile-native",
        "pick-ui-library",
        "prototype",
        "remove-animations",
        "review-animations",
        "subagent-driven-development",
        "systematic-debugging",
        "write-swift",
    )
}
NOTES = {
    "engineering-workflow": [
        "Vendored skills are unedited copies; each keeps its upstream LICENSE in its own folder.",
        "`writing-skills` from obra/superpowers was removed on 2026-11-30 because `skill-creator` in the "
        "skill-authoring plugin overlaps it and won on its eval tooling.",
        "`playwright` fuses three upstream skills; `licenses/ATTRIBUTION.md` inside it says what came from where. "
        "`git-conventions` is written here; its sources are in `licenses/ATTRIBUTION.md`.",
    ],
    "ui-design": [
        "Vendored skills are unedited copies; each keeps its upstream LICENSE.txt or LICENSE. The MIT license "
        "of emilkowalski/skills, ibelick/skills and the jakubkrehel repositories sits at each repo root, so a "
        "copy of it is placed in each of their skill folders.",
        "The transitions.dev skills are not copied here: their license does not allow redistributing the "
        "library. Install them from upstream with `npx skills add Jakubantalik/transitions.dev`.",
    ],
    "data-analysis": [
        "Vendored skills are unedited copies. The anthropics/knowledge-work-plugins license sits at its repo root, "
        "so a copy of it is placed beside each skill as LICENSE."
    ],
    "skill-authoring": ["Vendored skill is an unedited copy; it keeps its upstream LICENSE.txt."],
    "research-and-writing": [
        "`humanizer` merges two MIT works and adds patterns written here; both MIT texts are in its `licenses/`.",
        "`caveman` is an unedited copy and keeps its upstream LICENSE.",
    ],
}


for _repo, _skills in UI_COLLECTIONS.items():
    for _skill, _commit in _skills.items():
        SOURCES["ui-design"][_skill] = (_repo, f"skills/{_skill}", "2026-12-05", "MIT", "LICENSE")
        COMMITS[_skill] = _commit


def wrap(text, first="", rest=""):
    return textwrap.fill(
        text,
        width=108,
        initial_indent=first,
        subsequent_indent=rest,
        break_long_words=False,
        break_on_hyphens=False,
    )


def frontmatter(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return None, text
    try:
        return yaml.safe_load(m.group(1)) or {}, text
    except yaml.YAMLError:
        return None, text


def skills_of(plugin):
    return sorted(p.parent for p in (plugin / "skills").glob("*/SKILL.md"))


def short(text, limit=150):
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    text = re.sub(r"https?://\S+", "", text)
    if len(text) <= limit:
        return text
    cut = text[:limit]
    stop = max(cut.rfind(". "), cut.rfind("; "))
    return cut[: stop + 1].rstrip(";,") if stop > 50 else cut[: cut.rfind(" ")].rstrip(",;:") + "…"


def third_party_rows(plugin):
    """Parse the skill table of a THIRD_PARTY.md: {skill: (repo, commit, license)}."""
    f = plugin / "THIRD_PARTY.md"
    rows = {}
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if (
                line.startswith("|")
                and len(cells) >= 4
                and not set(cells[0]) <= set("-: ")
                and cells[0] != "skill"
            ):
                rows[cells[0]] = (cells[1], cells[2], cells[3])
    return rows


def write_third_party(name, plugin):
    rows = SOURCES[name]
    out = [
        "# Third party",
        "",
        "Where each skill came from and under what license. `original` means written for this repo.",
        "",
        "| skill | repo | source path | commit | taken | license | license file |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for skill in sorted(rows):
        repo, path, taken, lic, lfile = rows[skill]
        taken = RESYNCED.get(skill, taken)
        lf = f"`skills/{skill}/{lfile}`" if lfile not in ("-",) else "-"
        commit = "-" if repo == "original" else COMMITS.get(skill, "unknown")
        out.append(f"| {skill} | {repo} | {path} | {commit} | {taken} | {lic} | {lf} |")
    out += [""] + [wrap(n) for n in NOTES.get(name, [])]
    (plugin / "THIRD_PARTY.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def write_readme(name, plugin):
    version, category, desc, keywords = META[name]
    skills = skills_of(plugin)
    out = [
        f"# {name}",
        "",
        wrap(desc),
        "",
        f"Install: `/plugin marketplace add frzxw/supercharger`, then `/plugin install {name}@{MARKETPLACE}`.",
        "",
        "For ChatGPT and Codex, see the [marketplace setup](../../README.md#chatgpt-and-codex).",
        "",
        f"## Skills ({len(skills)})",
        "",
    ]
    for d in skills:
        fm, _ = frontmatter(d / "SKILL.md")
        out.append(wrap(f"`{d.name}`: {short((fm or {}).get('description'))}", "- ", "  "))
    out += [
        "",
        "## Sources and licenses",
        "",
        wrap(
            "Most skills here are adapted or copied from open-source projects. Each one is listed with its "
            "upstream repository, commit and license in [THIRD_PARTY.md](THIRD_PARTY.md)."
        ),
        "",
    ]
    if (plugin / "LICENSES").is_dir():
        out += [wrap("The upstream license texts are in `LICENSES/`, one file per repository."), ""]
    (plugin / "README.md").write_text("\n".join(out), encoding="utf-8")


def plugin_manifest(name):
    version, _, desc, keywords = META[name]
    return {
        "name": name,
        "version": version,
        "description": desc,
        "author": OWNER,
        "homepage": f"{REPO}/tree/main/plugins/{name}",
        "repository": REPO,
        "license": LICENSE_FIELD,
        "keywords": keywords,
    }


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def openai_marketplace():
    return {
        "name": MARKETPLACE,
        "interface": {"displayName": "Supercharger"},
        "plugins": [
            {
                "name": name,
                "source": {"source": "local", "path": f"./plugins/{name}"},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": META[name][1].title(),
            }
            for name in sorted(META)
        ],
    }


GROUP_TITLES = {
    "3d-scenes": "3D scenes",
    "animation": "Animation",
    "cinematography": "Cinematography",
    "editorial": "Editorial",
    "data-analysis": "Data analysis",
    "engineering-workflow": "Engineering workflow",
    "infographics": "Infographics",
    "research-and-writing": "Research and writing",
    "scriptwriting": "Scriptwriting",
    "skill-authoring": "Skill authoring",
    "sound-design": "Sound design",
    "ui-design": "UI design",
    "visual-effects": "Visual effects",
}


def write_skills_sh(names):
    """skills.sh.json groups the repository page on skills.sh by plugin. It changes display only."""
    groupings = [
        {
            "title": GROUP_TITLES[n],
            "description": META[n][2],
            "skills": [d.name for d in skills_of(PLUGINS / n)],
        }
        for n in names
    ]
    data = {
        "$schema": "https://skills.sh/schemas/skills.sh.schema.json",
        "notGrouped": "bottom",
        "groupings": groupings,
    }
    (ROOT / "skills.sh.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def cmd_build(_):
    for name in META:
        plugin = PLUGINS / name
        if not plugin.is_dir():
            sys.exit(f"missing plugins/{name}")
        manifest = plugin_manifest(name)
        write_json(plugin / ".claude-plugin/plugin.json", manifest)
        write_json(plugin / "plugin.json", {"$schema": AGENT_PLUGIN_SCHEMA, **manifest})
        if name in SOURCES:
            write_third_party(name, plugin)
        write_readme(name, plugin)
    market = {
        "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
        "name": MARKETPLACE,
        "description": "Claude skills organised by field, each with its sources and licenses.",
        "owner": OWNER,
        "metadata": {
            "description": "Claude skills organised by field, each with its sources and licenses.",
            "version": "0.1.0",
        },
        "plugins": [
            {
                "name": n,
                "source": f"./plugins/{n}",
                "description": META[n][2],
                "version": META[n][0],
                "author": OWNER,
                "homepage": f"{REPO}/tree/main/plugins/{n}",
                "category": META[n][1],
                "keywords": META[n][3],
                "license": LICENSE_FIELD,
            }
            for n in sorted(META)
        ],
    }
    write_json(ROOT / ".claude-plugin/marketplace.json", market)
    write_json(ROOT / OPENAI_MARKETPLACE, openai_marketplace())
    write_skills_sh(sorted(META))
    print(f"built {len(META)} plugins")


def check_evals(plugin, skill_dir, fm, err):
    """Every skill needs evals: owned ones inside the folder, vendored ones in plugins/<plugin>/evals/."""
    name = skill_dir.name
    where = f"{plugin}/{name}"
    inside = skill_dir / "evals" / "evals.json"
    beside = PLUGINS / plugin / "evals" / f"{name}.json"
    f = inside if inside.exists() else beside
    if not f.exists():
        err(where, "no evals (skills/<skill>/evals/evals.json or plugins/<plugin>/evals/<skill>.json)")
        return
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(where, f"evals do not parse: {e}")
        return
    if data.get("skill_name") != (fm.get("name") or name):
        err(where, f"evals skill_name {data.get('skill_name')!r} differs from the skill name")
    evals = data.get("evals")
    if not isinstance(evals, list) or len(evals) < 3:
        err(where, "evals need at least 3 cases")
        return
    ids = [e.get("id") for e in evals]
    if len(set(ids)) != len(ids):
        err(where, "eval ids are not unique")
    for e in evals:
        if not e.get("prompt") or not e.get("expected_output"):
            err(where, f"eval {e.get('id')}: prompt or expected_output missing")
        exp = e.get("expectations")
        if not isinstance(exp, list) or len(exp) < 2 or not all(isinstance(x, str) and x for x in exp):
            err(where, f"eval {e.get('id')}: expectations must be 2 or more strings")


def cmd_validate(_):
    errors, warns = [], []

    def err(where, msg):
        errors.append(f"{where}: {msg}")

    def warn(where, msg):
        warns.append(f"{where}: {msg}")

    def check_generated(path, expected):
        try:
            data = json.loads((ROOT / path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            err(path, str(exc))
            return
        if data != expected:
            err(path, "out of date; run npm run generate")

    check_generated(OPENAI_MARKETPLACE, openai_marketplace())
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = {p["name"]: p for p in market["plugins"]}
    dirs = {p.name for p in PLUGINS.iterdir() if p.is_dir()}
    for n in dirs - set(listed):
        err("marketplace", f"plugins/{n} is not listed")
    for n, p in listed.items():
        if not (ROOT / p["source"]).is_dir():
            err("marketplace", f"{n}: source {p['source']} does not exist")
    for plugin in sorted(PLUGINS.iterdir()):
        if not plugin.is_dir():
            continue
        n = plugin.name
        if n in META:
            check_generated(
                Path("plugins") / n / "plugin.json", {"$schema": AGENT_PLUGIN_SCHEMA, **plugin_manifest(n)}
            )
        mf = plugin / ".claude-plugin" / "plugin.json"
        if not mf.exists():
            err(n, "missing .claude-plugin/plugin.json")
            continue
        m = json.loads(mf.read_text(encoding="utf-8"))
        if m.get("name") != n:
            err(n, f"manifest name {m.get('name')!r} differs from the folder")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n):
            err(n, "name is not kebab-case")
        if not re.fullmatch(r"\d+\.\d+\.\d+", str(m.get("version", ""))):
            err(n, "version is not semver")
        for key in ("description", "author", "license"):
            if not m.get(key):
                err(n, f"manifest lacks {key}")
        for stray in ("skills", "agents", "commands", "hooks"):
            if (plugin / ".claude-plugin" / stray).exists():
                err(n, f"{stray}/ must sit at the plugin root, not in .claude-plugin/")
        for f in ("README.md", "THIRD_PARTY.md"):
            if not (plugin / f).exists():
                err(n, f"missing {f}")
        skills = skills_of(plugin)
        if not skills:
            err(n, "no skills")
        elif not (plugin / "skills" / f"{n}-guide" / "SKILL.md").exists():
            warn(n, f"no {n}-guide skill")
        rows = third_party_rows(plugin)
        names = set()
        for d in skills:
            where = f"{n}/{d.name}"
            fm, text = frontmatter(d / "SKILL.md")
            if fm is None:
                err(where, "frontmatter missing or invalid YAML")
                continue
            names.add(d.name)
            if fm.get("name") != d.name:
                warn(where, f"frontmatter name {fm.get('name')!r} differs from folder")
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.name) or len(d.name) > 64:
                err(where, "folder name must be kebab-case, 64 characters at most")
            desc = str(fm.get("description") or "")
            if not desc:
                err(where, "no description")
            elif len(desc) > 1024:
                warn(where, f"description is {len(desc)} characters; the limit is 1024")
            elif not re.search(r"\b(use|when|trigger|should be used|for)\b", desc, re.I):
                warn(where, "description does not say when to use the skill")
            if "<" in desc or ">" in desc:
                warn(where, "description contains angle brackets")
            lines = text.count("\n")
            if lines > 500:
                warn(where, f"SKILL.md has {lines} lines; skill-creator advises under 500")
            for stray in ("README.md", "CHANGELOG.md", "INSTALLATION_GUIDE.md"):
                if (d / stray).exists():
                    warn(where, f"{stray} inside a skill folder; fold it into SKILL.md or references/")
            check_evals(n, d, fm, err)
            if d.name not in rows and n not in SOURCES:
                err(where, "no row in THIRD_PARTY.md")
            if n in SOURCES and d.name not in SOURCES[n]:
                err(where, "no provenance in tools/plugins.py")
        for s in rows:
            if s not in names:
                warn(n, f"THIRD_PARTY.md lists {s}, which is not a skill folder")
        lic_dir = plugin / "LICENSES"
        for repo, _commit, _lic in rows.values():
            missing = not (lic_dir / (repo.replace("/", "__") + ".txt")).exists()
            if repo not in ("original", "") and lic_dir.is_dir() and missing:
                err(n, f"no license text for {repo} in LICENSES/")
    for w in warns:
        print("warn ", w)
    for e in errors:
        print("error", e)
    print(f"{len(errors)} errors, {len(warns)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    cmds = {"build": cmd_build, "validate": cmd_validate}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](None)
