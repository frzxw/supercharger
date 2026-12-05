---
name: audio-hierarchy
description: "Audio priority and mix rules: voice over music, effects tied to picture, ducking, loudness. Use when layering voice, music and SFX, when music buries the voiceover, when a mix sounds muddy, or when checking loudness before export."
metadata:
  source: adapted from vargHQ/skills / video-sound
---

# Audio Hierarchy

Priority when sounds compete: voice > key SFX (hits that sell the picture) > music > ambience.

- Music leaves room for words: at least 10 dB under the voice in the 300 Hz-4 kHz band; duck fast down, release slow up (varg video-sound).
- Effects land within a frame of the picture event they sell.
- Cuts and accents sit on the music grid (see beat-grid). Avoid dead air; use silence only on purpose, as a beat before an impact.
- Check loudness at export: target -14 LUFS integrated and true peak at or below -1 dBTP for web (starting values; confirm per platform).
- Write the sound plan before the picture: time | picture | voice | music | effects | ambience | silence.
- A person listens before sign-off; scripts only measure.

Pairs with: `beat-grid`, `speed-ramp`, `cut-types`.
Chains: see `shot-recipes`.
