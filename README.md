# supercharger

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/frzxw/supercharger/actions/workflows/validate.yml/badge.svg)](https://github.com/frzxw/supercharger/actions/workflows/validate.yml)

Agent skills for designers, engineers and video makers, packaged as Claude Code plugins, one per field.
172 skills in 13 plugins. Every skill has evals and a recorded source and license.

Skills follow the [Agent Skills](https://agentskills.io/specification) format, so any compatible agent
can use them. Install a whole field as a plugin, or a single skill.

## Install

As a Claude Code plugin, one field at a time:

```text
/plugin marketplace add frzxw/supercharger
/plugin install editorial@supercharger
```

With the [skills CLI](https://skills.sh), all skills or just the ones you pick:

```bash
npx skills add frzxw/supercharger --list
npx skills add frzxw/supercharger --skill cut-types --skill hook-first-3s -a claude-code
npx skills add frzxw/supercharger --all
```

## Plugins

Each plugin has a `<plugin>-guide` skill. Start there: it routes a request to the right skill and chains
skills into a workflow.

| Plugin                                               | Skills | For                                                                                     |
| ---------------------------------------------------- | -----: | --------------------------------------------------------------------------------------- |
| [scriptwriting](plugins/scriptwriting)               |     23 | Hooks, story structure, scripts, storyboards, previs, research and sourcing             |
| [editorial](plugins/editorial)                       |     22 | Cuts, continuity, pacing, beat sync, transitions, B-roll                                |
| [cinematography](plugins/cinematography)             |     26 | Shot size, angle, movement, lenses, composition, lighting, Blender and Three.js cameras |
| [sound-design](plugins/sound-design)                 |     12 | Cue maps, SFX, music, mix, loudness and licensing                                       |
| [visual-effects](plugins/visual-effects)             |      7 | Fire, smoke, particles, shaders, bloom, physics, simulation                             |
| [3d-scenes](plugins/3d-scenes)                       |     16 | Blender blockout, set dressing, environments, cities, vegetation, creatures             |
| [animation](plugins/animation)                       |     15 | The 12 principles, timing, easing, characters, kinetic type, titles                     |
| [infographics](plugins/infographics)                 |      8 | Chart choice, honest scales, headlines, sources, maps and data motion                   |
| [engineering-workflow](plugins/engineering-workflow) |     29 | TDD, debugging, review, testing, OWASP security, API design, CI/CD, docs, MCP servers   |
| [ui-design](plugins/ui-design)                       |      6 | Distinctive frontend design, design-system audits, web artifacts, accessibility         |
| [data-analysis](plugins/data-analysis)               |      4 | SQL across dialects, data validation, Postgres performance and schema                   |
| [research-and-writing](plugins/research-and-writing) |      3 | Remove AI-writing patterns, terse answers                                               |
| [skill-authoring](plugins/skill-authoring)           |      1 | Create, improve and evaluate skills                                                     |

## Layout

```text
.claude-plugin/marketplace.json   the marketplace
plugins/<field>/                  one plugin: manifest, README, THIRD_PARTY.md, skills/, evals/
catalog/                          what is in use and why, grouped by field, with overlap decisions
docs/                             architecture, authoring guide, evals guide, GitHub setup
template/                         starting point for a new skill and its evals
tools/plugins.py                  builds manifests and validates structure, frontmatter, evals, provenance
```

See [docs/architecture.md](docs/architecture.md) for the rules behind it.

## Sources and licenses

Some skills are original. Many are adapted from or copied from other projects, and each keeps its own
license. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) explains how this is tracked, and each plugin's
`THIRD_PARTY.md` lists the repository, commit and license of every skill. The [MIT license](LICENSE)
covers only the original work.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Security issues go
through [SECURITY.md](SECURITY.md). Questions go to [SUPPORT.md](SUPPORT.md). Agents working in this
repository should read [AGENTS.md](AGENTS.md).

Open pull requests against `develop`. `main` only receives reviewed, released work. Merges are squash-only,
so the pull request title must be a Conventional Commit: release-please reads it to pick the next version
and write the [changelog](CHANGELOG.md). See [docs/github-setup.md](docs/github-setup.md) for branch
protection and the release flow.

```bash
npm install            # tooling and git hooks (Lefthook)
pip install pyyaml ruff
npm run check          # Biome, markdownlint, ruff, plugin validator, evals schema
```

## Citing

Use [CITATION.cff](CITATION.cff), or the "Cite this repository" button on GitHub.
