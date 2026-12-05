---
name: editorial-guide
description: >-
  Start here for editing work. Routes a video-editing request to the right one of the 21 editorial skills and sequences several of them into a workflow, from a raw take or a music track to a finished cut. Use when the user asks to "edit this video", "cut to the beat", "plan the shots", "fix the pacing", "which transition should I use", "open the video", "close strongly", or "fix the cut".
---

# Editorial guide

This plugin is a set of editing skills. Start with the table, pick the workflow that matches the job, then load only the skills the cut needs. Each skill is short and names the next one to load.

## How to use this guide

- Name the job first: a raw take, a finished recording, a music track, a single shot, or a full piece. The job decides which skills apply.
- Load one skill per decision. Do not load all 21 for one cut.
- Check each output against the frame rate of the project before you hand it on. Several skills give offsets in frames at about 30 fps and say to re-derive them for other rates.
- Some skill bodies name skills that live in other plugins, such as cinematography:shot-size or sound-design:audio-hierarchy. Load them from those plugins when the cut needs them.

## Pick the skill

| Situation                                                                       | Skill                  | Why                                                                                                     |
| ------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------- |
| Deciding what the picture does while the voice speaks                           | a-roll-b-roll          | Separates the narrative spine (A-roll) from cutaways (B-roll) that cover seams and illustrate each line |
| Turning BPM into frames, or finding the beat, eighth and bar grid               | beat-grid              | Uses frames_per_beat = (60 / BPM) * fps and recommends cutting on phrases                               |
| Building an edit to music, or a timing plan for Remotion, AE or an NLE          | beat-sync-editing      | Produces the arc, the cut list in frame numbers, the transitions and the retimes                        |
| Ending a video, planning the last frame or the CTA                              | climax-to-cta          | Shortens shots to the drop, uses one speed ramp, holds the final frame, keeps the CTA in safe margins   |
| Two shots of one subject or conversation look wrong                             | continuity-180         | Covers the 180-degree rule, the 30-degree rule, eyeline and screen direction                            |
| Choosing the exact frame to cut on                                              | cut-on-action          | Cuts during movement with matched direction and speed                                                   |
| Choosing the join between two shots                                             | cut-types              | Hard cut is the default; match, J, L, whip, dissolve and speed ramp have offsets                        |
| Adding a named edit such as a lower third, transition, end card or device frame | edit-effects-library   | Named takes with look, timing, common mistake and an FFmpeg, HyperFrames or Remotion recipe             |
| Cutting a raw talking-head, podcast, vlog or course take                        | edit-footage-with-code | Sets the stage order: read the take, plan, cut the speech, lock the sound, add picture, then sound      |
| A shot that carries more than one claim                                         | explain-one-claim      | One idea per shot, one action, entrance by reading direction                                            |
| The first 0-3 seconds of a video                                                | hook-shot              | Opens on motion, with a close framing, one action and a hit on frame 0                                  |
| Making a hit feel heavy                                                         | impact-beat            | Winds up, ramps slow, lands on the beat, then settles for 12 or more frames                             |
| Shaping shot length across the whole piece                                      | pacing-arc             | Establish, develop, climax and resolve, with cut frequency set per phase                                |
| Showing a scale or an answer at the end of a beat                               | reveal                 | Starts close, pulls back to a wide, leaves negative space, then holds                                   |
| Making a size comparison felt                                                   | scale-comparison       | Its own recipe for size and scale; read SKILL.md before using                                           |
| Emphasising one impact                                                          | speed-ramp             | Slows into the hit, lands the slowest frame on the beat, snaps back; one ramp per emphasis              |
| A finished talking-head recording that needs B-roll or motion layers            | talking-head-b-roll    | Leaves the recording untouched and chooses overlay or cover treatment line by line                      |
| Moving to the next section of a piece                                           | topic-change           | Covers a smooth section change; read SKILL.md for the recipe                                            |
| Dialogue or a reaction between two characters                                   | two-character-exchange | Covers the exchange of shots between two characters; read SKILL.md for the recipe                       |
| Choosing a named transition preset                                              | transition-craft       | Six templates with exact presets and the editing rules behind them                                      |
| Directing a shot sequence for synthetic or AI video                             | video-directing        | Previsualization, shot sequencing and classic directing techniques                                      |

