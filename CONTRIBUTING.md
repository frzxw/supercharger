# Contributing

Thanks for helping. Read the [Code of Conduct](CODE_OF_CONDUCT.md) first.

## Before you start

- A new skill or plugin: open a skill request issue so the field and the overlap with existing skills
  are settled first. The [catalog](catalog/overlaps.md) records which skill won each overlap.
- A fix to an existing skill: open a pull request directly.
- A vendored skill: fix it upstream. This repository only syncs it.

## Set up

```bash
npm install          # installs Biome, markdownlint, commitlint and the Lefthook git hooks
pip install pyyaml ruff
```

## Add a skill

1. Copy [template/SKILL.md](template/SKILL.md) to `plugins/<plugin>/skills/<skill-name>/SKILL.md`.
2. Write the description first. It must say what the skill does and when to use it. See
   [docs/authoring.md](docs/authoring.md).
3. Add `evals/evals.json` next to it, using [template/evals.json](template/evals.json) and
   [docs/evals.md](docs/evals.md). Include a near-miss case.
4. If the skill comes from another project, add its license text under `LICENSES/` and a row in the
   plugin's `THIRD_PARTY.md` with the repository, commit and license.
5. Run the checks.

## Checks

```bash
npm run generate   # after changing a generator or a plugin list
npm run check      # Biome, markdownlint, ruff, plugin validator, evals schema
```

Lefthook runs the relevant checks on commit and validates the commit message. `LEFTHOOK=0` skips the hooks.

CI runs the same checks. A pull request merges when they pass.

## Branches

| Branch         | Purpose                                                                           |
| -------------- | --------------------------------------------------------------------------------- |
| `main`         | Released state. Only release pull requests and hotfixes land here.                |
| `develop`      | Integration branch. Open pull requests against it.                                |
| `experimental` | Scratch space for trying skills and tooling. Nothing here is supported or merged blindly. |
| `feat/*`, `fix/*`, `docs/*`, `ci/*` | Short-lived branches cut from `develop`. Deleted after merge. |

Promote `develop` to `main` with a pull request when a release is ready. release-please then opens the
release pull request.

## Commits and pull requests

- Conventional Commits: `feat(editorial): add whip-pan transition`, `fix(cinematography): correct EV table`.
  Scope is the plugin name.
- One concern per commit.
- Fill in the pull request template.

## Licensing

Original contributions are under the [MIT license](LICENSE). Do not submit material you cannot license
that way. Third-party material keeps its own license and must be listed in `THIRD_PARTY.md`.
