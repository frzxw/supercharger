# Changelog

All notable changes are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) per plugin.

## [Unreleased]

### Added

- Plugin layout: 12 installable plugins under `plugins/`, one per field, with a marketplace manifest.
- Per-plugin `THIRD_PARTY.md` and upstream license texts for every vendored skill.
- Evals for every skill and a `<plugin>-guide` skill that routes work across a plugin.
- Catalog of the skills and plugins in use, grouped by field, with overlap decisions.
- Repository health files: license, contributing guide, code of conduct, security policy, issue and
  pull request templates, code owners, Dependabot, and validation CI.

### Changed

- Skills moved from the repository root into `plugins/<field>/skills/`.
