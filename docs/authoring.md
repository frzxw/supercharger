# Writing a skill

Start from [template/SKILL.md](../template/SKILL.md). The rules below come from the
[Agent Skills specification](https://agentskills.io/specification) and from skill-creator.

## Frontmatter

| Field           | Rule                                                                                        |
| --------------- | ------------------------------------------------------------------------------------------- |
| `name`          | Required. Lowercase letters, digits and hyphens, at most 64 characters. Same as the folder. |
| `description`   | Required. At most 1024 characters. Says what the skill does and when to use it.             |
| `license`       | Optional. SPDX id, or a pointer to a bundled license file.                                  |
| `compatibility` | Optional. At most 500 characters. Only when the skill needs a specific environment.         |
| `metadata`      | Optional. String keys to string values.                                                     |
| `allowed-tools` | Optional and experimental. Space-separated list of pre-approved tools.                      |

## Description

The description is the only text an agent sees before it decides to load the skill, so it carries the
triggering. Write it in the third person, name the job, and include the phrases a person would say:
"Use when the user asks to ...". A description that only restates the title never fires.

## Body

- Keep `SKILL.md` under 500 lines. Move detail to `references/` and say when to load each file.
- Prefer a checkable rule ("hold the hook under 3 seconds") over advice ("keep it short").
- Put deterministic work in `scripts/` and have the skill call them.
- No README, CHANGELOG or install notes inside a skill folder.

## Checks

```bash
npm run validate
npm run check
```

The validator reads every plugin manifest, every `SKILL.md` and every evals file.
