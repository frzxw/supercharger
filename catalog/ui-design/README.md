# UI and UX design

Anti-slop frontend design, UX writing, accessibility, design handoff and research, and motion for
interfaces.

Back to the [catalog](../README.md).

## Plugins

| Plugin | Skills | Agents | Commands |
| --- | --- | --- | --- |
| [design](#design) | 3 | 0 | 0 |
| [design-engineering](#design-engineering) | 18 | 0 | 0 |
| [impeccable](#impeccable) | 1 | 5 | 0 |
| [ui-ux-pro-max](#ui-ux-pro-max) | 1 | 0 | 0 |
| [ux-system-principles](#ux-system-principles) | 8 | 0 | 0 |
| [web-design-guidelines](#web-design-guidelines) | 1 | 0 | 0 |

### design

Accelerate design workflows — critique, design system management, UX writing, accessibility audits, research
synthesis, and dev handoff. From exploration to pixel-perfect specs.

v1.2.0 · Anthropic · installed from: Plugin directory

Skills (3):

- `design:design-handoff`: Generate developer handoff specs from a design. Use when a design is ready for
  engineering and needs a spec sheet covering layout, design tokens, component props…
- `design:research-synthesis`: Synthesize user research into themes, insights, and recommendations.
- `design:user-research`: Plan, conduct, and synthesize user research. Trigger with "user research plan",
  "interview guide", "usability test", "survey design", "research questions", or when the…

MCP servers: `asana`, `atlassian`, `figma`, `gmail`, `google calendar`, `intercom`, `linear`, `notion`,
`slack`

### design-engineering

Skills for designers and engineers to build better user interfaces: animation, motion, gestures, polish, and
design review. Based on Emil Kowalski's skills.

v0.1.0 · Emil Kowalski · [source](https://github.com/emilkowalski/skills) · MIT · installed from: Local
upload

Skills (18):

- `design-engineering:animate-expo`: Build animations in React Native and Expo, making the decisions in the
  order that determines whether they feel right — should it animate, which thread it runs on, which…
- `design-engineering:animate`: Build an animation from scratch, making the decisions in the order that
  determines whether it feels right — should it animate at all, what purpose, which tool, which…
- `design-engineering:animation-performance`: Keep web animations inside the frame budget — animate
  composite-only properties, keep motion off the main thread when the page is busy, and find the cause when
  an…
- `design-engineering:animation-vocabulary`: Reverse-lookup glossary that turns a vague description of a web
  animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in
- `design-engineering:apple-design`: Apple's approach to interface design and fluid, physical motion,
  translated for the web.
- `design-engineering:break-ui`: Try to break a piece of UI by feeding it worst-case data — long names,
  unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels…
- `design-engineering:choreograph`: Coordinate several elements that animate together — decide what moves,
  in what order, how much they overlap, and what stays still — so a group reads as one intentional…
- `design-engineering:emil-design-eng`: Emil Kowalski's design-engineering philosophy for UI polish,
  component design, animation decisions, and the invisible details that make software feel great.
- `design-engineering:find-animation-opportunities`: Search a codebase or UI for places that don't animate
  but should, and reject everything that shouldn't. Read-only
- `design-engineering:gestures`: Build drag, swipe, and sheet interactions that track the finger 1:1 and
  stay interruptible.
- `design-engineering:improve-animations`: Survey a codebase's animation and motion code as a senior motion
  advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or…
- `design-engineering:learn-taste`: Turn a session's design corrections into rules, with their why, in
  DESIGN.md, a project skill, or a lint check.
- `design-engineering:mobile-native`: Make a web app feel native on a phone — the small CSS and meta-tag
  fixes that separate "a website in a browser" from something that feels installed.
- `design-engineering:pick-ui-library`: Pick the library for a frontend task from a curated list —
  primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization, drag and drop, state…
- `design-engineering:prototype`: Build multiple genuinely different versions of a UI piece you describe,
  rendered behind a visual picker so you can flip through them live and promote the one that feels…
- `design-engineering:remove-animations`: Find the animations an interface doesn't need and remove them —
  motion on keyboard actions, high-frequency surfaces, functional data, and decoration with no purpose —…
- `design-engineering:review-animations`: Reviews animation and motion code against a high craft bar derived
  from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned.
- `design-engineering:write-swift`: How to write modern Swift well — modeling with value types, Swift 6
  data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task…

### impeccable

Design fluency for frontend development. 1 skill with 24 commands (/impeccable polish, /impeccable audit,
/impeccable critique, etc.) and curated anti-pattern detection.

v4.12.0 · Paul Bakaus · [source](https://github.com/pbakaus/impeccable) · installed from: Local upload

Skills (1):

- `impeccable:impeccable`: Use to design, redesign, critique, audit, polish or animate a frontend: websites,
  landing pages, dashboards, app UI, components, native iOS/Android screens, or a design…

Agents (5):

- `impeccable-asset-producer`: Produces clean reusable raster assets from approved Impeccable mock
  references without redesigning the direction.
- `impeccable-documenter`: Records DESIGN.md and its sidecar from a finished Impeccable build, deriving the
  design system from the shipped artifact rather than from intentions.
- `impeccable-finish-reviewer`: Reviews a finished Impeccable build against its direction contract, the
  approved comp, and the chosen world's quality bar, returning an ordered list of material fixes.
- `impeccable-manual-edit-applier`: Applies leased Impeccable live manual copy-edit batches to source and
  returns canonical Apply results.
- `impeccable-motion-reviewer`: Reviews captured Impeccable motion for continuity, timing, craft, and
  reduced-motion behavior, returning evidence-cited material fixes.

Hook events: `PostToolUse`, `SessionStart`, `Stop`

### ui-ux-pro-max

UI/UX design intelligence for web, mobile and desktop, with searchable style, palette and font data
(nextlevelbuilder/ui-ux-pro-max-skill).

v0.1.0 · Personal clone · installed from: Local upload

Skills (1):

- `ui-ux-pro-max:ui-ux-pro-max`: UI/UX design intelligence for web, mobile, and desktop. This skill should
  be used when designing, building, reviewing, or fixing interfaces, including pages, components…

### ux-system-principles

Vendor-neutral UX principles as skills: writing for users, messages and global audiences, inclusive content,
accessibility, visual foundations, and component usage.

v0.2.0 · installed from: Local upload

Skills (8):

- `ux-system-principles:accessibility-first`: This skill should be used when the user asks to "make a design
  accessible", "write VoiceOver or TalkBack labels", "annotate a screen for screen readers", "check
  contrast…
- `ux-system-principles:component-usage`: This skill should be used when the user asks how to use a UI
  component, such as "button", "button group", "link", "tile or card selection", "check", "radio", "menu"…
- `ux-system-principles:inclusive-content`: This skill should be used when the user asks to "check copy for
  inclusive language", "write alt text", "review for bias or exclusion", "audit product inclusion", or…
- `ux-system-principles:visual-foundations`: This skill should be used when the user asks for spacing,
  corner radius, elevation, shadows, translucent surfaces, typography scale, layout grid, motion timing,
  easing…
- `ux-system-principles:writing-for-global-audiences`: This skill should be used when the user asks to
  "write copy for localization", "make strings translatable", "plan for text expansion", "write translator
  notes", or…
- `ux-system-principles:writing-for-messages`: This skill should be used when the user asks to "write an
  error message", "write a validation message", "write a dialog, toast or snackbar", "write map labels or…
- `ux-system-principles:writing-for-users`: This skill should be used when the user asks to "write UI copy",
  "review product copy", "set the tone", "write a headline, CTA or notification", "apologize or thank…
- `ux-system-principles:writing-style`: This skill should be used when the user asks to "format a date,
  time, number, price or distance in UI", "fix capitalization or punctuation", "abbreviate", "use…

### web-design-guidelines

Review UI code against Vercel's Web Interface Guidelines (vercel-labs/agent-skills).

v0.1.0 · Personal clone · installed from: Local upload

Skills (1):

- `web-design-guidelines:web-design-guidelines`: Review UI code for Web Interface Guidelines compliance. Use
  when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site
  against…
