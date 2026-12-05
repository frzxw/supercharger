---
name: composition-plan
description: This skill should be used when the user asks to "compose a frame", "set up a grid", "plan shot composition", "place the focal point", "decide where elements enter and exit", "add a parallax/camera move", "adapt a layout for 16:9 / 9:16 / 1:1", or "keep content inside safe areas". Covers grids, safe areas, focal hierarchy, and 2D/3D camera framing.
version: "0.1.0"
---

# Shot Composition

Stage the frame and move the camera: grid systems, safe areas, focal hierarchy, negative space, parallax layering, and how layout guides the eye over time. Produces composition notes, layer structure (bg/mid/fg), and concrete camera-move plans with numbers.

## When to use

- Defining a frame's layout, focal point, and negative space.
- Planning element enter/exit directions and motion paths.
- Designing camera push/pull, pan, follow, and parallax moves.
- Adapting one composition across 16:9, 9:16, and 1:1 with safe areas.

## Decision tree

```
What are you staging?
├─ A static frame's layout
│   └─ set grid → place ONE focal point on a thirds power point
│      → rank hierarchy (size>contrast>color>position) → reserve negative space
├─ Where things enter / leave
│   └─ follow reading direction; nearest edge; ease-out in, ease-in out
│      (new content → from right/below; back/undo → reverse it)
├─ A sense of depth / a camera move
│   └─ split into bg/mid/fg layers (the three motion layers)
│      → ONE camera move per beat (push | pan | follow | parallax), ease-in-out
└─ One comp across aspects (16:9 / 9:16 / 1:1)
    └─ master in 16:9, focal in the center band → RESTACK (don't crop) for 9:16
       → keep critical content inside title-safe margins
```

**Cross-reference — apply the shared frameworks.** This skill is the spatial half of `animation-principles`. Apply them explicitly:

- **1/3 Rule** (`animation-principles`) has two forms and this skill uses both _spatially_: (a) _Composition thirds_ — place the focal point on a rule-of-thirds power point (33%/67%); (b) _Distance_ — no element travels more than ~1/3 of the frame without an intermediate keyframe or a scale/opacity change, so entrances stay readable.
- **Three motion layers** (`animation-principles`: Primary / Secondary / Ambient) map directly onto depth: **foreground = Primary** (the move the eye follows), **midground = Secondary** (the subject + supporting reactions), **background = Ambient** (slow, low-contrast life). Parallax speed scales with that role.
- Settle the **Three Pillars** (Emotional intent / Visual narrative / Motion craft) and the chosen **Motion Personality** (`motion-art-direction`) _before_ numbering a camera move — premium wants slow long pushes, energetic wants whip-pans.

## Core workflow

### Theory lives in single-purpose skills

The grid, thirds, depth layers, camera moves, entry direction and safe areas are covered once, in their own skills. Load only what the frame needs:

- `focal-point-thirds`: grid, thirds, hierarchy, negative space
- `depth-layers`: background, midground, foreground, parallax speeds
- `camera-movement`: push, pull, pan, follow, one move per shot
- `enter-exit-direction`: what entry and exit direction mean
- `safe-areas`: title-safe margins per aspect ratio

## Worked examples

### GOOD — product hero, 16:9 → 9:16

> **Brief**: app launch hero, Premium personality, must work as a web hero and a Reel.
>
> - **Grid**: 1920×1080, margin 100, gutter 24, 12 cols. Phone mockup spans cols 7–11 (right power-column).
> - **Focal**: phone screen on the right thirds intersection (1280, 360) — not centered. One focal point; the headline (cols 1–5) is secondary, lower contrast.
> - **Depth (three motion layers)**: bg = soft gradient drift, 0.2x, Ambient. mid = phone mockup, 0.6x, Secondary stage. fg = one out-of-focus UI chip drifting past, 1.2x + 3px blur, reads as Primary depth cue.
> - **Camera**: single push-in, scale 1.0→1.10 over 1600ms ease-in-out, origin on the phone screen — matches Premium (slow, no overshoot). No pan added.
> - **9:16 adapt**: restack — headline moves _above_ the phone, phone pulled up to the upper-middle to clear the bottom 19% CTA/nav zone, type +20%. Focal survives the crop because it started in the center band.
>
> Why it works: one focal point, depth roles assigned, one camera move, safe-area-aware reflow instead of a blind crop.

### ANTI-PATTERN — the "everything centered, everything moving" frame

