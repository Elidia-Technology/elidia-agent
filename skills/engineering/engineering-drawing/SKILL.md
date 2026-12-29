---
name: engineering-drawing
description: "Engineering drawings — projections, views, GD&T, tolerances and standards."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, drawing, gd-t, tolerances, standards]
    related_skills: [2d-cad-design, mechanical-design, technical-drawing-documentation, design-for-manufacturing]
    category: engineering
---

# Engineering Drawing

An engineering drawing defines a part or assembly precisely enough to make and inspect it. The work is choosing views, dimensioning from defined datums, applying geometric tolerances that match the function, and checking the result against a stated standard.

Knowledge-only: no software is required.

## When to Use
- Creating or reviewing an engineering drawing for a part or assembly.
- Specifying dimensions, tolerances, surface finish and geometric tolerances.
- Checking a drawing against ISO or ASME drawing standards.
- Reading a supplier drawing or preparing one for quotation.

Not for: 2D CAD software workflow (use `2d-cad-design`), tolerance design from function (use `mechanical-design`), or drawing package management (use `technical-drawing-documentation`).

## Procedure
1. Confirm the drawing standard and edition (e.g. ISO 128 / ISO 1101 or ASME Y14.5), units and projection (first- or third-angle).
2. Select the views: principal, projected and auxiliary views, with section views where internal features matter.
3. Dimension from a clear datum scheme; dimension each feature once and avoid double dimensioning.
4. Specify general tolerances and then add individual tolerances only where the function needs them.
5. Apply geometric dimensioning and tolerancing (GD&T) symbols with datums, material condition modifiers and a tolerance zone that matches the function.
6. Specify surface finish, edge breaks, heat treatment and other notes; reference standards by number.
7. Complete the title block, revision table, material and finish fields and any notes.
8. Check the drawing against the standard checklist and the 3D model.

## Pitfalls
- Mixing first-angle and third-angle projection on the same drawing.
- Specifying GD&T symbols without a datum reference frame or with the wrong modifier.
- Over-tolerancing so the part is needlessly expensive.
- Missing or contradictory notes.
- Referencing a standard without its edition.
- Drawing details that differ from the model of record.

## Verification
- Standard, edition, units and projection are stated.
- Views and sections are sufficient and consistent.
- Each feature is dimensioned once from defined datums.
- GD&T frames are complete and match the functional requirement.
- The title block, revisions, material and notes are complete.
- The drawing matches the model and was checked against a standard checklist.
