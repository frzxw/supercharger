---
name: sound-design-guide
description: Start-here guide for the sound-design plugin. Routes a request about sound for video, UI or motion graphics to the right skill and sequences several skills into a workflow. Use when the user asks to add sound effects or music to a video, plan or mix sound, choose a sound, check audio licences, or fix a mix that sounds cluttered, muddy or empty.
---

# Sound Design Guide

Start here when a video, app demo or motion piece needs sound. This guide does not replace the skills. It picks the one that fits and orders the steps. Claude cannot hear audio, so the skills in this plugin measure instead of judging by ear, and a person listens before anything is signed off.

## Pick the skill

| Situation                                                                            | Skill               | Why                                                                                                       |
| ------------------------------------------------------------------------------------ | ------------------- | --------------------------------------------------------------------------------------------------------- |
| Deciding which on-screen events get a sound and which stay silent                    | sfx-cue-map         | Maps each picture event (click, pop, toggle, move, hard cut, reveal) to a sound and the frame it sits on. |
| Timing a riser, whoosh or impact around a reveal                                     | riser-and-whoosh    | Gives the riser end window and the rule that the whoosh apex sits on the velocity peak.                   |
| Sounding clicks, taps or typing in an app demo or screen recording                   | ui-click-and-typing | Sets one click voice for the film and the typing rate limits.                                             |
| Ending a launch or brand video on the logo                                           | logo-sting          | Sets the bar-line music stop, the near-silence and the logo level.                                        |
| Deciding how many effects a video needs                                              | effect-density      | Gives the about-5-per-10-seconds norm and where the loudest moment goes.                                  |
| Voice, music and effects compete, or loudness is unclear                             | audio-hierarchy     | Sets the priority order, the 10 dB ducking rule and the delivery loudness starting values.                |
| Checking whether a sound may be published                                            | sfx-licence-rules   | Prefers CC0 sources and treats any sound with an unknown licence as blocked.                              |
| Adding a measured sound pass to a HyperFrames, Remotion, GSAP or Claude Motion video | sfx-pass            | Runs the default kit, the cue-to-sound script and the check of the exported MP4.                          |
| Building a whole code-made film from real recorded audio                             | real-sound          | Runs the full process from the cue list through sourcing, licence audit, critique, master and credits.    |
| Making, auditioning or measuring a sound, or checking a mix with numbers             | earshot             | Ranks and trims sounds, reads realness and sync, and produces the timeline, sheet and critique.           |
| Writing the sound for an AI-generated video with voice, music and effects            | video-sound         | Covers the brief, sound plan, lines for the ear, cast, music by bar, the measured mix and sign-off.       |

The table covers all 11 skills, one row each.

## Workflows

Loudness figures differ between skills. sfx-pass aims at about -16 LUFS integrated with true peak below -4 dBFS. audio-hierarchy and effect-density give -14 LUFS with true peak at or below -1 dBTP for web. Choose one target for the destination, say which one you used, and confirm it per platform.

### A. Launch video in code, one measured pass (Remotion, HyperFrames, GSAP)

1. **sfx-cue-map.** Input: the picture events with their frames. Output: a cue table of which events get a sound.
2. **riser-and-whoosh, ui-click-and-typing, logo-sting.** Input: the cue table. Output: each timed cue fixed to its frame (riser end, whoosh apex, click release, logo frame).
3. **effect-density.** Input: the number of effects per 10 seconds. Output: a thinned list and the loudest moment placed on the drop.
4. **sfx-licence-rules.** Input: the chosen files and their licences. Output: each file marked known or blocked.
5. **sfx-pass.** Input: the composition, cues.json, the manifest and the music file with its source. Output: after.mp4, SOUND.md, CREDITS.txt and five timestamps to check by ear.
6. **audio-hierarchy.** Input: the measured mix. Output: any ducking or level change, with the loudness target named.

### B. Code-made film built from real recordings

1. **sfx-cue-map** for which events get sound, then **real-sound** step 0. Input: the picture constants. Output: out/cues.json.
2. **real-sound** steps 1-2. Input: cues.json. Output: SOUND_BRIEF.md and manifests of recordings, with each trim checked by earshot realness.
3. **sfx-licence-rules**, then **real-sound** step 3 (audit.py). Input: the manifests. Output: audit exit 0 for every sound the film uses.
4. **real-sound** steps 4-6 (music edit, design fragments, integrate). Input: verified files. Output: soundtrack.wav and stems.
5. **real-sound** steps 7-10 (earshot timeline and critique, fix, master, credits, mux). Input: the soundtrack. Output: the finished film and CREDITS.md.

