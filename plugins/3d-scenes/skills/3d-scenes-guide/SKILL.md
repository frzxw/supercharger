---
name: 3d-scenes-guide
description: Start here for any 3D scene work in Blender or Three.js. Routes a request to the right one of the 15 skills in this plugin and sequences several of them into a workflow, such as a Blender game environment, a Blender blockout that guides an AI video pass, a procedural Three.js town or a rendered Three.js frame. Use when the user asks which 3D skill to use, how to plan a 3D scene, how to go from a brief to a finished Blender or Three.js scene, or what order to build a scene in.
---

# 3D scenes guide

This plugin holds 15 skills for Blender scene building and Three.js rendering. Pick the skill that owns the
result you need, then open its references only at the step that needs them. Each skill names what it owns and
what it hands to others, so follow those handoffs rather than improvising across them.

## Pick the skill

| Situation                                                                                   | Skill                                   | Why                                                                                                    |
| ------------------------------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| A text brief or reference image must become a Blender blockout that guides an AI video pass | blender-blockout                        | Owns motion, layout, camera and the hand-off sheet for a video model; look is left to the model        |
| A large Blender level, diorama or set needs collections, linking and overrides              | blender-scene-assembly                  | Owns the collection hierarchy, instancing versus linking, and streaming hygiene                        |
| Props must tell a story in an interior or exterior that is already laid out                 | blender-set-dressing                    | Owns prop density by zone and the 3 to 7 prop story-cluster method                                     |
| Scatter, parametric buildings, pipes or cables must be generated procedurally in Blender    | blender-geometry-nodes                  | Owns GN_ node groups with seed and density inputs and the realize-or-instance export choice            |
| A game environment needs a readability check, a modular kit or color keys                   | environment-art                         | Owns the squint test, the 50-meter hero rule and the validation references                             |
| A hero asset needs close-up detail and runtime LODs                                         | high-poly-modeling                      | Owns the silhouette, surface and microdetail split, the master-plus-runtime workflow and measured cost |
| Levels, terrain or drops must be generated from a seed in Python or an engine               | procedural-generation                   | Owns seeded RNG, plain-data generation, connectivity validation and the seed sweep                     |
| Three.js code must be reviewed or optimized for draw calls, memory, loading or mobile       | threejs-performance                     | Owns the prioritized rule set for setup, disposal, render loop, draw calls and assets                  |
| A Three.js scene needs hierarchy, camera framing, coordinate transforms or resize handling  | threejs-scene                           | Owns the scene graph, camera fitting, transform pivots and renderer lifecycle                          |
| A procedural building, city block or site placement is needed in Three.js                   | threejs-procedural-buildings-and-cities | Owns the serializable building plan, mass operators, facade placement and deterministic site placement |
| Dense grass, ground cover or structured trees are needed in Three.js                        | threejs-procedural-vegetation           | Owns placement identity, population pages, tree growth and rooted wind                                 |
| A procedural creature, rig, locomotion or crowd is needed in Three.js                       | threejs-procedural-creatures            | Owns the body contract, rigid segments, support-relative limbs and pose pages                          |
| Sky, atmosphere, haze or sun-driven sky light is needed in Three.js                         | threejs-sky-atmosphere-and-haze         | Owns one atmosphere model, its LUT products and the aerial composition                                 |
| Post-processing, MRT, TAA or final output must be coordinated                               | threejs-image-pipeline                  | Owns the single HDR pass, the signal inventory and the one output conversion                           |
| A rendering or performance claim must be proven                                             | threejs-visual-validation               | Owns predeclared claims, native-domain metrics and per-claim verdicts                                  |

## Workflows

**1. Game environment in Blender** (blender-scene-assembly, blender-geometry-nodes, blender-set-dressing,
environment-art, high-poly-modeling)

- blender-scene-assembly takes the greybox brief with real scale and hands back a navigable layout in a
  role-named collection tree.
- blender-geometry-nodes takes the filler that must be generated (scatter, modular walls) and hands back GN_
  node groups with seed and density inputs, realized or instanced for the target engine.
- blender-set-dressing takes the locked layout and its story beats and hands back 3 to 7 props per beat with
  the walkways clear.
- environment-art takes the dressed level and hands back a squint-test and validation review that names each
  failing rule.
- high-poly-modeling takes only the close-up hero assets and hands back a master file plus LODs checked from
  the real camera.

**2. Blockout that guides an AI video pass** (blender-blockout)