## Workflows

Each step names its skill, the input it needs and the output it hands on. Use the output of one step as the input of the next. If a required input is missing, such as the BPM for a music edit, stop at that step and ask for it.

**1. Clean a raw take.** `edit-footage-with-code` takes the raw file and its word timings, and stops for a yes on the plan before any cut. Its output is a locked spoken cut (edit list, rough cut, and joins checked). Then `a-roll-b-roll` takes the locked cut and assigns B-roll to each line, and `edit-effects-library` supplies the named edit for each cutaway or title. Its output is the finished cut with picture on top.

**2. Short-form hook to close.** `hook-shot` takes the script's opening line and outputs a frame-0 motion shot in the first 3 seconds. `explain-one-claim` takes each claim and outputs one-action shots. `pacing-arc` takes that shot list and outputs phase ranges, with shorter shots toward the climax. If there is music, `beat-grid` converts BPM into frames. `cut-on-action` and `cut-types` set each cut frame and join. `climax-to-cta` takes the drop frame and outputs the close.

**3. Edit to music.** `beat-grid` takes BPM, fps and the beat-1 offset and outputs a frame grid with the offset applied. `beat-sync-editing` takes that grid and the arc and outputs an edit-timing plan: a cut list in frame numbers, transitions and retimes. `cut-types` gives the offset for each join. `cut-on-action` picks the frame. `impact-beat` and `speed-ramp` build the hit on the drop.

**4. Keep two people straight.** `continuity-180` takes the shot list and the subjects' positions and outputs which side each camera sits on, with any deliberate crossing marked. `cut-on-action` takes a movement across a cut and outputs the frame. `cut-types` names the join. Where a crossing is needed, the crossing is done on purpose, with a neutral shot, a visible move or a cutaway.

## Pro habits

1. Plan before you cut. `edit-footage-with-code` says "no plan, no cut" and waits for a yes.
2. Cut only in the silence between words, never inside a word (`edit-footage-with-code`, rule 2).
3. Default to the hard cut. Any other join needs a reason from `cut-types`.
4. Give each shot one idea and one action (`explain-one-claim`, `staging-one-action` in the cinematography plugin).
5. Let B-roll match the sentence it covers. Generic filler lowers trust (`a-roll-b-roll`).
6. Cut on 2, 4 or 8 beat phrases, not every beat, and anchor the grid to the beat-1 offset (`beat-grid`, `beat-sync-editing`).
7. Shape an arc: shorten shots toward the climax, then hold after it (`pacing-arc`).
8. Use one speed ramp per beat of emphasis, and keep the motion blur constant through it (`speed-ramp`).
9. Keep the axis and the 30-degree rule when you cut between shots of one subject (`continuity-180`).
10. Look at a still at each edit point, and render one test shot before you adjust (`edit-effects-library`, `hook-shot`).

## Amateur tells

- **Cutting on every beat.** Cut on 2, 4 or 8 beat phrases and keep eighth-note accents for one sequence (`beat-sync-editing`).
- **A dissolve on every cut.** Use a hard cut and motivate any other join (`cut-types`). A dissolve does not fix a bad cut.
- **A logo opens the video.** Open on motion in the first 0-3 seconds (`hook-shot`).
- **Cutting at rest.** Cut during the movement, not after it has settled (`cut-on-action`).
- **Mixing whips, glitches and page curls.** Choose one transition family (`edit-effects-library`).
- **Covering the whole middle with unrelated footage.** Use B-roll only where it matches a sentence (`a-roll-b-roll`).
- **A 15-degree move between shots of one subject.** Move at least about 30 degrees or change the size clearly (`continuity-180`).
- **Three claims in one shot.** Split them into one idea per shot (`explain-one-claim`).

## When not to use this plugin

- Writing the words, the hook copy or the script structure: use the scriptwriting plugin (for example `short-form-video-script` or `video-script`).
- The sound mix, ducking and loudness: use the sound-design plugin (for example `video-sound` or `audio-hierarchy`).
- Lenses, exposure, lighting and colour temperature: use the cinematography plugin.
- Title and kinetic type animation: use the animation plugin (for example `title-design`).
