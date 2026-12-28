---
name: visual-effects
description: "Plan and execute VFX — shot breakdown, tracking, compositing, cleanup and delivery."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [vfx, compositing, post-production, film]
    related_skills: [cgi-production, color-grading, film-editing, 3d-animation]
    category: media
    requires_toolsets: [terminal]
---

# Visual Effects

A 3D or compositing application (Blender, Autodesk Maya, SideFX Houdini, Adobe After Effects or Foundry Nuke) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps. Blender, when installed on PATH, can be run headless with `blender -b` for scripted renders.

## When to Use
- Breaking down a shot list into VFX work.
- Planning plates, tracking or cleanup.
- Briefing a compositor or VFX vendor.

Not for: creating 3D assets (use `cgi-production`) or grading (use `color-grading`).

## Procedure
1. Break the shot list into VFX shots and classify each: cleanup, screen replacement, set extension, keying, tracking, simulation.
2. Specify plate requirements: resolution, frame rate, lens information, tracking markers, clean plates and HDR where needed.
3. Plan compositing: matchmove or track, roto, key, integration, relighting, grain and colour match.
4. Write a shot brief with elements, references and approval stages (clay, comp, final).
5. Set review checkpoints and version naming; keep project files.
6. Review the final comp in motion and against adjacent shots for continuity.

## Pitfalls
- Missing clean plates or tracking data; lock the plate before shooting where possible.
- Mismatched grain, lens distortion or colour between plate and CG.
- Approving a comp from a single still instead of in motion.

## Verification
- Every VFX shot has a breakdown, plate requirements and approval stages.
- The final comp is reviewed in motion and against adjacent shots.
- Deliverables match the delivery spec.
