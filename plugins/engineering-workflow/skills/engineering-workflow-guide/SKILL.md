---
name: engineering-workflow-guide
description: >-
  Start here for engineering work. Routes a request to the right engineering-workflow skill and sequences several skills into a workflow, from an approved idea through a plan, test-first coding, debugging, review, git conventions, browser and web-app tests, security review, API design, CI/CD and deploys, docs and ADRs, MCP servers and library docs. Use when the user asks which skill to use, says "where do I start", "plan and build this feature", "fix this bug end to end", "ship this branch", or "set up commit standards", "review this for OWASP issues", "design this API", "set up CI", "build an MCP server", or needs a sequence across several engineering steps.
---

# Engineering workflow guide

This plugin is a set of process skills. Route the request with the table,
then run the workflow it points to. Each skill's own text is the
authority; this guide only sequences them.

## Pick the skill

| Situation                                                                 | Skill                          | Why                                                                              |
| ------------------------------------------------------------------------- | ------------------------------ | -------------------------------------------------------------------------------- |
| New feature, component, or behavior change that is not fully specified    | brainstorming                  | Finds what the user wants and why, then gates building on an approved design doc |
| Approved spec or requirements for a multi-step task                       | writing-plans                  | Writes a plan an engineer can execute without guessing your decisions            |
| Plan ready, tasks mostly independent, user chose subagents                | subagent-driven-development    | Fresh implementer and reviewer per task, with a ledger that survives compaction  |
| Plan ready and user chose inline execution, or no subagent tool exists    | executing-plans                | One context runs the plan, TDD gates each task, one final whole-branch review    |
| Work needs isolation from the current checkout                            | using-git-worktrees            | Detects existing isolation first, then native tools before the git fallback      |
| Writing any feature or bugfix code                                        | test-driven-development        | Red, green, refactor; no production code without a test that failed first        |
| Any bug, test failure, or unexpected behavior                             | systematic-debugging           | Root cause before any fix; after three failed fixes, question the architecture   |
| Two or more independent failures in separate areas                        | dispatching-parallel-agents    | One agent per independent domain, all dispatched in one response                 |
| About to claim work is done, fixed, or passing                            | verification-before-completion | Run the command fresh and read the full output before any success claim          |
| Implementation complete and tests green, deciding how to integrate        | finishing-a-development-branch | Offers merge, pull request, or keep; discards only on an explicit request        |
| Finished work needs a review                                              | requesting-code-review         | Dispatches a reviewer with base and head SHAs, requirements, and a diff file     |
| Review feedback to act on                                                 | receiving-code-review          | Verifies each item against the codebase before implementing it                   |
| A superpowers session went wrong and the user wants to know why           | diagnosing-superpowers         | Reads transcripts and reports findings with path and line citations              |
| Starting any conversation where a skill may apply                         | using-superpowers              | Requires checking for and invoking relevant skills before responding             |
| Writing or naming commits, branches, PR titles, changelogs, or versions   | git-conventions                | One repository standard, enforced by commitlint, git hooks, and CI               |
| Driving a live browser, or writing, fixing, or debugging Playwright tests | playwright                     | CLI mode for a live page, library mode for test files                            |
| Current API details, signatures, or config for a named library            | find-docs                      | Resolves a library ID with Context7, then queries current docs before answering  |
| Designing a system, service, or architecture                              | system-design                  | Requirements, high-level design, deep dive, scale, and explicit trade-offs       |
| Keeping a code change to the smallest complete form                       | ponytail                       | Reuses existing code, avoids new abstractions, and names what it skipped         |
| Code that handles input, auth, secrets, or data, or a security review     | owasp-security                 | Reviews against OWASP Top 10:2025, ASVS 5.0, and the LLM and agentic Top 10s     |
| Testing or debugging a local web app with Playwright                      | webapp-testing                 | Checks frontend behavior, captures screenshots, and reads browser logs           |
| Debugging a page in a live browser through Chrome DevTools                | browser-testing-with-devtools  | Inspects DOM, console, network and performance instead of guessing               |
| Designing a module boundary, REST or GraphQL API, or public interface     | api-and-interface-design       | Contract first, stable shapes, explicit errors, and versioning rules             |
| Writing or fixing an OpenAPI document                                     | writing-openapi-specs          | Naming conventions and patterns such as polymorphism, enums, uploads, and SSE    |
| Setting up or changing a CI/CD pipeline                                   | ci-cd-and-automation           | Quality gates in order, fast feedback, and safe deploy automation                |
| About to deploy or release                                                | deploy-checklist               | Pre-deploy checks, rollback plan, and post-deploy verification                   |
| Writing docs, a README, or an architecture decision record                | documentation-and-adrs         | Records why a decision was made, not only what the code does                     |
| Building an MCP server for an external API or service                     | mcp-builder                    | Research, tool design, implementation, and evaluation of the server              |

## Workflows

### 1. Feature from idea to merged change

