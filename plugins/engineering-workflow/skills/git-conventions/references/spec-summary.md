# Conventional Commits 1.0.0: essentials

Source: conventionalcommits.org, version 1.0.0 (CC BY 3.0). This is a
summary; the spec text governs.

## Structure

```text
<type>[optional scope][!]: <description>

[optional body]

[optional footers]
```

## Rules the spec itself states

- The type is a noun describing the change category. Only `feat` and
  `fix` are required by the spec; all other types are recommendations
  a project adopts (this standard adopts the config-conventional set).
- The scope is a noun in parentheses naming the section of the
  codebase touched. It is optional.
- `!` immediately before the colon marks a breaking change.
- The description follows the colon and a space. The body follows
  the description after one blank line and is free-form.
- A footer is one word (hyphens instead of spaces) followed by a
  colon and a value, or a hash reference, like git trailers:
  `Refs: #123`, `Reviewed-by: Name`.
- `BREAKING CHANGE` is the one footer token that must be uppercase,
  and it must appear as `BREAKING CHANGE: <description>`; the
  synonym token is `BREAKING-CHANGE`. A commit with `!` or the
  footer correlates with a major version bump.
- A revert is expressed with type `revert` and, by common practice
  around the spec, a `Refs:` footer listing the reverted SHAs; the
  spec leaves revert mechanics largely to tooling.

## Correlations the spec defines

- `feat` correlates with a minor SemVer bump.
- `fix` correlates with a patch bump.
- A breaking change, however marked, correlates with a major bump.

Everything else in the standard (header length 72, subject case,
scope enums, imperative mood as a rule) is house policy enforced by
commitlint, not spec text. `commitlint-rules.md` lists which is
which.
