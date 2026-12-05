# Hook managers: lefthook, husky, pre-commit

The commit-msg hook is what makes the standard local: commitlint runs
before the commit exists. Any manager that can run
`commitlint --edit <file>` on commit-msg works; the differences are
runtime cost and ecosystem fit.

## lefthook (default in this standard)

One Go binary, no runtime dependency, config in `lefthook.yml`.
Runs the same in a Rust repo, a JS repo, and a docs repo, which is
why the standard ships it. Install per repo: add the binary (package
manager, release download, or the npm wrapper package `lefthook`),
then `lefthook install`. Bypass: `LEFTHOOK=0`.

## husky + lint-staged (npm-only repos)

husky stores hooks as files under `.husky/` (`commit-msg`,
`pre-commit`) and installs them via the `prepare` script;
lint-staged runs formatters on staged files only. Fits repos that
are already all-npm; adds nothing outside that ecosystem. The
commit-msg hook file contains one line:
`npx --no-install commitlint --edit "$1"`. Bypass: `--no-verify` or
`HUSKY=0`.

## pre-commit framework (Python-ecosystem repos)

`.pre-commit-config.yaml` with the commitlint hook repo, installed
by `pre-commit install --hook-type commit-msg`. Fits repos already
using the framework for other hooks; brings a Python dependency to
repos that have none. Bypass: `SKIP=commitlint` per hook, or
`--no-verify`.

## Rules that hold for every manager

- Hooks are installed by a documented setup step that survives a
  fresh clone; a hook that exists only on one machine is not
  enforcement.
- Hooks stay fast (staged files only, no full test suites) or
  developers learn to bypass them, and the bypass becomes the
  culture.
- CI re-checks the commit range and the PR title regardless; the
  hook is the fast feedback, never the only gate.