1. brainstorming. Input: the request. Output: an approved design doc, short for a small change, full for a project. Nothing is built before approval.
2. writing-plans. Input: the approved spec. Output: a plan at `docs/superpowers/plans/YYYY-MM-DD-<feature>.md`, then a choice of subagent-driven or inline execution.
3. using-git-worktrees. Input: the plan. Output: an isolated workspace with a clean baseline test run. Never start on main without consent.
4. subagent-driven-development or executing-plans, as the user chose. Input: the plan and workspace. Output: one commit per task, plus a ledger file. Each task runs through test-driven-development.
5. Review. subagent-driven-development runs the per-task and final reviews itself. With executing-plans, request one whole-branch review through requesting-code-review. Feedback goes through receiving-code-review before any change.
6. verification-before-completion. Input: the finished branch. Output: fresh test output showing zero failures.
7. finishing-a-development-branch. Input: the green branch. Output: a merge, a pull request, or a kept branch, as the user picks.

### 2. Bug or failing test

1. systematic-debugging, phases 1 to 3. Input: the error, reproduction steps, and recent changes. Output: one written hypothesis and a root cause.
2. test-driven-development. Input: the root cause. Output: a regression test that fails for the expected reason.
3. systematic-debugging, phase 4. Input: the failing test. Output: one fix at the source, one change at a time.
4. verification-before-completion. Input: the original symptom and the full suite. Output: command output showing the symptom gone and no other failures.

If the failures sit in separate subsystems, insert dispatching-parallel-agents after step 1, one agent per area, then run the full suite once all fixes land.

### 3. Ship a finished branch

1. git-conventions. Input: the commits and the diff. Output: headers in type(scope) form, a branch named type/slug, and a PR title that is a valid header.
2. verification-before-completion. Input: the branch. Output: the test result the PR description will cite.
3. finishing-a-development-branch, option 2. Input: the branch and the PR template from git-conventions. Output: a pull request URL reported to the user.

### 4. New browser-tested feature

1. find-docs. Input: the library names involved. Output: current API details, checked against the docs rather than memory.
2. test-driven-development. Input: the behavior to add. Output: a failing test, watched failing.
3. playwright, library mode. Input: the failing test. Output: a passing test file, proven with `npx playwright test --reporter=list` and `--repeat-each=5` for critical tests.

### 5. API or service change ready to ship

1. api-and-interface-design. Input: the requirement. Output: the contract, written before the code; writing-openapi-specs records it when the API is HTTP.
2. test-driven-development, then owasp-security on the changed input, auth and data paths. Output: passing tests and a security pass with findings fixed.
3. documentation-and-adrs. Input: the decisions made. Output: an ADR for any choice a later reader would question.
4. ci-cd-and-automation and deploy-checklist. Input: the green branch. Output: the pipeline gates passed and a deploy with a rollback plan.

## Pro habits

1. Find out what the user wants and why before building (brainstorming: "finding out what they actually want, and why, before anything gets built").
2. Check current docs before writing against an API (find-docs: do not rely on training data for signatures or configuration).
3. Watch every new test fail before the code exists (test-driven-development: "If you didn't watch the test fail, you don't know if it tests the right thing").
4. Find the root cause before changing code, and fix it once at the source (systematic-debugging: "Symptom fixes are failure").
5. Ship the smallest complete change, and grep every caller before fixing shared code (ponytail).
6. Show command output before claiming success (verification-before-completion: "Evidence before claims, always").
7. Keep a ledger for multi-task plans, because conversation memory does not survive compaction (subagent-driven-development).
8. Hand reviewers a diff file and the BASE SHA recorded before dispatch, never HEAD~1 (subagent-driven-development).
9. Verify each review comment against the code before acting on it (receiving-code-review: "Verify before implementing").
10. Keep one logical change per commit, with headers of 72 characters or fewer (git-conventions).

## Amateur tells

1. Production code written before its test. Fix: delete it and start from a failing test (test-driven-development).
2. "Quick fix for now, investigate later." Fix: return to phase 1 of systematic-debugging, since that phrase is on its red-flag list.
3. Implementing on main without asking. Fix: create a worktree first (using-git-worktrees), since implementation on main needs explicit consent.
4. Calling a single passing test file "green". Fix: run the project's full test command (test-driven-development).
5. Fixed sleeps and CSS selectors by default in Playwright. Fix: web-first assertions and getByRole or getByTestId (playwright).
6. Commit headers such as "chore: update stuff". Fix: a specific imperative description that a changelog reader could key on (git-conventions).
7. Agreeing with every review comment. Fix: check each item first, then reply with the fix or a reasoned pushback (receiving-code-review).
8. Forcing removal or a force-push after a refusal. Fix: ask the user, since refused removal means uncommitted files exist (finishing-a-development-branch).

## When not to use this plugin

- Visual design, marketing copy, and media production are outside it; these skills cover how engineering work is planned, built, reviewed, and recorded.
- A fully specified one-line change: do it and say what was changed, as brainstorming's quick-task rule says, without a plan or design doc.
- Writing new skills is a separate job; the skill-creator skill in the skill-authoring plugin covers it.
