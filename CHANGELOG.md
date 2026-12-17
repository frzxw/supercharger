# Changelog

All notable changes are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) per plugin.

## [0.3.1](https://github.com/frzxw/supercharger/compare/v0.3.0...v0.3.1) (2026-12-17)


### Bug Fixes

* **catalog:** list shipped skills from both marketplaces ([#31](https://github.com/frzxw/supercharger/issues/31)) ([61e4349](https://github.com/frzxw/supercharger/commit/61e43495d354cc0acf57a48d7f29a776077e45b2))

## [0.3.0](https://github.com/frzxw/supercharger/compare/v0.2.0...v0.3.0) (2026-12-07)


### Features

* **marketplace:** support ChatGPT and Codex ([#25](https://github.com/frzxw/supercharger/issues/25)) ([b9a4fa5](https://github.com/frzxw/supercharger/commit/b9a4fa5e3510e738074e9c4e05d5ac21fc7a671f))

## [0.2.0](https://github.com/frzxw/supercharger/compare/v0.1.0...v0.2.0) (2026-12-05)


### Features

* **3d-scenes:** add the 3d-scenes plugin ([1f43377](https://github.com/frzxw/supercharger/commit/1f43377a032baed4486c35cfac10af8c8674485f))
* **animation:** add the animation plugin ([ddbf826](https://github.com/frzxw/supercharger/commit/ddbf826cf745ab1d079f8375b0b92a171c84aded))
* **cinematography:** add the cinematography plugin ([c6fe4fc](https://github.com/frzxw/supercharger/commit/c6fe4fc48d7e257a8def5c483268d89a55c17435))
* **data-analysis:** add the data-analysis plugin ([56c1a64](https://github.com/frzxw/supercharger/commit/56c1a6473c710444b187da33b11a6cf5c7a20598))
* **editorial:** add the editorial plugin ([ec1a4c9](https://github.com/frzxw/supercharger/commit/ec1a4c994743069464c1ac7b2db6acacb87685f6))
* **engineering-workflow:** add the engineering-workflow plugin ([3e1dd96](https://github.com/frzxw/supercharger/commit/3e1dd962679e91d0ac3e137a2b257b488f1cc1a6))
* **infographics:** add the infographics plugin ([4371f4a](https://github.com/frzxw/supercharger/commit/4371f4a505ebedef3aa28b15414505c792ce036f))
* publish the marketplace and skills.sh grouping ([95c4e57](https://github.com/frzxw/supercharger/commit/95c4e579156bd3fc9af592e537acbb5fd2d7b16c))
* **research-and-writing:** add the research-and-writing plugin ([1881fe9](https://github.com/frzxw/supercharger/commit/1881fe960c8a56b348aef22397cbe9c7240c926e))
* **scriptwriting:** add the scriptwriting plugin ([45315b1](https://github.com/frzxw/supercharger/commit/45315b10c257b6e189e950722284329fe1ef02ea))
* **skill-authoring:** add the skill-authoring plugin ([5c47e97](https://github.com/frzxw/supercharger/commit/5c47e972860ede77966b1d4147ee1a0a16c16cc9))
* **sound-design:** add the sound-design plugin ([1a73b2d](https://github.com/frzxw/supercharger/commit/1a73b2d90f9017dd3f52f5aeeb08fb9ab3806c9c))
* **tools:** add the plugin generator, validator and evals schema ([118deeb](https://github.com/frzxw/supercharger/commit/118deebd395d94c780c5afc7fdc042bbb774b100))
* **ui-design:** add 52 interface skills, with CI and dependency fixes ([#18](https://github.com/frzxw/supercharger/issues/18)) ([9c62087](https://github.com/frzxw/supercharger/commit/9c620879494ccd90e54939163f731a12c8bb8488))
* **ui-design:** add the ui-design plugin ([5b4a9a4](https://github.com/frzxw/supercharger/commit/5b4a9a4d1cf7e2cef47f7c894ff0ade21c48665a))
* **visual-effects:** add the visual-effects plugin ([778f5d2](https://github.com/frzxw/supercharger/commit/778f5d2e1013d042d2c084386c5da58167e5968c))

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
