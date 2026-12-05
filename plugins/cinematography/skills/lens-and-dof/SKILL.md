---
name: lens-and-dof
description: Focal length feel and depth of field choices for virtual cameras (wide to tele, f-stop, focus target). This skill should be used when setting FOV, lens or blur in Blender or three.js.
metadata:
  source: adapted from arjun988/blender-skills / camera-cinematography
---

# Lens And Dof

| Feel              | Focal (35mm equiv) | Notes                   |
| ----------------- | ------------------ | ----------------------- |
| Wide establishing | 18-28 mm           | distortion, watch edges |
| Story / product   | 35-50 mm           | natural                 |
| Portrait / hero   | 85-135 mm          | compression             |
| Tele drama        | 150 mm+            | flat space              |

- Do not leave the default 50 mm on every shot; choose by intent.
- Set sensor size and aspect to the delivery format first; FOV depends on them.
- DoF: focus on the primary subject (use a target empty). Shallow for hero shots, deeper for environments.
- Do not animate FOV wildly unless it is a motivated effect (see dolly-zoom).
- Longer lens compresses depth and makes parallax weaker; wider lens exaggerates it.

Pairs with: `camera-movement`, `shot-size`, `depth-layers`.
Chains: see `shot-recipes`.
