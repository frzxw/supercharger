# Configuration management plan: <repo name>

This document records how this repository applies the git-conventions
standard (ISO/IEC/IEEE 12207 Configuration Management process;
ISO 10007 disciplines). It is a controlled document: changes to it go
through pull request review like code.

## Identification

- Configuration items: source tree, changelog, this plan, CI configs.
- Change ID: the pull request number. Commits, reviews, changelog
  entries, and status records reference it.
- Version scheme: Semantic Versioning; tags are `vX.Y.Z`.
- Pre-1.0 status: yes / no (record when the repo leaves pre-1.0 rules).

## Scope enum

The components a commit scope may name. Mirrors `scope-enum` in
`commitlint.config.mjs`; the two change together or not at all.

| Scope | Component |
| ----- | --------- |
|       |           |

## Change control

- Branch model: GitHub Flow on protected `main`; branch names
  `<type>/<slug>`.
- Merge method: squash; PR title becomes the landed subject.
- Merge authority: one approving review; the PR title check and the
  commit-range check must pass.
- Variance path: emergency merges record the variance in the PR
  description (what was skipped, approver, restoring follow-up).

## Changelog path

- Tool: git-cliff / release-please / hand-kept (pick one, delete rest).
- Hidden types: docs, style, test, build, ci, chore, unless a change
  is user-observable.
- Local type additions beyond the standard enum: none / list with
  reason.

## Baselines and releases

- A release is a tag plus a release manifest plus a status-accounting
  report; the configuration audit checklist runs before tagging.
- Release and hotfix branches: none / list with merge targets.

## Tailoring

Deviations from the standard, each with the reason and the date it
was decided:

| Deviation | Reason | Date |
| --------- | ------ | ---- |
|           |        |      |

## Install verification

| Check                                          | Result | Date |
| ---------------------------------------------- | ------ | ---- |
| Invalid commit (unknown type) rejected by hook |        |      |
| Invalid commit (subject full stop) rejected    |        |      |
| Invalid commit (header over 72) rejected       |        |      |
| Invalid PR title rejected by CI check          |        |      |
| Valid commit and title accepted                |        |      |
