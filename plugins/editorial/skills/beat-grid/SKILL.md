---
name: beat-grid
description: Convert BPM to frames and cut on the musical grid (beat, eighth, bar). This skill should be used when syncing cuts or accents to music.
metadata:
  source: adapted from iart-ai/motion-design-skills / beat-sync-editing
---

# Beat Grid

`frames_per_beat = (60 / BPM) * fps` (120 BPM at 30 fps = 15 frames).

| Division  | ms at 120 BPM | frames at 30 fps | Use                 |
| --------- | ------------- | ---------------- | ------------------- |
| beat      | 500           | 15               | main cut grid       |
| eighth    | 250           | 7.5              | accents, flash cuts |
| sixteenth | 125           | 3.75             | hits, stutter       |
| bar       | 2000          | 60               | phrase boundary     |

- Cut on phrases (2, 4, 8 beats), not every beat; every-beat cutting feels frantic.
- Snap accents to the eighth grid; keep structural cuts on beat or bar.
- Land the biggest visual moment on the drop.
- Round to whole frames at the end, not during the calculation.

Pairs with: `pacing-arc`, `speed-ramp`, `audio-hierarchy`.
Chains: see `shot-recipes`.