### C. AI-generated video with voice and music

1. **video-sound** steps 0-1. Input: the video type and platform. Output: brief.md and plan.md, held for the user to review.
2. **video-sound** steps 2-3, with **audio-hierarchy** for the 10 dB voice rule. Input: plan.md and lines.md. Output: a voice choice and approved takes written into brief.md.
3. **video-sound** steps 4-6. Input: approved lines, a music prompt with tempo and key, and the effect list. Output: measured effect files and sound/cues.json.
4. **video-sound** steps 7-8, with **sfx-licence-rules** for each file. Input: cues.json and each file's licence. Output: mix.wav, a preview for a person to hear, and the muxed final file.

### D. Fix a mix that sounds cluttered, muddy or empty

1. **earshot** timeline, sheet and critique. Input: the exported film and its cue file. Output: sync statistics, the annotated PNG and a scorecard.
2. **effect-density** and **audio-hierarchy**. Input: the flagged density and level rows. Output: fewer effects and corrected levels.
3. **riser-and-whoosh** and **logo-sting** for the flagged moments. Input: the flagged events. Output: retimed riser, whoosh and logo cues.
4. **earshot** ab on the before and after files. Input: both renders. Output: measured differences. Change one thing at a time between renders.

## Pro habits

1. Write the sound plan before the picture, as time | picture | voice | music | effects | ambience | silence (audio-hierarchy, video-sound).
2. Give every sound a visible cause and a time in the cue list, and leave out any effect that sells nothing on screen (video-sound rule 2, sfx-cue-map).
3. Leave hard cuts silent by default (riser-and-whoosh, sfx-cue-map).
4. End the riser 30-250 ms before the hit, and place the whoosh apex on the velocity peak rather than the start of the move (riser-and-whoosh).
5. Use one real click voice for the whole film, released about 85 ms after press (ui-click-and-typing).
6. Keep music at least 10 dB under the voice in the 300 Hz-4 kHz band, ducking fast and releasing slowly (audio-hierarchy).
7. Measure the exported file, never the intermediate WAV (sfx-licence-rules, sfx-pass).
8. Quote earshot numbers, such as a z value or an LUFS reading, whenever you report how audio sounds (earshot).
9. End on the logo with near-silence and one note, and stop the music on a bar line (logo-sting).
10. Give the final mix to a person on headphones and a phone speaker before sign-off (video-sound step 8, sfx-pass).

## Amateur tells

1. **An effect on every cut.** Fix: leave a hard cut silent and add a whoosh only to a move that needs one (sfx-cue-map, riser-and-whoosh).
2. **Music louder than the voice.** Fix: duck the music at least 10 dB under the voice in the 300 Hz-4 kHz band (audio-hierarchy). While typing sounds play, dip the music 6-10 dB (ui-click-and-typing).
3. **A logo sound as loud as the reveal.** Fix: set the logo sound 8-20 dB under the loudest moment of the film (logo-sting).
4. **The same sample repeated on every click or key.** Fix: one real click voice for the film, and one real keyboard recording sliced into hits (ui-click-and-typing, video-sound).
5. **Synthesized sound for physical objects.** Fix: use real recorded foley and sources (real-sound). Synthesized tones are for UI sounds made with earshot.
6. **Calling an unknown licence "probably fine".** Fix: name the file, its licence and its source, and do not publish until it is checked or swapped (sfx-licence-rules).
7. **Describing how audio sounds without measuring it.** Fix: take readings from earshot measure, timeline or critique and quote them (earshot).
8. **Treating a fade-out as an ending.** Fix: end on the logo with a tail that fades to silence (logo-sting, video-sound).

## When not to use this plugin

- Composing or producing a song, or audio-only work such as a podcast or album master, where there is no picture.
- Picture work such as edits, speed ramps, titles or motion design. Those sit in the editorial, animation and scriptwriting plugins (beat-grid, speed-ramp and edit-footage-with-code are there).
- Judging taste or whether a sound suits the story. earshot measures a sound and the user decides.
- Judging what is said in speech or lyrics. earshot cannot recognise words or languages.
