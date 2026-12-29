---
title: "Parametric Modeling — Parametric CAD — sketches, constraints, parameters, configurations and rebuilds"
sidebar_label: "Parametric Modeling"
description: "Parametric CAD — sketches, constraints, parameters, configurations and rebuilds"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Parametric Modeling

Parametric CAD — sketches, constraints, parameters, configurations and rebuilds.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/parametric-modeling` |
| Path | `optional-skills/engineering/parametric-modeling` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `cad`, `parametric`, `constraints`, `configurations` |
| Related skills | [`3d-cad-modeling`](/docs/user-guide/skills/bundled/engineering/engineering-3d-cad-modeling), [`cad-automation`](/docs/user-guide/skills/optional/engineering/engineering-cad-automation), [`mechanical-design`](/docs/user-guide/skills/bundled/engineering/engineering-mechanical-design), [`2d-cad-design`](/docs/user-guide/skills/bundled/engineering/engineering-2d-cad-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Parametric Modeling

Parametric CAD software (e.g. FreeCAD, Fusion 360, Onshape, SolidWorks or Creo) must be installed or accessible by the user; the agent cannot verify that a CAD application or licence is available — confirm with the user before giving tool-specific steps. FreeCAD can be driven from the terminal through `freecadcmd` when installed.

## When to Use
- Building a model whose dimensions and features must be driven by parameters.
- Creating configurations or variants of a part from one model.
- Fixing a model that fails to rebuild or behaves unpredictably when edited.
- Setting up a model for automated regeneration or export.

Not for: basic 3D modeling concepts (use `3d-cad-modeling`), scripting CAD applications (use `cad-automation`), or design calculations (use `mechanical-design`).

## Procedure
1. Identify the driving dimensions and the design intent: what must change together and what must stay fixed.
2. Name and organize parameters (spreadsheet, parameter table or variables) with units and ranges.
3. Build sketches that are fully constrained to the origin and datums; use construction geometry and equations for relationships.
4. Order features so each depends only on stable references; avoid attaching sketches to faces that later move.
5. Use configurations or variants for sizes that share the same design intent.
6. Test rebuilds at the extremes of each parameter range and fix broken references.
7. Export the model and verify that every configuration regenerates without errors.

## Pitfalls
- Attaching sketches to faces that move or change topology when parameters change.
- Over-constraining sketches or leaving dimensions driven by accident.
- Using the same name for a parameter and a driving dimension, or mixing units.
- Creating a separate model for each variant instead of one parameterized model.
- Changing the order of features and breaking downstream references.
- Assuming a rebuild succeeded without checking for errors.

## Verification
- Design intent and parameter ranges are documented.
- Sketches are fully constrained and named.
- Features reference stable datums.
- The model rebuilds cleanly at the range extremes.
- Configurations or variants export correctly.
