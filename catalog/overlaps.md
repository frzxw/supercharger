# Left out and why

The inventory holds every plugin and skill that was considered. The catalog lists only the ones worth
keeping: where skills overlap, one wins and the rest are dropped. This page records each call.

Inventory: 60 plugins, 494 plugin skills.

Back to the [catalog](README.md).

## Overlaps

| Topic | Winner | Dropped | Why |
| --- | --- | --- | --- |
| Test-driven development | `repo: superpowers/test-driven-development` | `mattpocock-skills:tdd` | Fuller (9.5 KB plus a tests reference) than mattpocock's 3.5 KB version, and already vendored here. |
| Debugging | `repo: superpowers/systematic-debugging` | `mattpocock-skills:diagnosing-bugs`, `engineering:debug` | 28 KB with two helper scripts. engineering:debug is a 4 KB single file; diagnosing-bugs covers the same loop. |
| Reviewing a diff | `pr-review-toolkit:review-pr` | `mattpocock-skills:code-review`, `engineering:code-review` | Six specialised review agents (comments, tests, silent failures, types, general quality, simplification) against a single prompt in the others. Review process stays with repo: superpowers/requesting-code-review and receiving-code-review. |
| Stress-testing a plan | `mattpocock-skills:grilling` | `mattpocock-skills:grill-me`, `mattpocock-skills:grill-with-docs` | grill-me and grill-with-docs are 157 and 247 byte wrappers that only call grilling. Doc creation is covered by domain-modeling. |
| Implementing a spec | `repo: superpowers/executing-plans` | `mattpocock-skills:implement`, `mattpocock-skills:implement-spec` | implement is a 433 byte prompt that chains tdd and code-review, and implement-spec repeats the loop. executing-plans covers it and is vendored here. |
| Pull request text | `repo: git-conventions` | `mattpocock-skills:pr` | Covers PR titles and bodies together with commits, branches, merges and enforcement. |
| Writing skills | `repo: skill-creator` | `plugin-dev:skill-development` | skill-creator has an eval loop with benchmarking, blind comparison, description optimisation and ten scripts. superpowers/writing-skills was deleted from this repo; its distinctive part is the pressure-test method for discipline skills, which is now gone. plugin-dev's skill-development covers the same ground as skill-creator. |
| Anti-slop UI design | `impeccable` | `design-taste-frontend`, `ui-taste`, `unslop`, `design:design-critique` | One skill with 24 commands (critique, audit, polish, animate, typeset, harden and more), agents, hooks, and version 4.12. The others cover slices of it: unslop is the polish pass, ui-taste needs the hosted UIZZE service, and design-taste-frontend ships 1,631 files (35 MB). |
| UX copy and accessibility | `ux-system-principles` | `design:ux-copy`, `design:accessibility-review` | Eight narrow, vendor-neutral skills (writing for users and messages, inclusive content, accessibility-first). They cover design:ux-copy and design:accessibility-review. |
| Remotion | `remotion` | `remotion-agent-skills:remotion-core`, `remotion-agent-skills:remotion-animation` | The official plugin carries the rules (remotion-best-practices has 128 files). remotion-agent-skills keeps its formats, media, creative and data-viz skills and loses core and animation. |
| Style engines for code-made animation | `anidoodle` | `papercraft`, `flat-vector-explainer`, `claude-animated-shorts`, `rossark-motion-skill` | anidoodle is one skill with 32 styles, scores and narration. claude-animation-skills stays for its ten named reel styles. Dropped: papercraft (same ground, broader), flat-vector-explainer (calls itself an unvalidated draft), claude-animated-shorts (overlaps zach-d-films), rossark-motion-skill (overlaps the motion principles in the animation plugin). |
| SQL and charts in the data plugin | `data:sql-queries` | `data:write-query`, `data:create-viz`, `data:data-visualization` | Multi-dialect, while write-query repeats it for one dialect. Chart skills are covered by the dataviz built-in and the infographics plugin. |

## Left out by rule

### Platform and vendor plugins

Vendor and platform plugins install from their own marketplace, tie to an account or MCP server, and update
on the vendor's schedule. Language servers and hook-only plugins ship no skills.

`vercel`, `cloudflare`, `render`, `expo`, `neon`, `supabase`, `upstash`, `stripe`, `sentry`,
`grafana-cloud-mcp`, `figma`, `coderabbit`, `postiz`, `pdf-viewer`, `claude-security`, `security-guidance`,
`gopls-lsp`, `pyright-lsp`, `typescript-lsp`, `rust-analyzer-lsp`, `cowork-plugin-management`

### Built-in skills for Claude's own app

Built-in skills that only operate Claude's own app: artifacts, browsers, computer use, memory, setup and
usage reports, product facts.

`docs`, `google-workspace`, `computer-use`, `chrome-browser`, `built-in-browser`, `import-memory`,
`morning`, `setup-claude`, `explain-usage`, `plugin-authoring`, `cowork-plugin`, `product-self-knowledge`,
`file-reading`

### Already vendored in this repo

Already vendored in this repo, so the root README documents them. Listing them again would duplicate that.

`superpowers`, `skill-creator`, `frontend-design`, `humanizer`, `design:design-system`,
`engineering:system-design`, `builtin skill-creator`, `builtin frontend-design`, `builtin
web-artifacts-builder`

### Narrow or author-specific skills

Tied to the author's own course, library, workspace or a single repo layout, so little use outside it.

`mattpocock-skills:ask-matt`, `mattpocock-skills:loop-me`, `mattpocock-skills:teach`,
`mattpocock-skills:wait-what`, `mattpocock-skills:writing-beats`, `mattpocock-skills:writing-fragments`,
`mattpocock-skills:writing-shape`, `mattpocock-skills:scaffold-exercises`,
`mattpocock-skills:migrate-to-shoehorn`, `mattpocock-skills:setup-ts-deep-modules`,
`mattpocock-skills:setup-matt-pocock-skills`, `design-engineering:ask-emil`, `design-engineering:ask-sonner`
