# Catalog

The plugins and skills this repository keeps, grouped by field. Each field page lists its plugins with their
skills, agents and commands, plus the built-in skills that belong to that field.

28 plugins, 240 plugin skills, 10 built-in skills, 15 fields.
Out of an inventory of 60 plugins and 494 skills:
[what was left out and why](overlaps.md).

The pages record what exists and who made it. They do not copy the skill files; skills vendored
into this repo have their own folders.

## Fields

| Field | Plugins | Skills | Built-in | Scope |
| --- | --- | --- | --- | --- |
| [Scriptwriting](scriptwriting/README.md) | 1 | 22 | 0 | Research, ideas, hooks, story structure, storyboards and previs for short video. |
| [Editorial](editorial/README.md) | 1 | 21 | 0 | Cuts, continuity, pacing, beat sync, transitions, B-roll and shot recipes. |
| [Cinematography](cinematography/README.md) | 1 | 25 | 0 | Camera movement, shot size, lenses, composition, lighting, lookdev and exposure. |
| [Sound design](sound-design/README.md) | 1 | 11 | 0 | Cue maps, SFX, music, mix, loudness and licensing. |
| [Visual effects](visual-effects/README.md) | 1 | 6 | 0 | Fire, smoke, particles, shaders, bloom, physics and simulation. |
| [3D scenes](3d-scenes/README.md) | 1 | 15 | 0 | Blender and Three.js scene work: blockout, set dressing, environments, cities, vegetation, creatures, sky. |
| [Animation](animation/README.md) | 5 | 35 | 0 | Animation principles, timing, easing, characters, kinetic type, SVG, GSAP and reel-style animation kits. |
| [Infographics and data viz](infographics/README.md) | 1 | 7 | 1 | Charts, infographics, maps and data motion, with honest scales and clear headlines. |
| [Video tooling](video-tooling/README.md) | 3 | 26 | 1 | HTML-to-video and React-to-video renderers: HyperFrames and Remotion. |
| [UI and UX design](ui-design/README.md) | 6 | 32 | 0 | Anti-slop frontend design, UX writing, accessibility, design handoff and research, and motion for interfaces. |
| [Engineering workflow](engineering-workflow/README.md) | 4 | 26 | 0 | Feature development, code and PR review, testing strategy, incident response and other engineering routines. |
| [Data and analytics](data-analytics/README.md) | 1 | 7 | 0 | SQL, exploration, statistics, validation, visualisation and dashboards. |
| [Documents and office files](documents-office/README.md) | 0 | 0 | 6 | Word, Excel, PowerPoint and PDF files, and co-authoring documents. |
| [Research and writing](research-and-writing/README.md) | 0 | 0 | 2 | Deep research across many sources, and learning new topics. |
| [Skill and plugin authoring](skill-authoring/README.md) | 2 | 7 | 0 | Building plugins, agents, hooks and commands for Claude Code, and recommending automations. |

## Plugin index

| Plugin | Field | Version | Author |
| --- | --- | --- | --- |
| 3d-scenes | [3D scenes](3d-scenes/README.md#3d-scenes) | 1.0.0 | frzxw |
| anidoodle | [Animation](animation/README.md#anidoodle) | 0.10.1 | Alex Greenshpun |
| animation | [Animation](animation/README.md#animation) | 1.0.0 | frzxw |
| cinematography | [Cinematography](cinematography/README.md#cinematography) | 1.0.0 | frzxw |
| claude-animation-skills | [Animation](animation/README.md#claude-animation-skills) | 1.1.1 | Artem Novitckii |
| claude-code-setup | [Skill and plugin authoring](skill-authoring/README.md#claude-code-setup) | 1.0.0 | Anthropic |
| data | [Data and analytics](data-analytics/README.md#data) | 1.1.0 | Anthropic |
| design | [UI and UX design](ui-design/README.md#design) | 1.2.0 | Anthropic |
| design-engineering | [UI and UX design](ui-design/README.md#design-engineering) | 0.1.0 | Emil Kowalski |
| editorial | [Editorial](editorial/README.md#editorial) | 1.0.0 | frzxw |
| engineering | [Engineering workflow](engineering-workflow/README.md#engineering) | 1.2.0 | Anthropic |
| feature-dev | [Engineering workflow](engineering-workflow/README.md#feature-dev) | 1.0.1 | Anthropic |
| gsap-skills | [Animation](animation/README.md#gsap-skills) | 1.0.0 |  |
| hyperframes | [Video tooling](video-tooling/README.md#hyperframes) | 0.1.0 | HeyGen |
| impeccable | [UI and UX design](ui-design/README.md#impeccable) | 4.12.0 | Paul Bakaus |
| infographics | [Infographics and data viz](infographics/README.md#infographics) | 1.0.0 | frzxw |
| mattpocock-skills | [Engineering workflow](engineering-workflow/README.md#mattpocock-skills) | 1.2.3 | Matt Pocock |
| plugin-dev | [Skill and plugin authoring](skill-authoring/README.md#plugin-dev) | 0.1.2 | Anthropic |
| pr-review-toolkit | [Engineering workflow](engineering-workflow/README.md#pr-review-toolkit) | 1.0.1 | Anthropic |
| remotion | [Video tooling](video-tooling/README.md#remotion) | 4.0.528 | Remotion |
| remotion-agent-skills | [Video tooling](video-tooling/README.md#remotion-agent-skills) | 0.2.0 | phamthanhnghia |
| scriptwriting | [Scriptwriting](scriptwriting/README.md#scriptwriting) | 1.0.0 | frzxw |
| sound-design | [Sound design](sound-design/README.md#sound-design) | 1.0.0 | frzxw |
| svg-animation | [Animation](animation/README.md#svg-animation) | 0.2.0 | iart-ai, openmontageinc, supermemoryai (merged) |
| ui-ux-pro-max | [UI and UX design](ui-design/README.md#ui-ux-pro-max) | 0.1.0 | Personal clone |
| ux-system-principles | [UI and UX design](ui-design/README.md#ux-system-principles) | 0.2.0 |  |
| visual-effects | [Visual effects](visual-effects/README.md#visual-effects) | 1.0.0 | frzxw |
| web-design-guidelines | [UI and UX design](ui-design/README.md#web-design-guidelines) | 0.1.0 | Personal clone |

## Refreshing

```bash
python3 catalog/tools/catalog.py export <path-to-claude-plugins-dir>
python3 catalog/tools/catalog.py build
npm run format
```

`export` rewrites `inventory.json`. `builtin.json` and `curation.json` are edited by hand: built-in
skills are not on disk, and curation holds the keep-or-drop decisions. To add a plugin or built-in
skill, give it a field in `catalog/tools/catalog.py`; `build` stops with a list of anything unmapped.
