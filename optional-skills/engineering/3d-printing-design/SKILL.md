---
name: 3d-printing-design
description: "Design for additive manufacturing — orientation, supports, tolerances and slicing."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, 3d-printing, additive, slicing, design]
    related_skills: [design-for-manufacturing, 3d-cad-modeling, mechanical-design, industrial-design]
    category: engineering
    requires_toolsets: [terminal]
---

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
