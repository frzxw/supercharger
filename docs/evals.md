# Evals

Every skill ships evals so a change can be tested instead of argued about.

## Location

- Owned skill: `plugins/<plugin>/skills/<skill>/evals/evals.json`
- Vendored skill: `plugins/<plugin>/evals/<skill>.json`

## Schema

```json
{
  "skill_name": "frontmatter-name",
  "evals": [
    {
      "id": 1,
      "prompt": "What the user types.",
      "expected_output": "One or two sentences describing a good result.",
      "files": [],
      "expectations": ["A checkable statement.", "Another one."]
    }
  ]
}
```

## What to write

Three evals per skill:

1. A typical request with concrete context.
2. A messier one: missing information, conflicting constraints, or an edge case.
3. A near miss that sounds related but should not trigger this skill. Its expectations say what the
   output must not do and what it should do instead.

Each expectation must be checkable by reading the output and must name something the skill prescribes.
"Output is good" is not an expectation.

## Running them

Use skill-creator (`plugins/skill-authoring`). It runs each prompt with and without the skill and grades
the output against the expectations.
