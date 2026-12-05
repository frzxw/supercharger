# commitlint: config-conventional rules and house overrides

`@commitlint/config-conventional` (MIT) is the de-facto rule encoding
of Conventional Commits. Its defaults, and where this standard
tightens them:

| Rule                   | config-conventional                                                              | This standard                        |
| ---------------------- | -------------------------------------------------------------------------------- | ------------------------------------ |
| type-enum              | 11 types: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert | same; additions only via the CM plan |
| header-max-length      | 100                                                                              | 72                                   |
| header-min-length      | none                                                                             | none                                 |
| type-case              | lower-case                                                                       | same                                 |
| type-empty             | never empty                                                                      | same                                 |
| scope-case             | lower-case                                                                       | same, plus scope-enum per repo       |
| scope-empty            | allowed (scope optional)                                                         | same; raise per repo if wanted       |
| subject-case           | never sentence-case, start-case, pascal-case, upper-case                         | same                                 |
| subject-full-stop      | never `.`                                                                        | same                                 |
| subject-empty          | never empty                                                                      | same                                 |
| body-leading-blank     | warning                                                                          | error                                |
| body-max-line-length   | 100                                                                              | 100 (from the preset)                |
| footer-leading-blank   | warning                                                                          | error                                |
| footer-max-line-length | 100                                                                              | 100 (from the preset)                |

Levels in commitlint configs: 0 off, 1 warning, 2 error. The standard
runs its rules at error level in the shipped config; warnings are how
non-conformance becomes invisible in CI logs.

Not covered by commitlint, by design: imperative mood, description
quality ("update stuff" passes every rule), and atomicity. Those are
review concerns; the PR template's checklist names them so a reviewer
checks what a linter cannot.
