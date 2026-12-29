---
title: "3D Cad Modeling — 3D CAD modeling — features, sketches, assemblies and design intent"
sidebar_label: "3D Cad Modeling"
description: "3D CAD modeling — features, sketches, assemblies and design intent"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# 3D Cad Modeling

3D CAD modeling — features, sketches, assemblies and design intent.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/3d-cad-modeling` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `cad`, `3d`, `modeling`, `assemblies` |
| Related skills | [`parametric-modeling`](/docs/user-guide/skills/optional/engineering/engineering-parametric-modeling), [`2d-cad-design`](/docs/user-guide/skills/bundled/engineering/engineering-2d-cad-design), [`mechanical-design`](/docs/user-guide/skills/bundled/engineering/engineering-mechanical-design), [`design-for-manufacturing`](/docs/user-guide/skills/bundled/engineering/engineering-design-for-manufacturing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# 3D CAD Modeling

3D CAD modeling builds a part or assembly as solid or surface geometry that can be edited, drawn and exported. The work is choosing features and references that match how the part is made and how it will change, so the model stays reliable when dimensions move.

Knowledge-only: no software is required.

## When to Use
- Building a 3D part or assembly from a sketch, 2D drawing or specification.
- Deciding how to structure features, sketches and constraints for a part that will be edited later.
- Checking a model for interference, fit or manufacturability before release.
- Preparing a model for drawing generation, simulation or export.

Not for: 2D drafting (use `2d-cad-design`), history-based parameters and configurations (use `parametric-modeling`), or tolerance and fit design (use `mechanical-design`).

## Procedure
1. Confirm the units, coordinate system, envelope, interfaces and manufacturing process before modeling.
2. Choose a modeling approach: solid features (extrude, revolve, sweep, loft) or surface modeling, and record the reason.
3. Build a fully constrained base sketch on the primary datum; constrain to the origin and datums rather than to arbitrary edges.
4. Model features in an order that matches how the part is made and how it may change; name features and sketches clearly.
5. Add fillets, chamfers, shells and patterns where the design needs them, after the main form is stable.
6. For assemblies, define mating constraints and check for interference and degrees of freedom; make components the right part or sub-assembly.
7. Check mass properties, wall thickness and draft where the process requires it.
8. Export the drawing, STEP or mesh from the released model and verify the export against the model.

## Pitfalls
- Sketching on faces that may move later instead of on datums, creating fragile parent-child links.
- Over-constraining or under-constraining sketches.
- Modeling a single solid for an assembly that should be separate parts.
- Leaving fillets and chamfers until the end when they depend on features that later change.
- Mixing units or using an arbitrary origin so the model cannot be reused.
- Exporting a mesh or STEP without checking scale, orientation and units.

## Verification
- Units, origin and datums are defined and documented.
- Sketches are fully constrained and features are named.
- Assemblies have defined mates and no unintended interference.
- Mass properties, wall thickness and draft meet the stated requirements.
- Exports were reopened and checked for scale, units and completeness.
