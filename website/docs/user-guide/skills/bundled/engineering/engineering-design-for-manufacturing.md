---
title: "Design For Manufacturing — DFM — process selection, tolerances, cost and manufacturability review"
sidebar_label: "Design For Manufacturing"
description: "DFM — process selection, tolerances, cost and manufacturability review"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Design For Manufacturing

DFM — process selection, tolerances, cost and manufacturability review.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/design-for-manufacturing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `dfm`, `manufacturing`, `cost`, `assembly` |
| Related skills | [`mechanical-design`](/docs/user-guide/skills/bundled/engineering/engineering-mechanical-design), [`industrial-design`](/docs/user-guide/skills/bundled/engineering/engineering-industrial-design), [`3d-printing-design`](/docs/user-guide/skills/optional/engineering/engineering-3d-printing-design), [`product-design`](/docs/user-guide/skills/bundled/engineering/engineering-product-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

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
