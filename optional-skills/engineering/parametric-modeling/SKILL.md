---
name: parametric-modeling
description: "Parametric CAD — sketches, constraints, parameters, configurations and rebuilds."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, cad, parametric, constraints, configurations]
    related_skills: [3d-cad-modeling, cad-automation, mechanical-design, 2d-cad-design]
    category: engineering
    requires_toolsets: [terminal]
---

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
