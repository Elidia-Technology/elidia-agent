---
title: "Mechanical Design — Mechanical design — load paths, fits, tolerances, materials and mechanisms"
sidebar_label: "Mechanical Design"
description: "Mechanical design — load paths, fits, tolerances, materials and mechanisms"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Mechanical Design

Mechanical design — load paths, fits, tolerances, materials and mechanisms.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/mechanical-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `mechanical`, `mechanics`, `tolerances`, `materials` |
| Related skills | [`engineering-drawing`](/docs/user-guide/skills/bundled/engineering/engineering-engineering-drawing), [`3d-cad-modeling`](/docs/user-guide/skills/bundled/engineering/engineering-3d-cad-modeling), [`design-for-manufacturing`](/docs/user-guide/skills/bundled/engineering/engineering-design-for-manufacturing), [`structural-design-research`](/docs/user-guide/skills/bundled/engineering/engineering-structural-design-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Mechanical Design

Mechanical design sizes and specifies machine elements, mechanisms and enclosures so they carry their loads, assemble correctly and last their service life. The work is tracing the load path, choosing materials and standard parts from cited data, and deriving fits and tolerances from function.

Knowledge-only: no software is required.

## When to Use
- Designing a machine element, mechanism or enclosure and defining its interfaces.
- Choosing materials, fits and tolerances for a part that must assemble and function.
- Reviewing a design for load capacity, failure modes or serviceability.
- Selecting standard components such as bearings, fasteners, springs or seals.

Not for: structural building analysis and codes (use `structural-design-research`), 3D modeling technique (use `3d-cad-modeling`), or manufacturing process selection (use `design-for-manufacturing`).

## Procedure
1. Define the function, loads, duty cycle, environment and life requirement of the assembly.
2. Sketch the load path and identify the critical sections, joints and failure modes (yield, fatigue, buckling, wear).
3. Select materials from stated property and availability data; record the source and the conditions the properties apply to.
4. Size components with the applicable design factor or standard, showing the calculation rather than only the result.
5. Define fits and tolerances from the function: clearance for motion, interference for retention, transition where alignment matters.
6. Select standard components from catalogue data and confirm their ratings and mounting.
7. Check assembly, adjustment, lubrication and service access.
8. Review the design against the failure modes and record what remains to be tested or verified.

## Pitfalls
- Sizing from a single load case and ignoring fatigue, shock or off-axis loads.
- Treating a catalogue rating as valid outside its stated speed, load or temperature range.
- Specifying tolerances tighter than the process can hold or the function needs.
- Assuming a standard part exists at the required size or material without checking.
- Ignoring thermal expansion, misalignment or vibration.
- Quoting a material property without its condition, direction or test standard.

## Verification
- Loads, duty cycle and environment are stated.
- The calculation shows inputs, assumptions, formula and result.
- Materials and standard parts cite a source and are checked against availability.
- Fits and tolerances follow from the function and the process.
- Failure modes are reviewed and open tests are listed.
