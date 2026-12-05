---
name: sfx-cue-map
description: Which picture events get a sound, which stay silent, and where each sound sits. This skill should be used when planning effects for a code-built or launch-style video.
metadata:
  source: adapted from Leonxlnx/earshot / real-sound
---

# Sfx Cue Map

| Picture                              | Sound                                                              | Sits on           |
| ------------------------------------ | ------------------------------------------------------------------ | ----------------- |
| cursor, hover, scroll, progress      | nothing (music carries it)                                         |                   |
| click / tap                          | one real click voice for the film, release about 85 ms after press | press frame       |
| card, chip or badge appears          | soft pop or tick, climbing across a run                            | 50% of its travel |
| toggle, lock-in, counter final value | latch or crisp tick                                                | the lock frame    |
| camera-scale move, whip, zoom        | real swish, apex on velocity peak                                  | velocity peak     |
| hard cuts                            | nothing                                                            |                   |
| hero reveal                          | music drop, optionally one impact                                  | the frame         |

Values are measured norms from the source; treat as starting points.

Pairs with: `riser-and-whoosh`, `effect-density`, `sfx-licence-rules`.
