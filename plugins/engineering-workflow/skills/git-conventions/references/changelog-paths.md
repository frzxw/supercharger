# Changelog paths: git-cliff, release-please, hand-kept

A repo picks exactly one path at install time and records it in its
CM plan. All three produce the same contract: a Keep a Changelog file
whose entries trace to Conventional Commits headers, with SemVer
versions and ISO 8601 dates.

## The bump table (all paths)

| Highest change type since last release   | Bump       |
| ---------------------------------------- | ---------- |
| any BREAKING CHANGE or `!`               | major      |
| feat                                     | minor      |
| fix, perf, refactor, revert              | patch      |
| docs, style, test, build, ci, chore only | no release |

Pre-1.0 (0.y.z): breaking bumps minor, feat bumps patch. Both tools
encode this (git-cliff `[bump]` settings; release-please
`bump-minor-pre-major` and `bump-patch-for-minor-pre-major`).

## Type to changelog section (all paths)

| Type                          | Section                            | Visible        |
| ----------------------------- | ---------------------------------- | -------------- |
| feat                          | Added                              | yes            |
| fix                           | Fixed                              | yes            |
| perf, refactor                | Changed                            | yes            |
| revert                        | Removed or Fixed, by what it undid | yes            |
| docs                          | Documentation                      | by repo choice |
| style, test, build, ci, chore | none                               | no             |

A commit whose body mentions a security fix belongs in Security;
git-cliff's shipped parser checks the body for it, release-please
needs a manual move during release review.

## git-cliff (default)

One binary, no runtime; reads git history and renders from
`cliff.toml` commit parsers. Fits Rust and polyglot repos and repos
with no Node tooling. The maintainer controls exactly when generation
runs (usually at release time, with the audit checklist). Weakness:
no standing release PR, so the changelog is assembled at the end.

## release-please (alternative)

A GitHub Action keeps a release PR open, updating version files and
the changelog as conventional commits land; merging the PR tags and
publishes. Fits repos that live on GitHub and want the release to be
a reviewable artefact itself. Supports many ecosystems via
release-type and extra-files updaters (Cargo.toml included).
Weakness: GitHub-only, and one more bot whose PRs and labels the
title check must exempt.

## Hand-kept

The Unreleased section is edited in the same PR as the change.
Acceptable for small repos without release automation; the audit
checklist carries the full weight of correctness. Weakness: it
depends on every contributor remembering, which is what the rest of
this standard exists to avoid.

## Not chosen: semantic-release and conventional-changelog

semantic-release publishes on every merge to the trunk (no release
decision point, no auditable release artefact by default), which
conflicts with this standard's audit-before-tag step.
conventional-changelog is the library the others build on; using it
directly means maintaining the wrapper the tools already provide.
