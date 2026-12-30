---
name: 3d-animation
description: "Animate 3D characters and objects — blocking, timing, arcs, polish and render delivery."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [3d, animation, cgi, motion]
    related_skills: [cgi-production, visual-effects, character-development, motion-graphics]
    category: media
    requires_toolsets: [terminal]
---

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
