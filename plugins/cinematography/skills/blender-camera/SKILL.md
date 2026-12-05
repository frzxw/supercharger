---
name: blender-camera
description: "Cinematic camera work in Blender including framing, lenses, composition, camera animation, and shot language beyond basic rendering setup via MCP. Use when a user asks to frame a Blender shot, pick a focal length or depth of field, animate a dolly, orbit, crane or handheld move, or match a reference camera for a turntable or hero still."
license: MIT
metadata:
  author: https://github.com/arjun988
  version: "1.0.0"
  domain: blender
  role: specialist
  triggers: camera, cinematography, lens, framing, composition, shot, dolly, orbit, focal length, depth of field, camera animation
  related-skills: rendering, lighting, animation, compositing, lookdev
---

# Camera Cinematography

Intentional framing. Lens language. Motivated camera moves. Shot-ready cameras.

## When to Use

- Cinematic stills and turntables with purpose
- Animated camera moves (dolly, crane, orbit, handheld)
- Matching reference camera / lens feel
- Shot layout for lookdev and portfolio

## Workflow

```
Shot intent → Camera + target empty → Lens/FOV → Composition
  → Focus/DoF → Move (if animated) → Viewport check → Render/comp
```

## Naming

- `CAM_[Shot]_[Angle]`
- `EMPTY_CamTarget_[Shot]`
- Collection: `COL_Cameras`

## Theory

Lens feel, framing checklist, camera moves and depth of field are covered once, in their own skills: `lens-and-dof`, `shot-size`, `camera-angle`, `camera-movement`, `focal-point-thirds`. This skill keeps the Blender-specific workflow and naming.

## Constraints

### MUST DO

- Name cameras and targets
- Match aspect ratio to delivery
- Check framing at start, mid, end of moves

### MUST NOT DO

- Default 50mm for every shot without intent
- Animate FOV wildly unless motivated
- Crop critical silhouette out of frame

## Reference Guide

| Topic                | Reference                            | Load When   |
| -------------------- | ------------------------------------ | ----------- |
| Lens And Composition | `references/lens-and-composition.md` | When needed |
| Camera Move Library  | `references/camera-move-library.md`  | When needed |
| Dof Guide            | `references/dof-guide.md`            | When needed |
