# Claude tooling

Building plugins, agents, hooks and commands for Claude Code, and recommending automations.

Back to the [catalog](../README.md).

## Plugins

| Plugin                                  | Skills | Agents | Commands |
| --------------------------------------- | ------ | ------ | -------- |
| [claude-code-setup](#claude-code-setup) | 1      | 0      | 0        |
| [plugin-dev](#plugin-dev)               | 6      | 3      | 1        |

### claude-code-setup

Analyze codebases and recommend tailored Claude Code automations such as hooks, skills, MCP servers, and
subagents.

v1.0.0 · Anthropic · installed from: Plugin directory

Skills (1):

- `claude-code-setup:claude-automation-recommender`: Analyze a codebase and recommend Claude Code
  automations (hooks, subagents, skills, plugins, MCP servers).

### plugin-dev

Plugin development toolkit with skills for creating agents, commands, hooks, MCP integrations, and
comprehensive plugin structure guidance

v0.1.2 · Anthropic · installed from: Plugin directory

Skills (6):

- `plugin-dev:agent-development`: This skill should be used when the user asks to "create an agent", "add an
  agent", "write a subagent", "agent frontmatter", "when to use description", "agent examples"…
- `plugin-dev:command-development`: This skill should be used when the user asks to "create a slash
  command", "add a command", "write a custom command", "define command arguments", "use command…
- `plugin-dev:hook-development`: This skill should be used when the user asks to "create a hook", "add a
  PreToolUse/PostToolUse/Stop hook", "validate tool use", "implement prompt-based hooks", "use…
- `plugin-dev:mcp-integration`: This skill should be used when the user asks to "add MCP server", "integrate
  MCP", "configure MCP in plugin", "use .mcp.json", "set up Model Context Protocol", "connect…
- `plugin-dev:plugin-settings`: This skill should be used when the user asks about "plugin settings", "store
  plugin configuration", "user-configurable plugin", ".local.md files", "plugin state files"…
- `plugin-dev:plugin-structure`: This skill should be used when the user asks to "create a plugin",
  "scaffold a plugin", "understand plugin structure", "organize plugin components", "set up…

Agents (3):

- `agent-creator`: Use this agent when the user asks to \"create an agent\", \"generate an agent\", \"build
  a new agent\", \"make me an agent that...\", or describes agent functionality…
- `plugin-validator`: Use this agent when the user asks to \"validate my plugin\", \"check plugin
  structure\", \"verify plugin is correct\", \"validate plugin.json\", \"check plugin files\"…
- `skill-reviewer`: Use this agent when the user has created or modified a skill and needs quality review,
  asks to \"review my skill\", \"check skill quality\", \"improve skill…

Commands (1):

- `/create-plugin`: Guided end-to-end plugin creation workflow with component design, implementation, and
  validation
