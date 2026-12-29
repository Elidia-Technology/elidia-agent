---
name: autocad-drafting
description: "AutoCAD drafting — command workflow, layers, blocks, layouts and plotting."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, autocad, cad, drafting, dwg]
    related_skills: [2d-cad-design, engineering-drawing, cad-automation, technical-drawing-documentation]
    category: engineering
    requires_toolsets: [terminal]
---

# AutoCAD Drafting

AutoCAD (or a DWG-compatible application) must be installed by the user; the agent cannot verify that a licensed desktop application is installed — confirm with the user before giving application-specific steps. AutoCAD for Windows can run scripts headless through `accoreconsole`; the macOS build does not provide it, so confirm the platform first.

## When to Use
- Drafting or editing a drawing in AutoCAD or a DWG-compatible application.
- Organizing layers, blocks, layouts and plot styles for a drawing set.
- Cleaning up or auditing an existing DWG file.
- Writing command scripts or AutoLISP for repetitive drafting tasks.

Not for: general 2D drafting method (use `2d-cad-design`), scripting across CAD tools (use `cad-automation`), or drawing standards (use `engineering-drawing`).

## Procedure
1. Confirm the AutoCAD version and platform, units, drawing template and plot requirement.
2. Set the drawing up with the template: layers, linetypes, text and dimension styles, and title block.
3. Use command-line input or scripts for repeatable edits; record the commands so the change can be reproduced.
4. Place repeated symbols and standard parts as blocks from a shared library; purge unused definitions.
5. Annotate in model or paper space as the template requires, using annotative scaling or layout viewport scales.
6. Set up layouts with viewports at the correct scale and plot styles; test-plot to PDF.
7. Run AUDIT and PURGE, check the layer list and fix errors before saving.
8. Save in the required DWG version and export PDF or DXF if the recipient needs them.

## Pitfalls
- Drawing on layer 0 and relying on object properties instead of layer settings.
- Non-uniform viewport scales or annotation that does not scale with the viewport.
- Importing blocks that bring unused layers and styles into the drawing.
- Editing geometry in paper space instead of model space.
- Saving to an older DWG version without checking compatibility.
- Running a script without checking the active drawing and undo state.

## Verification
- Template, units and plot style are confirmed.
- Layers and blocks follow the drawing standard.
- Layouts plot to PDF at the correct scale with legible annotation.
- AUDIT reports no errors and the drawing was purged.
- Files are saved in the required formats and versions.
