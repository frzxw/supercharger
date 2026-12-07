# engineering-workflow

Engineering process skills: TDD, debugging, planning and review, git conventions, browser and web-app
testing, OWASP security review, API and OpenAPI design, CI/CD and deploy checklists, docs and ADRs, MCP
server building.

Install: `/plugin marketplace add frzxw/supercharger`, then `/plugin install engineering-workflow@supercharger`.

For ChatGPT and Codex, see the [marketplace setup](../../README.md#chatgpt-and-codex).

## Skills (29)

- `api-and-interface-design`: Guides stable API and interface design. Use when designing APIs, module
  boundaries, or any public interface.
- `brainstorming`: You MUST use this before any creative work - creating features, building components,
  adding functionality, modifying behavior, or planning anything…
- `browser-testing-with-devtools`: Tests in real browsers via Chrome DevTools MCP. Use when building or
  debugging anything that runs in a browser.
- `ci-cd-and-automation`: Automates CI/CD pipeline setup. Use when setting up or modifying build and
  deployment pipelines.
- `deploy-checklist`: Pre-deployment verification checklist. Use when about to ship a release, deploying a
  change with database migrations or feature flags, verifying CI…
- `diagnosing-superpowers`: Use when a superpowers session went wrong and your human partner wants to know
  why — repeated work, ignored plans, stumbles, poor results, a skill…
- `dispatching-parallel-agents`: Use when facing 2+ independent tasks that can be worked on without shared
  state or sequential dependencies
- `documentation-and-adrs`: Records decisions and documentation, and detects when documentation has drifted
  from the code it describes.
- `engineering-workflow-guide`: Start here for engineering work. Routes a request to the right
  engineering-workflow skill and sequences several skills into a workflow, from an…
- `executing-plans`: Use when executing an implementation plan in the current session as the implementer
  yourself — your human partner chose inline execution, or no…
- `find-docs`: Retrieves up-to-date documentation, API references, and code examples for any developer
  technology.
- `finishing-a-development-branch`: Use when implementation is complete, all tests pass, and you need to
  decide how to integrate the work
- `git-conventions`: Standardize how a repository records change: Conventional Commits messages, branch
  names, pull request titles and descriptions, merge and squash…
- `mcp-builder`: Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to
  interact with external services through well-designed tools.
- `owasp-security`: Reviews code for security vulnerabilities and guides secure implementation using OWASP
  Top 10:2025, ASVS 5.0, the OWASP Top 10 for LLM Applications…
- `playwright`: Everything Playwright in one skill — writing and debugging Playwright tests with
  @playwright/test (locators, assertions and auto-waiting, fixtures…
- `ponytail`: Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human
  understands in one read.
- `receiving-code-review`: Use when receiving code review feedback, before implementing suggestions,
  especially if feedback seems unclear or technically questionable - requires…
- `requesting-code-review`: Use when completing tasks, implementing major features, or before merging to
  verify work meets requirements
- `subagent-driven-development`: Use when executing implementation plans with independent tasks in the
  current session
- `system-design`: Design systems, services, and architectures. Trigger with "design a system for", "how
  should we architect", "system design for", "what's the right…
- `systematic-debugging`: Use when encountering any bug, test failure, or unexpected behavior, before
  proposing fixes
- `test-driven-development`: Use when implementing any feature or bugfix, before writing implementation code
- `using-git-worktrees`: Use when starting feature work that needs isolation from current workspace or
  before executing implementation plans - ensures an isolated workspace…
- `using-superpowers`: Use when starting any conversation - establishes how to find and use skills,
  requiring skill invocation before ANY response including clarifying…
- `verification-before-completion`: Use when about to claim work is complete, fixed, or passing, before
  committing or creating PRs - requires running verification commands and…
- `webapp-testing`: Toolkit for interacting with and testing local web applications using Playwright.
- `writing-openapi-specs`: Reference guide for OpenAPI specification best practices, naming conventions, and
  expressing complex REST API patterns like polymorphism, enums, file…
- `writing-plans`: Use when you have a spec or requirements for a multi-step task, before touching code

## Sources and licenses

Most skills here are adapted or copied from open-source projects. Each one is listed with its upstream
repository, commit and license in [THIRD_PARTY.md](THIRD_PARTY.md).
