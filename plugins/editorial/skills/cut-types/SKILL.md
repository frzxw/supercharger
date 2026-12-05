---
name: cut-types
description: When to use hard cut, match cut, J-cut, L-cut, whip and speed ramp, with typical offsets. This skill should be used when picking a transition between two shots.
metadata:
  source: adapted from iart-ai/motion-design-skills / beat-sync-editing
---

# Cut Types

Default to the hard cut. Anything else needs a reason.

| Type               | What aligns                             | Signals                   | Offset                |
| ------------------ | --------------------------------------- | ------------------------- | --------------------- |
| Hard cut           | nothing                                 | neutral, default          | 0                     |
| Match cut          | shared shape, position or motion vector | transformation            | 0 (1-2 f tolerance)   |
| J-cut              | audio of B starts before its picture    | pulls forward             | audio 4-12 f early    |
| L-cut              | audio of A trails under picture B       | smooths the change        | audio 12-24 f late    |
| Whip / motion-blur | matched blur direction                  | energy, jump              | about 6-10 f blend    |
| Dissolve / wipe    | none                                    | time passing, softer mood | overuse reads amateur |
| Speed ramp         | retime, not a cut                       | impact                    | lands on the beat     |

Offsets are frame counts at about 30 fps (iart-ai). Re-derive for other frame rates.

Pairs with: `cut-on-action`, `speed-ramp`, `continuity-180`.
Chains: see `shot-recipes`.
