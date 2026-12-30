---
name: 2d-cad-design
description: "2D CAD drafting — views, layers, dimensions, blocks and drawing sheets."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, cad, 2d, drafting, drawings]
    related_skills: [autocad-drafting, engineering-drawing, technical-drawing-documentation, architectural-drafting]
    category: engineering
---

# 2D CAD Design

2D CAD turns a part, building or assembly into a dimensioned drawing set that can be manufactured or reviewed. The work is choosing the right views, defining every feature once, and keeping layers, text and dimensions consistent across the sheet.

Knowledge-only: no software is required.

## When to Use
- Producing 2D manufacturing or construction drawings from a 3D model or sketch.
- Setting up layers, line weights, text styles and dimension styles for a drawing set.
- Editing or cleaning up an existing DWG or DXF drawing.
- Preparing detail and section views for review or fabrication.

Not for: 3D solid modeling (use `3d-cad-modeling`), GD&T and drawing standards (use `engineering-drawing`), or drawing package management (use `technical-drawing-documentation`).

## Procedure
1. Confirm the units, scale, sheet size, projection convention and the standard the drawing must follow.
2. Set up the drawing template: layers by discipline and line weight, text and dimension styles, title block and revision table.
3. Choose the views needed to describe the part or assembly: plan, elevation, section and detail views at the stated scale.
4. Draw geometry at true size in model space and annotate in paper space; avoid scaling the geometry itself.
5. Add dimensions that define each feature once, using the drawing's tolerance scheme rather than redundant or over-constrained dimensions.
6. Use blocks for repeated symbols, fasteners and standard parts so edits propagate.
7. Check line weights, hatching, text height, arrowheads and layer states before issuing.
8. Plot or export a PDF and compare it against the checklist on the sheet.

## Pitfalls
- Scaling geometry in model space instead of setting the viewport scale.
- Dimensioning the same feature in two views, or leaving a feature undimensioned.
- Mixing units or drawing on the wrong layer so lines do not plot.
- Overlapping text, dimensions and hatching that hide the geometry.
- Editing a block instance's geometry in place instead of editing the block definition.
- Forgetting the revision table entry when a drawing changes.

## Verification
- Units, scale, sheet size and projection convention are stated on the drawing.
- Every feature is defined once, with no redundant or missing dimensions.
- Layers, line weights and text heights match the template.
- Blocks and symbols come from the standard library or are defined once.
- The plotted PDF is checked for legible text, correct line weights and a complete title block.
