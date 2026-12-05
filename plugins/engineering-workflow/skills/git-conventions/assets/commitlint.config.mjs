// commitlint config for the git-conventions standard.
// Extends config-conventional; house overrides are marked as such.
// Requires: @commitlint/cli and @commitlint/config-conventional.
export default {
  extends: ["@commitlint/config-conventional"],
  rules: {
    // House override: config-conventional allows 100; the standard
    // tightens the header to 72 so it survives log and list views.
    "header-max-length": [2, "always", 72],
    "type-enum": [
      2,
      "always",
      ["feat", "fix", "docs", "style", "refactor", "perf", "test", "build", "ci", "chore", "revert"],
    ],
    // Scope is optional (scope-empty stays off) but validated when
    // present. Replace the enum with the repo's component list from
    // its CM plan; an empty enum disables the check until then.
    "scope-case": [2, "always", "lower-case"],
    // "scope-enum": [2, "always", ["auth", "api", "docs"]],
    "subject-case": [2, "never", ["sentence-case", "start-case", "pascal-case", "upper-case"]],
    "subject-full-stop": [2, "never", "."],
    "body-leading-blank": [2, "always"],
    "footer-leading-blank": [2, "always"],
  },
};
