# Agent instructions

This repository is a marketplace of Claude skills, one plugin per field. Read
[docs/architecture.md](docs/architecture.md) before changing the layout.

## Commands

```bash
npm run generate        # manifests, plugin READMEs, marketplace and catalog, then format
npm run validate        # structure, frontmatter, evals, provenance; must show 0 errors
npm run validate:evals  # evals files against schemas/evals.schema.json
npm run lint:fix        # Biome (JSON, JS) and markdownlint --fix
npm run check           # everything CI runs
```

## Rules

- Never edit the body of a vendored skill. Its row in `plugins/<plugin>/THIRD_PARTY.md` says it is
  copied from upstream. Change behaviour in a wrapper skill or in the plugin guide.
- Do not hand-edit generated files: `plugin.json`, plugin `README.md`, assembled `THIRD_PARTY.md`,
  `.claude-plugin/marketplace.json`, `catalog/**` pages. Change the generator.
- Each new skill needs frontmatter `name` equal to its folder, a description that says what it does and
  when to use it, evals, and a provenance row.
- Do not invent sources, licenses or commit hashes. Look them up or leave the row marked unknown.
- Commits use Conventional Commits, one concern each. Do not push to `main`; open a pull request.

## Tooling

Biome formats and lints JSON and JS. markdownlint-cli2 checks Markdown (Biome has no stable Markdown
support and breaks YAML frontmatter, so Markdown is excluded from it). Ruff covers the Python tools.
Lefthook runs these on commit and runs commitlint on the message.
