---
name: speed-ramp
description: >-
  Speed ramp into an impact: slow down, land the hit on the beat, snap back. Use when the user asks for a speed ramp, slow motion on a hit, a ramp into a beat drop, or emphasis on one moment in a cut, and wants the slow part to land on the music.
metadata:
  source: adapted from iart-ai/motion-design-skills / beat-sync-editing
---

# Speed Ramp

Example at 30 fps:

- 0-20 100% (run-up)
- 20-28 ease down to 25% (slow on the hit)
- 28 impact lands on the beat
- 28-40 ease back to 100%

- Keep motion-blur or shutter setting constant through the ramp, or the slow part looks strobed.
- Use frame blending or optical flow for slow sections of footage; in code, drive a time-remap curve with eased interpolation.
- One ramp per beat of emphasis. Repeated ramps stop meaning anything.

Pairs with: `anticipation-follow-through`, `beat-grid`, `audio-hierarchy`.
Chains: see `shot-recipes`.