> - Phone mockup dead-center, headline centered above, logo centered below → three elements fighting on the same axis, no hierarchy, no power point.
> - All three layers slide left at the same 1.0x speed → no parallax, no depth, reads as "the whole template moved" (violates the **1/3 Rule / distance**: a full-width slide with no intermediate keyframe).
> - Camera does push + pan + slight rotate at once → chaotic, no single intent.
> - 9:16 made by cropping the 16:9 sides → headline and logo clipped, phone too low behind the nav bar.
>
> Fix: pick one focal power point, assign each layer a depth role + distinct parallax speed, one camera move, and restack for vertical instead of cropping.

## Common mistakes

| Symptom                                 | Why                                                | Fix                                                                                            |
| --------------------------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Frame feels flat / "the template moved" | all layers move at one speed; no depth roles       | assign bg/mid/fg the Ambient/Secondary/Primary roles + 0.2/0.6/1.2x parallax                   |
| Eye doesn't know where to look          | 2+ elements at equal size/contrast, all centered   | one focal point on a thirds power point; rank size>contrast>color>position                     |
| Camera move reads as chaotic            | push + pan + rotate combined                       | one move per beat; pick the one that serves the intent                                         |
| Content clipped on phones               | designed for 16:9, cropped to 9:16                 | restack vertically; keep critical content in title-safe margins (top 13% / bottom 19% on 9:16) |
| Entrance reads as "slide", not "event"  | element travels >1/3 of frame in one unbroken move | break with an intermediate keyframe or pair travel with scale/opacity (1/3 Rule, distance)     |
| Looks cheap / cramped                   | frame filled edge to edge                          | reserve negative space around the focal point; it's an active element                          |
| Motion fights the story                 | numbers chosen before intent                       | settle Three Pillars + Motion Personality first, then number the move                          |

## Deliverable — a composition plan

A good composition plan is handed to an implementation skill (`gsap-web`, `remotion-video`, `after-effects`) and contains:

- **Frame spec**: aspect(s), resolution, fps, grid (cols / margin / gutter), baseline unit.
- **Focal point**: coordinates (px or %) on a thirds power point + the hierarchy ranking of every element.
- **Layer map**: each element assigned bg/mid/fg → Ambient/Secondary/Primary, with parallax speed.
- **Enter/exit**: per element — edge, direction, easing family, and whether travel exceeds 1/3 (and how it's broken).
- **Camera move**: the single move, its property + from→to values, duration, easing, transform-origin.
- **Safe areas**: title-safe margins per target aspect + the restack plan for vertical.
- **Cross-refs**: which Motion Personality and which Pillars decisions drive the timing.

### Before you finish — checklist

- [ ] Exactly one primary focal point, on a thirds power point (or deliberate symmetry).
- [ ] Hierarchy ranked (size > contrast > color > position); secondaries don't compete.
- [ ] Negative space reserved around the focal point.
- [ ] Every element assigned a depth layer (bg/mid/fg = Ambient/Secondary/Primary) with a parallax speed.
- [ ] One camera move, not stacked; eased (not linear unless a loop); 800–2000ms for hero moves.
- [ ] Entrances/exits use nearest edge, follow reading direction, ease-out in / ease-in out.
- [ ] No element travels >1/3 of frame without an intermediate keyframe or scale/opacity change.
- [ ] Critical content inside title-safe margins for every target aspect; vertical is restacked, not cropped.
- [ ] Motion Personality + Three Pillars settled before any number was chosen.

## Quick reference

| Need            | Default                                            |
| --------------- | -------------------------------------------------- |
| Grid            | 12 columns, 8px baseline, multiples of 8 spacing   |
| Focal placement | rule-of-thirds power point, not dead center        |
| Hierarchy order | size > contrast > color > position                 |
| Depth layers    | bg / mid / fg, parallax 0.2x / 0.6x / 1.2x         |
| Camera          | one move at a time, ease-in-out, 800-2000ms        |
| Enter / exit    | follow reading direction; ease-out in, ease-in out |
| 9:16 safe       | top 12%, bottom 18%, sides 6%                      |

## Reference files

- `references/camera-and-grids.md` — grid math with worked numbers, full safe-area percentage tables per aspect, parallax layering code (CSS scroll + JS pointer + Three.js), and named camera-move recipes (push-in, whip-pan, orbit, dolly-zoom) with keyframe values.
