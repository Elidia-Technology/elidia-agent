---
title: "Cad Automation — CAD automation — scripts, API calls, parametric exports and batch drawing tasks"
sidebar_label: "Cad Automation"
description: "CAD automation — scripts, API calls, parametric exports and batch drawing tasks"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Cad Automation

CAD automation — scripts, API calls, parametric exports and batch drawing tasks.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/cad-automation` |
| Path | `optional-skills/engineering/cad-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `cad`, `automation`, `scripting`, `python` |
| Related skills | [`parametric-modeling`](/docs/user-guide/skills/optional/engineering/engineering-parametric-modeling), [`autocad-drafting`](/docs/user-guide/skills/optional/engineering/engineering-autocad-drafting), [`2d-cad-design`](/docs/user-guide/skills/bundled/engineering/engineering-2d-cad-design), [`3d-cad-modeling`](/docs/user-guide/skills/bundled/engineering/engineering-3d-cad-modeling) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# CAD Automation

Scripting tools (OpenSCAD, FreeCAD's Python API, AutoCAD scripts or DXF libraries such as ezdxf) must be installed by the user; the agent cannot verify that a CAD application, API or Python package is available — confirm with the user before giving tool-specific commands.

## When to Use
- Generating or editing CAD geometry or drawings from a script.
- Batch-exporting models, drawings or BOMs from a CAD tool.
- Building a parametric generator for repeated parts or a configurator.
- Automating repetitive drafting tasks in AutoCAD or a compatible application.

Not for: interactive modeling (use `3d-cad-modeling`), parametric design inside a CAD application (use `parametric-modeling`), or AutoCAD command workflow (use `autocad-drafting`).

## Procedure
1. Confirm the CAD application, its scripting interface, version and what the output must be.
2. Describe the geometry or drawing as data: parameters, loops and rules, before writing code.
3. Write the script in small steps: build geometry, set metadata, export, then verify each step's output.
4. For OpenSCAD, use modules and variables; for FreeCAD, use the Part or Part Design Python API and recompute before export.
5. For AutoCAD, test scripts or AutoLISP on a copy and record the commands; use `-PLOT` or `accoreconsole` for batch plotting when the platform supports it.
6. Validate output files (open the STEP, DXF or DWG and check units, dimensions and entities) rather than trusting exit codes.
7. Version the script and record the input parameters alongside the generated files.
8. Handle errors explicitly: fail with a clear message rather than producing an empty or partial file.

## Pitfalls
- Writing a script against a different CAD version or API than the user has.
- Assuming a zero exit code means valid geometry or a valid file.
- Hard-coding absolute paths or machine-specific settings.
- Generating non-deterministic output that is hard to compare or review.
- Leaving partial output files when the script fails partway.
- Overwriting source CAD files instead of writing new outputs.

## Verification
- CAD application, version and scripting interface are confirmed.
- Script inputs and parameters are documented.
- Generated files were opened and checked for units, geometry and metadata.
- Errors produce a clear failure instead of partial output.
- The script and parameters are stored for reproducibility.
