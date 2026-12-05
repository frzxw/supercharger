# Video tooling

HTML-to-video and React-to-video renderers: HyperFrames and Remotion.

Back to the [catalog](../README.md).

## Plugins

| Plugin | Skills | Agents | Commands |
| --- | --- | --- | --- |
| [hyperframes](#hyperframes) | 9 | 0 | 0 |
| [remotion](#remotion) | 12 | 0 | 0 |
| [remotion-agent-skills](#remotion-agent-skills) | 5 | 0 | 0 |

### hyperframes

HyperFrames by HeyGen: write HTML, render video. Skills only; uses npx hyperframes at run time.

v0.1.0 · HeyGen · Apache-2.0 · installed from: Local upload

Skills (9):

- `hyperframes:figma`: Bring Figma into a HyperFrames video - rendered assets, brand tokens, components,
  storyboard frames as reconstructed motion (frames read as states, not slides), shaders…
- `hyperframes:hyperframes-cli`: HyperFrames CLI - scaffold, check frames, edit timelines, preview, render,
  share and project history; read JSON and recover from failures.
- `hyperframes:hyperframes-registry`: About 450 ready-made HyperFrames blocks and components installed as
  editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D…
- `hyperframes:hyperframes`: Read first to make, edit, animate or render any video with HyperFrames (HTML
  rendered to video), including launch films, explainers, music videos, charts, maps, vertical…
- `hyperframes:media-use`: Get or make any media for a HyperFrames video - music, sound effects, images,
  icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades…
- `hyperframes:remotion-to-hyperframes`: Bring existing video code or footage into HyperFrames and verify it
  frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js…
- `hyperframes:reverse-any-video`: Rebuild any video file as an editable HyperFrames project - motion
  graphics, talking heads, live action or AI-generated footage - checked against the original frame by…
- `hyperframes:slideshow`: Build a HyperFrames slideshow to present live - slides, fragment reveals,
  branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or…
- `hyperframes:style-sampling`: Make a new episode in a proven video style - Collage Explainer, Finance
  Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic.

### remotion

Remotion video creation skills — best practices, animations, audio, captions, 3D, and more for building
programmatic videos with React.

v4.0.528 · Remotion · [source](https://github.com/remotion-dev/claude-code-plugin) · MIT · installed from:
Plugin directory

Skills (12):

- `remotion:remotion-best-practices`: Router for all Remotion skills
- `remotion:remotion-captions`: Transcribing, displaying and animating captions
- `remotion:remotion-create`: Create a new Remotion video
- `remotion:remotion-docs`: Search Remotion documentation
- `remotion:remotion-interactivity`: Structure Remotion markup for interactivity
- `remotion:remotion-maps`: Remotion Map animation knowledge
- `remotion:remotion-markup`: Content, animation and effects best practices
- `remotion:remotion-multimedia`: Interacting with Mediabunny
- `remotion:remotion-render`: Export a Remotion video
- `remotion:remotion-saas`: Build an app with Remotion
- `remotion:remotion-studio`: Preview a Remotion video
- `remotion:remotion-upgrade`: Upgrade Remotion, and related packages

### remotion-agent-skills

Remotion extras: core rules plus CLI, animation plus keyframes, data viz, creative direction, media, ten
video formats, and a HyperFrames to Remotion migration. Slimmed from 19 skills; overlaps with the official
remotion plugin removed.

v0.2.0 · phamthanhnghia · installed from: Local upload

Skills (5):

- `remotion-agent-skills:hyperframes-to-remotion`: Migration workflow from HyperFrames to Remotion: convert
  HyperFrames HTML compositions to React Remotion code.
- `remotion-agent-skills:remotion-creative`: Non-animation creative direction for Remotion videos. Use for
  design spec handling, palettes, typography, narration, beat planning, and composition patterns.
- `remotion-agent-skills:remotion-data-viz`: Data visualization and infographics for Remotion. Use for
  animated charts, counters, progress bars, SVG paths, recharts, and D3 integrations.
- `remotion-agent-skills:remotion-formats`: Pick and run a Remotion video workflow by format - explainer,
  motion graphics sting, music video, overlay on footage, podcast audiogram, product launch, slideshow or…
- `remotion-agent-skills:remotion-media`: Agent Media OS for Remotion projects. Resolve BGM, SFX, images,
  fonts, brand logos, TTS voiceover, and color grades into frozen local files or paste-ready blocks.

## Built-in skills

Skills that ship with Claude itself, not with a plugin.

- `video-making`: Use this skill before making a new video. Not for editing a video file the user supplied.
