---
title: "3D Printing Design — Design for additive manufacturing — orientation, supports, tolerances and slicing"
sidebar_label: "3D Printing Design"
description: "Design for additive manufacturing — orientation, supports, tolerances and slicing"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# 3D Printing Design

Design for additive manufacturing — orientation, supports, tolerances and slicing.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/3d-printing-design` |
| Path | `optional-skills/engineering/3d-printing-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `3d-printing`, `additive`, `slicing`, `design` |
| Related skills | [`design-for-manufacturing`](/docs/user-guide/skills/bundled/engineering/engineering-design-for-manufacturing), [`3d-cad-modeling`](/docs/user-guide/skills/bundled/engineering/engineering-3d-cad-modeling), [`mechanical-design`](/docs/user-guide/skills/bundled/engineering/engineering-mechanical-design), [`industrial-design`](/docs/user-guide/skills/bundled/engineering/engineering-industrial-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# 3D Printing Design

Slicing software (e.g. Cura, PrusaSlicer, Bambu Studio or OrcaSlicer) and a printer or material profile must be supplied by the user; the agent cannot verify that a slicer, printer or profile is installed — confirm with the user before giving machine-specific settings.

## When to Use
- Designing a part to be 3D printed (FDM, SLA, SLS or metal).
- Choosing print orientation, supports and layer settings.
- Setting tolerances for printed fits, holes and mating parts.
- Preparing a model for slicing and estimating print time or material.

Not for: general manufacturability review (use `design-for-manufacturing`), CAD modeling technique (use `3d-cad-modeling`), or machining design (use `mechanical-design`).

## Procedure
1. Confirm the process (FDM, SLA, SLS, MJF or metal), material, printer, nozzle or layer size and the part's function.
2. Check wall thickness, overhang angle and minimum feature size against the process and material.
3. Choose a print orientation that puts the largest or most critical face on the bed, minimises supports and aligns layers with the main load.
4. Add holes, slots and clearance from the printer's capability (e.g. holes print undersize); plan post-processing (drilling, reaming, sanding).
5. Split the part if needed and design joints (dowels, pins, snap fits) with appropriate clearance.
6. Slice the model, inspect the layer preview for thin walls, unsupported areas and gaps, and record print time and material.
7. Print a test coupon or small feature to verify fit and tolerance before the full part.
8. Measure the printed part against the drawing and adjust the model or settings.

## Pitfalls
- Designing sharp internal corners that concentrate stress or cannot be printed cleanly.
- Ignoring anisotropic strength: layer lines are weaker than the in-plane direction.
- Expecting injection-moulding tolerances from a printer.
- Printing holes at nominal size without allowing for shrinkage or elephant foot.
- Large flat overhangs or bridges without support.
- Using a generic material profile without confirming the filament or resin.

## Verification
- Process, material and printer profile are confirmed with the user.
- Overhang, wall thickness and feature size are checked against the process.
- Orientation, supports and layer settings are recorded with the reason.
- Clearance and tolerance values account for the printer.
- A test print was measured and the model or settings adjusted.
