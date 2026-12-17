# Catalog

Supercharger ships 224 skills in 13 plugins. Each field lists skills by `plugin:skill`.
Follow a skill name to read its instructions. See [installation](../README.md#install) to get started.

<a id="fields"></a>

## Plugin index

| Field | Plugin | Version | Skills | Scope |
| --- | --- | --- | ---: | --- |
| [3D scenes](3d-scenes/README.md) | `3d-scenes` | 1.0.0 | 16 | 3D scene work in Blender and Three.js: blockout, set dressing, environments, cities, vegetation, creatures and sky. |
| [Animation](animation/README.md) | `animation` | 1.0.0 | 15 | Animation craft: principles, timing, easing, characters, kinetic text, titles and procedural motion. |
| [Cinematography](cinematography/README.md) | `cinematography` | 1.0.0 | 26 | Camera and light: movement, shot size, angle, lenses, composition, lighting, lookdev and exposure. |
| [Data analysis](data-analysis/README.md) | `data-analysis` | 0.1.0 | 4 | Data work: SQL across dialects, data validation before sharing, and Postgres performance and schema practice. |
| [Editorial](editorial/README.md) | `editorial` | 1.0.0 | 22 | Editing craft: continuity, cuts, pacing, beat sync, transitions, B-roll and shot recipes. |
| [Engineering workflow](engineering-workflow/README.md) | `engineering-workflow` | 0.1.0 | 29 | Engineering process skills: TDD, debugging, planning and review, git conventions, browser and web-app testing, OWASP security review, API and OpenAPI design, CI/CD and deploy checklists, docs and ADRs, MCP server building. |
| [Infographics](infographics/README.md) | `infographics` | 1.0.0 | 8 | Data graphics: charts, infographics, maps and data motion with honest scales. |
| [Research and writing](research-and-writing/README.md) | `research-and-writing` | 0.1.0 | 3 | Prose skills: remove AI-writing patterns and answer tersely. |
| [Scriptwriting](scriptwriting/README.md) | `scriptwriting` | 1.0.0 | 23 | Scripting for short video: research, ideas, hooks, story structure, storyboards and previs. |
| [Skill authoring](skill-authoring/README.md) | `skill-authoring` | 0.1.0 | 1 | Skills for building skills: create, improve and evaluate Claude skills. |
| [Sound design](sound-design/README.md) | `sound-design` | 1.0.0 | 12 | Sound for video: cue maps, SFX, music, mix, loudness and licensing. |
| [UI design](ui-design/README.md) | `ui-design` | 0.2.0 | 58 | UI design and interface motion: visual direction, design systems, accessibility, animation, layout, typography, colour, UI review and web artifacts. |
| [Visual effects](visual-effects/README.md) | `visual-effects` | 1.0.0 | 7 | Visual effects: fire, smoke, particles, shaders, bloom, physics and simulation. |

## Refreshing

Run `npm run generate` from the repository root, then `npm run check`.
The [generator](tools/catalog.py) reads the marketplace, both manifests for each plugin and the
frontmatter in `plugins/<plugin>/skills/<skill>/SKILL.md`. It rebuilds [inventory.json](inventory.json)
and the field pages. Local installations and built-in skills do not affect the catalog.

The old [builtin.json][builtins] listed skills bundled with Claude. The old [curation.json][rules]
filtered a local installation. Both files are archived. Use `inventory.json` for shipped skills and
see [overlap decisions](overlaps.md) for the selection history.

[builtins]: https://github.com/frzxw/supercharger/blob/04dab60c214fdb90ce2b67eb9733a61328dede21/catalog/builtin.json
[rules]: https://github.com/frzxw/supercharger/blob/04dab60c214fdb90ce2b67eb9733a61328dede21/catalog/curation.json

## Inspect a local installation

Install PyYAML in your Python environment with `python3 -m pip install PyYAML`.
Pass the directory containing the plugin folders. Each folder needs a Claude manifest at
`.claude-plugin/plugin.json` and skills under `skills/<skill>/SKILL.md`.

```bash
python3 catalog/tools/catalog.py export /path/to/plugins
```

Replace `/path/to/plugins` with your directory. The command prints a JSON list to stdout and leaves
the catalog unchanged. It lists skills on disk. Your current session may enable only some of them.
If you save the output, keep it outside the repository.
