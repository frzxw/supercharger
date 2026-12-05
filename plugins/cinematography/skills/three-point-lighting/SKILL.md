---
name: three-point-lighting
description: Key, fill and rim light roles and starting placement. This skill should be used when lighting a subject in Blender or three.js.
metadata:
  source: adapted from arjun988/blender-skills / lighting
---

# Three Point Lighting

| Light | Purpose                           | Starting setup                                       |
| ----- | --------------------------------- | ---------------------------------------------------- |
| Key   | main illumination                 | about 45 degrees above, 30 degrees to the side       |
| Fill  | softens shadows                   | opposite the key, half to a quarter of key intensity |
| Rim   | separates subject from background | behind the subject, bright edge                      |

- Name lights by role (Key, Fill, Rim) so they can be tuned fast.
- More contrast = lower fill. Flat look = fill near key.
- Rim must not outshine the key; it outlines, it does not light the face.

Pairs with: `light-types`, `motivated-light`, `color-temperature`.
