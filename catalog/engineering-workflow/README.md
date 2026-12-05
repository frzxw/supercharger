# Engineering workflow

Feature development, code and PR review, testing strategy, incident response and other engineering routines.

Back to the [catalog](../README.md).

## Plugins

| Plugin | Skills | Agents | Commands |
| --- | --- | --- | --- |
| [engineering](#engineering) | 7 | 0 | 0 |
| [feature-dev](#feature-dev) | 0 | 3 | 1 |
| [mattpocock-skills](#mattpocock-skills) | 19 | 0 | 0 |
| [pr-review-toolkit](#pr-review-toolkit) | 0 | 6 | 1 |

### engineering

Streamline engineering workflows — standups, code review, architecture decisions, incident response, and
technical documentation. Works with your existing tools or standalone.

v1.2.0 · Anthropic · installed from: Plugin directory

Skills (7):

- `engineering:architecture`: Create or evaluate an architecture decision record (ADR). Use when choosing
  between technologies (e.g., Kafka vs SQS), documenting a design decision with trade-offs and…
- `engineering:deploy-checklist`: Pre-deployment verification checklist. Use when about to ship a release,
  deploying a change with database migrations or feature flags, verifying CI status and approvals…
- `engineering:documentation`: Write and maintain technical documentation. Trigger with "write docs for",
  "document this", "create a README", "write a runbook", "onboarding guide", or when the user…
- `engineering:incident-response`: Run an incident response workflow — triage, communicate, and write
  postmortem.
- `engineering:standup`: Generate a standup update from recent activity. Use when preparing for daily
  standup, summarizing yesterday's commits and PRs and ticket moves, formatting work into…
- `engineering:tech-debt`: Identify, categorize, and prioritize technical debt. Trigger with "tech debt",
  "technical debt audit", "what should we refactor", "code health", or when the user asks…
- `engineering:testing-strategy`: Design test strategies and test plans. Trigger with "how should we test",
  "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user…

MCP servers: `asana`, `atlassian`, `datadog`, `github`, `gmail`, `google calendar`, `linear`, `notion`,
`pagerduty`, `slack`

### feature-dev

Comprehensive feature development workflow with specialized agents for codebase exploration, architecture
design, and quality review

v1.0.1 · Anthropic · installed from: Plugin directory

Agents (3):

- `code-architect`: Designs feature architectures by analyzing existing codebase patterns and conventions,
  then providing comprehensive implementation blueprints with specific files to…
- `code-explorer`: Deeply analyzes existing codebase features by tracing execution paths, mapping
  architecture layers, understanding patterns and abstractions, and documenting dependencies…
- `code-reviewer`: Reviews code for bugs, logic errors, security vulnerabilities, code quality issues, and
  adherence to project conventions, using confidence-based filtering to report only…

Commands (1):

- `/feature-dev`: Guided feature development with codebase understanding and architecture focus

### mattpocock-skills

Matt Pocock's agent skills for real engineering: grilling, spec/ticket flows, TDD, code review, domain
modelling and more. Plug-and-play, not vibe coding.

v1.2.3 · Matt Pocock · [source](https://github.com/mattpocock/skills) · MIT · installed from: Plugin
directory

Skills (19):

- `mattpocock-skills:codebase-design`: Shared vocabulary for designing deep modules. Use when the user wants
  to design or improve a module's interface, find deepening opportunities, decide where a seam goes…
- `mattpocock-skills:domain-modeling`: Build and sharpen a project's domain model. Use when discussing
  codebase terminology, writing or editing a CONTEXT.md, or recording or editing an ADR.
- `mattpocock-skills:improve-codebase-architecture`: Scan a codebase for deepening opportunities, present
  them as a visual HTML report, then grill through whichever one you pick.
- `mattpocock-skills:prototype`: Build a throwaway prototype to answer a design question. Use when the user
  wants to sanity-check whether a state model or logic feels right, or explore what a UI should…
- `mattpocock-skills:research`: Investigate a question against high-trust primary sources and capture the
  findings as a Markdown file in the repo.
- `mattpocock-skills:resolving-merge-conflicts`: Use when you need to resolve an in-progress git
  merge/rebase conflict.
- `mattpocock-skills:to-spec`: Turn the current conversation into a spec and publish it to the project issue
  tracker: no interview, just synthesis of what you've already discussed.
- `mattpocock-skills:to-tickets`: Break a plan, spec, or the current conversation into a set of
  tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as…
- `mattpocock-skills:triage`: Move issues and external PRs through a state machine of triage roles,
  categorise, verify, grill if needed, and write agent-ready briefs.
- `mattpocock-skills:wayfinder`: Plan a huge chunk of work (more than one agent session can hold) as a
  shared map of decision tickets on your issue tracker, and resolve them one at a time until the way…
- `mattpocock-skills:wizard`: Generate an interactive bash wizard that walks a human through steps only they
  can perform.
- `mattpocock-skills:claude-handoff`: Hand the current conversation off to a fresh background agent that
  picks up the work immediately.
- `mattpocock-skills:retro`: Conduct a retrospective on a coding session.
- `mattpocock-skills:git-guardrails-claude-code`: Set up Claude Code hooks to block dangerous git commands
  (push, reset --hard, clean, branch -D, etc.) before they execute.
- `mattpocock-skills:setup-pre-commit`: Set up Husky pre-commit hooks with lint-staged (Prettier), type
  checking, and tests in the current repo.
- `mattpocock-skills:grilling`: Grill the user relentlessly about a plan, decision, or idea. Use when the
  user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
- `mattpocock-skills:handoff`: Compact the current conversation into a handoff document for another agent to
  pick up.
- `mattpocock-skills:to-questionnaire`: Turn a decision you can't fully answer into a questionnaire for
  someone else to fill in.
- `mattpocock-skills:writing-for-agents`: Writing documents for agents. Use when creating or editing skills,
  or modifying AGENTS.md or CLAUDE.md.

### pr-review-toolkit

Comprehensive PR review agents specializing in comments, tests, error handling, type design, code quality,
and code simplification

v1.0.1 · Anthropic · installed from: Plugin directory

Agents (6):

- `code-reviewer`: Use this agent when you need to review code for adherence to project guidelines, style
  guides, and best practices.
- `code-simplifier`: Use this agent when code has been written or modified and needs to be simplified for
  clarity, consistency, and maintainability while preserving all functionality.
- `comment-analyzer`: Use this agent when you need to analyze code comments for accuracy, completeness, and
  long-term maintainability.
- `pr-test-analyzer`: Use this agent when you need to review a pull request for test coverage quality and
  completeness.
- `silent-failure-hunter`: Use this agent when reviewing code changes in a pull request to identify silent
  failures, inadequate error handling, and inappropriate fallback behavior.
- `type-design-analyzer`: Use this agent when you need expert analysis of type design in your codebase.

Commands (1):

- `/review-pr`: Comprehensive PR review using specialized agents
