---
name: easing-by-role
description: Pick easing and duration by the role of the animation (entrance, exit, in-place change, emphasis, stagger). This skill should be used for any UI, text or object motion in code.
metadata:
  source: adapted from videozero/skills / animation-basics
---

# Easing By Role

| Role            | Easing                                | Duration                                  |
| --------------- | ------------------------------------- | ----------------------------------------- |
| Entrance        | ease-out (easeOutCubic)               | 0.3-0.5 s                                 |
| Exit            | ease-in (easeInCubic)                 | 0.2-0.3 s                                 |
| In-place change | ease-in-out                           | 0.3-0.8 s                                 |
| Emphasis        | ease-out with overshoot (easeOutBack) | 0.2-0.3 s                                 |
| Stagger         | -                                     | 40-80 ms per word, 100-150 ms per element |

- Do not fade opacity alone for an entrance; pair it with a transform (rise, scale or masked reveal). No entrance beyond about 0.8 s.
- Swap icons or SVGs at the 50% mark of a quick ease-in-out, where motion is fastest and the change least visible.
- Use arcs for movement under gravity.

Pairs with: `enter-exit-direction`, `timing-frames`, `camera-movement`.
Chains: see `shot-recipes`.
