---
name: cgi-production
description: "Plan and run a CGI pipeline — modelling, look development, lighting, rendering and delivery."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [cgi, 3d, production, pipeline]
    related_skills: [visual-effects, 3d-animation, art-direction, film-editing]
    category: media
    requires_toolsets: [terminal]
---

# CGI Production

A 3D or compositing application (Blender, Autodesk Maya, SideFX Houdini, Adobe After Effects or Foundry Nuke) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps. Blender, when installed on PATH, can be run headless with `blender -b` for scripted renders.

## When to Use
- Planning a CGI sequence, asset or product visualisation.
- Setting up a 3D pipeline and file standards.
- Estimating render time and hardware.

Not for: 2D compositing (use `visual-effects`) or character performance animation (use `3d-animation`).

## Procedure
1. Confirm the deliverable: asset list, resolution, frame rate, render engine and delivery format.
2. Define pipeline stages: brief, concept, model, look development, rig, layout, animation, lighting, render, comp and delivery.
3. Set technical standards: units and scale, naming, texture resolution, colour management (for example ACES or OCIO) and file structure.
4. Estimate compute: render time per frame times frame count; specify hardware and render farm needs.
5. Plan review checkpoints and approvals per stage; version scenes and assets.
6. Deliver with a manifest of files, versions and known limitations.

## Pitfalls
- Starting animation before the rig and scale are locked.
- Mismatched colour management between 3D application and compositor.
- Underestimating render time and storage.

## Verification
- The asset list and pipeline stages are documented.
- Render estimates show frames, time per frame and hardware.
- The delivery manifest matches the spec.
