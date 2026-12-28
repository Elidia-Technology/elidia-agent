---
title: "3D Animation — Animate 3D characters and objects — blocking, timing, arcs, polish and render delivery"
sidebar_label: "3D Animation"
description: "Animate 3D characters and objects — blocking, timing, arcs, polish and render delivery"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# 3D Animation

Animate 3D characters and objects — blocking, timing, arcs, polish and render delivery.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/3d-animation` |
| Path | `optional-skills/media/3d-animation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `3d`, `animation`, `cgi`, `motion` |
| Related skills | [`cgi-production`](/docs/user-guide/skills/optional/media/media-cgi-production), [`visual-effects`](/docs/user-guide/skills/optional/media/media-visual-effects), [`character-development`](/docs/user-guide/skills/bundled/media/media-character-development), [`motion-graphics`](/docs/user-guide/skills/optional/media/media-motion-graphics) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# 3D Animation

A 3D or compositing application (Blender, Autodesk Maya, SideFX Houdini, Adobe After Effects or Foundry Nuke) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps. Blender, when installed on PATH, can be run headless with `blender -b` for scripted renders.

## When to Use
- Animating a character or object for a shot.
- Taking animation from blocking to polish.
- Preparing a preview or final render of an animated shot.

Not for: rigging setup or 2D motion graphics (use `motion-graphics`).

## Procedure
1. Confirm the shot: duration, frame rate, camera, character or asset and the action beat.
2. Block key poses (contact, down, passing, up) and establish timing, arcs and weight.
3. Refine with anticipation, overlapping action, follow-through and drag.
4. Check against reference or dialogue; review in playback and from the shot camera.
5. Polish curves: clean interpolation, fix pops and gimbal or constraint issues.
6. Bake or export the animation and render a preview; verify frame range and frame rate.

## Pitfalls
- Floating or sliding feet; lock contacts to the ground.
- Linear interpolation producing robotic motion.
- Animating before the rig and camera are final.

## Verification
- Key poses and timing are listed and match the shot duration.
- Playback shows no pops or foot sliding.
- The exported frame range and frame rate match the spec.
