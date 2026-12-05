---
name: animation-guide
description: Start-here router for the animation plugin. Picks the right animation skill for a situation, sequences several skills into a workflow, and says what each step needs and hands on. Use when the user asks which animation skill to use, says "help me animate" or "how do I animate", asks how to make a character, title or UI motion feel weighty or alive, or asks how to cast a consistent AI character.
---

# Animation guide

Start here when a request involves motion, timing, character or type in motion. This guide routes the request to the skill that owns the answer and sequences skills into a workflow. Each skill keeps its own method. Read the skill before acting on it.

## Pick the skill

| Situation                                                          | Skill                             | Why                                                                                     |
| ------------------------------------------------------------------ | --------------------------------- | --------------------------------------------------------------------------------------- |
| Motion needs snap, weight or mass                                  | anticipation-follow-through       | Wind-up, follow-through, overlap and secondary action give believable weight.           |
| Choosing easing and duration for UI, text or object motion in code | easing-by-role                    | Maps entrance, exit, in-place change, emphasis and stagger to an easing and a duration. |
| Motion reads rushed or sluggish                                    | timing-frames                     | Gives a frame-count reference chart and the fixes for each feel.                        |
| Bounce, impact, jelly or elastic deformation                       | squash-stretch-mastery            | Explains volume preservation and deformation amounts by elasticity and domain.          |
| Checking an animation against all the principles                   | twelve-principles                 | Indexes the 12 principles and names the skill that holds the detail of each.            |
| A character must hold an audience                                  | character-principles              | Applies appeal, the sense that the figure is worth following, to the 12 principles.     |
| A character must read from its shape alone                         | silhouette-and-contrast           | Covers recognisable silhouette, asymmetry, contrast and specific detail.                |
| A character needs a distinct way of moving                         | personality-through-motion        | Defines three core traits, signature gestures and a personal tempo.                     |
| A character feels generic or unappealing                           | fix-generic-character             | Separates the generic fix from the unappealing fix.                                     |
| Headline, caption or lyric text reveal on the web or in Remotion   | kinetic-typography                | Covers split, mask, blur, clip and variable-font reveals with a freeze harness.         |
| Lower third, show open, chapter card or glitch title               | title-design                      | Nine broadcast templates with a hold formula, safe areas and presets.                   |
| A consistent AI character across shots                             | character-passport                | Passport, turnaround sheet, six expressions, voice line and prop sheet.                 |
| Blender humanoid, prop or mechanism animation                      | blender-animation-workflow        | Semantic phases, contact checks, connector endpoint checks and export validation.       |
| Deterministic Three.js motion, state or docking                    | threejs-procedural-motion-systems | One writer per channel, fixed-step time, frame-safe transforms and replay checks.       |

## Workflows

**1. Cast a character for an AI video.** Run the steps in this order, because character-passport says the cast is set before anything moves.

- character-principles: input is the figure's premise and role; output is the appeal targets to design toward.
- silhouette-and-contrast: input is the design; output is a shape-only pass or fail, plus the asymmetry or contrast to add.
- character-passport: input is the look block from video-moodboard and the script beats; output is cast/<id>.md with a passport, a turnaround sheet, six expressions and an approved voice take, reviewed on the board.
- personality-through-motion: input is the three traits from the passport; output is the signature gestures and tempo for the animation.

**2. Rescue a generic character.** Use this when a finished character does not hold interest.

- fix-generic-character: input is the character and the viewer's complaint; output is a diagnosis of generic, unappealing or both, with the fixes to try.
- personality-through-motion: input is the fix list; output is the gestures and tempo that carry the new traits.
- silhouette-and-contrast: input is the revised design; output is a second shape check to confirm the change reads.

**3. Make one motion beat feel physical.** Use this for an impact, bounce or landing in code or in Blender.

- twelve-principles: input is the clip and the complaint; output is the principles to check first.
- timing-frames: input is the action and its frame rate; output is the frame count per phase and the fixes for rushed or sluggish feel.
- anticipation-follow-through: input is the phase list; output is the wind-up length and the lead and trailing timing.
- squash-stretch-mastery: input is the impact velocity and the material; output is the deformation amount, kept at constant volume.
- easing-by-role: input is each move's role; output is the easing and duration values to write into code.

**4. Put a title or caption in motion.**

- title-design: input is the name, role, show name or place from the person; output is a template, one or two presets, the hold time and the safe-area check.
- kinetic-typography: use only for a custom reveal that no title template covers; input is the headline string; output is one standalone HTML file with a freeze harness.

## Pro habits

1. Make the mechanism legible in still critical frames before polishing curves (blender-animation-workflow).
2. Name the semantic phases, such as contact, transfer, release and settle, before keying anything (blender-animation-workflow).
3. Hold the anticipation longer than feels comfortable, since a long wind-up followed by instant action gives the snap (anticipation-follow-through).
4. Treat timing as relative and build contrast, because fast only reads against slow (timing-frames).
5. Match stretch to speed, squash to impact, and keep the volume constant (squash-stretch-mastery).
6. Pick easing by role, and ease only the outward motion on a collision (easing-by-role).
7. Give every animated channel exactly one writer, and check motion at several presentation rates (threejs-procedural-motion-systems).
8. Prove each character step on a still before any video is paid for, and fix the instruction rather than the target when a check fails (character-passport).

## Amateur tells

1. Fading opacity alone for an entrance. Fix: pair the fade with a rise, a scale or a masked reveal (easing-by-role).
2. Entrances that run past about 0.8 s. Fix: shorten the entrance (easing-by-role).
3. Squash that makes an object look like it grows. Fix: widen on squash and narrow on stretch (squash-stretch-mastery).
4. Dead stops in motion that already feels rushed. Fix: use moving holds instead (timing-frames).
5. A mascot with perfect symmetry and generic shapes. Fix: add asymmetry and contrast, then check the silhouette in black (silhouette-and-contrast).
6. Splitting a long paragraph into per-character spans. Fix: split by word or line for long copy, and put aria-label on the container (kinetic-typography).
7. Trusting that keyframes survived export. Fix: render the critical frames, check the exported frame range, and measure connector endpoints (blender-animation-workflow).
8. Characters whose side-specific marks drift, or props that lose their detail in a shot. Fix: state the side and size for each mark, and attach the prop sheet to every shot where the prop must read (character-passport).

## When not to use this plugin

- Camera moves, lenses and framing belong to the cinematography plugin, and the skills here name it for those questions.
- Cuts, speed ramps and shot transitions belong to the editorial plugin. The skills here point to speed-ramp for emphasis moments.
- Generated footage, voice and music are billed. Title-design hands them to the varg-ai route, which calls estimate_cost and waits for approval first.
- Data charts follow their own rules. The solid-drawing principle excludes charts and data graphics, so route them to the infographics skills.
