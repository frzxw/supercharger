# Architecture

The repository follows the Agent Skills format and packages each field for ChatGPT, Codex and Claude.
Both marketplaces point to the same plugin folders.

```text
.
├── .agents/plugins/marketplace.json ChatGPT and Codex marketplace
├── .claude-plugin/marketplace.json   Claude marketplace
├── .github/                          CI, issue and PR templates, Dependabot, code owners
├── plugins/<field>/                  one installable plugin per field
│   ├── plugin.json                  Agent Plugins manifest for ChatGPT and Codex
│   ├── .claude-plugin/plugin.json    Claude manifest
│   ├── README.md                     what the plugin is for and which skills it holds
│   ├── THIRD_PARTY.md                source, commit and license of every skill
│   ├── LICENSES/                     upstream license texts
│   ├── evals/<skill>.json            evals for vendored skills (their folders stay untouched)
│   └── skills/<skill>/
│       ├── SKILL.md                  frontmatter plus instructions
│       ├── evals/evals.json          evals for skills owned here
│       └── references/ scripts/ assets/
├── catalog/                          what is in use and why, grouped by field, with overlap decisions
├── docs/                             this file, the authoring guide, the evals guide
├── template/                         starting point for a new skill and its evals
├── tools/plugins.py                  builds manifests and READMEs, validates everything
└── LICENSE, THIRD_PARTY_NOTICES.md, CONTRIBUTING.md, SECURITY.md, CODE_OF_CONDUCT.md, CHANGELOG.md
```

## Rules the layout enforces

- One plugin per field. A request lands in one place, and a plugin can be installed on its own.
- Components sit at the plugin root. Only `plugin.json` lives in `.claude-plugin/`.
- Every plugin with more than one skill has a `<plugin>-guide` skill that routes a
  request to the right skill and chains skills into a workflow.
- Every skill has evals. Owned skills keep them inside the skill folder. Vendored skills are copied
  as-is, so their evals sit one level up in `plugins/<plugin>/evals/`.
- Every skill has a provenance row. Original work says `original`; everything else names the upstream
  repository, the commit and the license.
- Generated files (`plugin.json`, plugin READMEs, `THIRD_PARTY.md` for assembled plugins, the
  marketplaces, the catalog pages) come from `tools/plugins.py` and `catalog/tools/catalog.py`. Edit the
  generator, not the output.

## Vendored versus owned

Vendored skills are copies of other projects. Their bodies are not edited, so a later sync stays a plain
diff. Owned skills are edited freely. Anything that changes a vendored skill belongs in a wrapper skill
or in the plugin guide.
