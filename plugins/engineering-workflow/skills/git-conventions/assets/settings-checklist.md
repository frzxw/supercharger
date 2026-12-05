# GitHub settings checklist

Apply in the repository Settings UI at install time. These settings
are part of the standard: without them, validated titles and
descriptions still land in a shape the standard forbids.

## General: Pull Requests

- [ ] Allow squash merging: on.
- [ ] Allow merge commits: off (unless the CM plan records a merge
      type addition and uses merge commits deliberately).
- [ ] Allow rebase merging: off.
- [ ] Default commit message for squash: "Pull request title" (and,
      if the repo wants the description as body, "Pull request title
      and description").
- [ ] Automatically delete head branches: on.
- [ ] Allow auto-merge: optional; if on, the required checks below
      still gate it.

## Branch protection: trunk

- [ ] Require a pull request before merging, with at least 1
      approval and dismissal of stale approvals on new pushes.
- [ ] Require status checks to pass: the PR title check, the
      commit-range commitlint job, and the repo's build and tests.
- [ ] Require branches to be up to date before merging.
- [ ] Require linear history (pairs with squash-only merging).
- [ ] Block force pushes and deletions; include administrators.

## Actions

- [ ] Workflow permissions: read-and-write only where a workflow
      needs it (release-please); read-only elsewhere.
- [ ] The PR title workflow runs on `pull_request_target` with
      read-only pull-request permissions (see the asset file).

## Bots

- [ ] Dependabot configured with commit-message prefix `build` and
      prefix-development `build`, scope `deps`, so its commits parse
      as `build(deps)` and group in the changelog as configured.
- [ ] Bot labels (dependencies, autorelease) listed in the title
      check's ignoreLabels.
