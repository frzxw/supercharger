# GitHub repository settings

These settings live on GitHub, not in the tree. Run `bash tools/github-setup.sh` as a repository admin with
the GitHub CLI signed in. The script is safe to run again: it updates the rulesets in place and replaces the
topic list. Run it after `main` holds the final history and CI has run once, because the rulesets require
those checks.

## What the script sets

| Area            | Setting                                                                                       |
| --------------- | --------------------------------------------------------------------------------------------- |
| About           | Description with the live skill count, website pointing at the README, 13 topics     |
| Features        | Issues and Discussions on. Wiki and Projects off                                               |
| Merging         | Squash only, title and body taken from the pull request, auto-merge, update branch, delete head branches after merge |
| Labels          | One `plugin: <name>` label per plugin, plus `skill`, `evals`, `provenance`, `vendored`, `ci`, `skip-changelog` |
| Security        | Dependabot alerts and security updates, secret scanning, push protection, private vulnerability reporting |
| Rulesets        | `main protection` and `develop protection`, from `.github/rulesets/`                           |
| Actions         | Read-only default token, allowed to open pull requests (release-please needs it)               |

## Branch protection

Both rulesets block deletion and force pushes, require a pull request with resolved review threads, allow
squash merges only, and require these checks to pass on an up-to-date branch: `lint, validate, evals`,
`generated files are current`, `conventional commits`, `actionlint` and `claude plugin validate`. `main` also
requires linear history. Reviews are not required, so a sole maintainer can merge after the checks pass.
Raise `required_approving_review_count` in the JSON files when there is a second maintainer.

## Branches

- `main`: released work. It changes only through pull requests, and release-please reads it.
- `develop`: where feature branches merge. Dependabot targets it.
- `experimental`: not covered by a ruleset.

Whether `develop` becomes the default branch is a separate choice. While `main` is the default, the About
box, README and skills.sh read from `main`.

## Releases

[release-please](https://github.com/googleapis/release-please) reads the Conventional Commits on `main` and
keeps a release pull request open. Merging it tags `vX.Y.Z`, updates [CHANGELOG.md](../CHANGELOG.md) and
publishes a GitHub release. While the version is below 1.0.0, `feat` raises the minor number and `fix` the
patch number. A breaking change (`type!:` or a `BREAKING CHANGE:` footer) raises the minor number until 1.0.0
and the major number after it. Do not create tags or releases by hand.

Pull requests opened with the default `GITHUB_TOKEN` do not start CI, so the required checks would never
report on the release pull request. Create a fine-grained personal access token for this repository with
Contents and Pull requests set to read and write, and store it as the Actions secret `RELEASE_PLEASE_TOKEN`:

```bash
gh secret set RELEASE_PLEASE_TOKEN --repo frzxw/supercharger
```

Without the secret the workflow still runs, but you must close and reopen the release pull request to start
its checks.

## skills.sh

Listing is automatic: the repository appears on [skills.sh](https://skills.sh) after someone installs it with
`npx skills add frzxw/supercharger`. `skills.sh.json` at the root only groups the page by plugin; `npm run generate`
rebuilds it. `template/SKILL.md` carries `metadata.internal: true` so the skills CLI does not list it.

## Manual steps

GitHub offers no API for these:

- Upload a social preview image (1280 x 640) under Settings, General.
- Create Discussions categories under the Discussions tab.
- Enable the Sponsor button only if you want one: add `.github/FUNDING.yml`.