- Input: a text brief or reference image with duration, frame rate, shot list and any acceptance tests.
- The skill turns the brief into a build plan, builds the scene against a locked timeline, and runs the
  audits until they are clean.
- Output: a playblast, a cut list and a hand-off sheet. The video pass starts only after the user approves the
  exact Scenario price.

**3. Procedural Three.js town** (threejs-scene, threejs-procedural-buildings-and-cities,
threejs-procedural-vegetation, threejs-performance, threejs-visual-validation)

- threejs-scene takes the canvas and camera requirements and hands back one renderer, one loop owner and a
  fitted camera.
- threejs-procedural-buildings-and-cities takes footprints and height bands and hands back a serializable plan
  with stable IDs, emitted per material slot.
- threejs-procedural-vegetation takes the terrain samples and the site assets, such as building clearance
  volumes, and hands back deterministic placement pages.
- threejs-performance takes the assembled scene and hands back draw-call and disposal fixes against the
  under-100 target.
- threejs-visual-validation takes each performance claim and hands back PASS, FAIL or INSUFFICIENT_EVIDENCE.

**4. Rendered Three.js frame** (threejs-scene, threejs-sky-atmosphere-and-haze, threejs-image-pipeline,
threejs-visual-validation)

- threejs-scene sets the world length unit, the camera and the renderer ownership.
- threejs-sky-atmosphere-and-haze takes the sun direction and the length unit and hands back one atmosphere
  model with products allocated only for admitted consumers.
- threejs-image-pipeline takes the scene-linear HDR output and hands back one RenderPipeline with one output
  conversion.
- threejs-visual-validation takes the declared claims and hands back claim-scoped verdicts.

## Pro habits

1. Fix meters and the up axis before any detail. blender-blockout puts everything in meters with Z up, and
   environment-art says to grey-box at correct scale because bad proportions cannot be fixed later.
2. Lock the timeline and camera before any geometry. blender-blockout calls B.lock_format before the first
   object is built.
3. Put identity in the geometry first and in prompt text second. blender-blockout says ambiguity ruins the
   pass and asks for the fix in the model before the prompt.
4. Judge a blockout on a synced side-by-side of playblast and video, never in the viewport alone.
   blender-blockout states this as its test.
5. Own the randomness with one seeded RNG and derive child seeds per system. procedural-generation warns that
   a single shared stream reshuffles every later room.
6. Validate every generated result and sweep at least 200 seeds. procedural-generation requires zero failures
   and a distinct-map count close to the seed count.
7. Keep placement and identity immutable after spawn and vary only the dynamic fields.
   threejs-procedural-vegetation says wind and touch update while the plant record does not.
8. Keep one owner for tone mapping and output conversion. threejs-image-pipeline puts exactly one output
   conversion at the end of the default chain.
9. Predeclare each claim and its gate before inspecting the image. threejs-visual-validation says the gate is
   fixed before candidate inspection.

## Amateur tells

1. Blocks at guessed sizes with no reference figure. Fix: true metric sizes and a REF_ figure, as
   blender-blockout section 2 gives.
2. Handheld shake keyed by hand. Fix: NOISE F-curve modifiers measured with B.audit_handheld, per blender-blockout.
3. A camera key placed on the cut frame, which freezes the motion there. Fix: keys run past every cut and the
   lens changes only with the camera, per blender-blockout's camera grammar.
4. Global random calls inside a generator, so one new decoration roll reshuffles the layout. Fix: a dedicated
   RNG and child seeds, per procedural-generation.
5. Treating renderer.computeAsync() as proof that the GPU has finished. Fix: GPU timestamps for a cost claim,
   or a readback, per threejs-visual-validation.
6. Calling BatchedMesh a draw-call fix. threejs-procedural-buildings-and-cities says it iterates visible
   entries and does not prove the GPU draw calls collapse; merge or instance where collapse is needed.
7. Uniform clutter on every surface. Fix: 3 to 7 props per story beat, one or two wear cues, then stop, per
   blender-set-dressing.
8. Assuming renderer disposal frees the scene. Fix: dispose geometries and materials as well, per threejs-scene.

## When not to use this plugin

- Story previs or an animatic that a director or editor approves. blender-blockout names
  scenario-blender-previs-storyboard for that work.
- Imported skinned clips, retargeting or VAT animation. threejs-procedural-creatures routes these to an
  imported-asset character pipeline.
- Run structure, tilemaps or deck rules. procedural-generation hands those to the roguelike, godot-tilemap and
  card-game skills.
