---
name: design-for-manufacturing
description: "DFM — process selection, tolerances, cost and manufacturability review."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, dfm, manufacturing, cost, assembly]
    related_skills: [mechanical-design, industrial-design, 3d-printing-design, product-design]
    category: engineering
---

# Design for Manufacturing

Design for manufacturing (DFM) reviews a part or assembly against how it will actually be produced, so that it is cheaper, faster and more reliable to make. The work is selecting a process from volume and tolerance needs, applying that process's design rules, and identifying the real cost drivers.

Knowledge-only: no software is required.

## When to Use
- Selecting a manufacturing process for a part or assembly.
- Reviewing a design for manufacturability, assembly and cost before tooling.
- Reducing part count, cost or lead time through design changes.
- Planning prototypes and the transition to production.

Not for: CAD modeling technique (use `3d-cad-modeling`), additive-specific rules (use `3d-printing-design`), or mechanical calculations (use `mechanical-design`).

## Procedure
1. Confirm the part's function, volume, material requirements, surface and tolerance needs, and target cost.
2. List candidate processes (e.g. machining, injection moulding, casting, sheet metal, additive) and compare on cost, volume, lead time, material and quality.
3. Review the design against the chosen process rules: draft angles, wall thickness, radii, holes, undercuts, parting lines, tooling access.
4. Simplify: reduce part count, use standard components, loosen tolerances that are not functional, and design for assembly.
5. Estimate cost drivers (material, machine time, tooling, finishing, yield) and identify the biggest.
6. Check assembly sequence and design for disassembly, repair and end-of-life where required.
7. Run a prototype or first-article check and compare against the drawing.
8. Record open questions for the manufacturer and what still needs tooling quotes.

## Pitfalls
- Choosing a process before knowing volume and tolerance requirements.
- Design rules from one process applied to another.
- Tight tolerances or finishes that the process cannot hold economically.
- Ignoring tooling cost and lead time for low volumes.
- Forgetting assembly direction, fastening access or serviceability.
- Treating a cost estimate as a quote without supplier confirmation.

## Verification
- Process selection is compared on stated criteria.
- Process-specific design rules are checked for the chosen process.
- Tolerances and finishes are justified by function.
- Cost drivers and estimates are labelled as estimates.
- Assembly and serviceability are reviewed.
- Open tooling and quotation questions are listed.
