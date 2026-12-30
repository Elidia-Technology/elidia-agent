---
title: "Technical Drawing Documentation — Drawing documentation — BOM, revisions, change control and drawing packages"
sidebar_label: "Technical Drawing Documentation"
description: "Drawing documentation — BOM, revisions, change control and drawing packages"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Technical Drawing Documentation

Drawing documentation — BOM, revisions, change control and drawing packages.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/technical-drawing-documentation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `documentation`, `bom`, `revisions`, `change-control` |
| Related skills | [`engineering-drawing`](/docs/user-guide/skills/bundled/engineering/engineering-engineering-drawing), [`2d-cad-design`](/docs/user-guide/skills/bundled/engineering/engineering-2d-cad-design), [`3d-cad-modeling`](/docs/user-guide/skills/bundled/engineering/engineering-3d-cad-modeling), [`technical-documentation`](/docs/user-guide/skills/bundled/software-development/software-development-technical-documentation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Technical Drawing Documentation

Technical drawing documentation assembles the drawings, bill of materials (BOM), models and specifications into a controlled package that a manufacturer or another team can use. The work is part numbering, revision control and cross-checking that every document agrees with the others.

Knowledge-only: no software is required.

## When to Use
- Assembling a drawing package for a part, assembly or project.
- Creating or maintaining a bill of materials (BOM) and part numbering.
- Managing revisions, change orders and drawing release.
- Handing a package to a manufacturer or another team.

Not for: the drawing's technical content (use `engineering-drawing`), 2D drafting (use `2d-cad-design`), or general technical documentation (use `technical-documentation`).

## Procedure
1. Confirm the package scope, the standard or template, and who approves release.
2. Establish part numbers, names, descriptions and revision identifiers; use a consistent scheme.
3. Build the BOM: item numbers, quantities, materials, finishes, sources and whether each item is make or buy.
4. Collect the drawing set: assembly, detail, installation and interface drawings, plus models and specifications.
5. Record each change in a revision table with date, description, author and approval.
6. Check cross-references: drawing numbers, BOM items and part numbers must agree across every document.
7. Release the package with a clear issue status (draft, for review, released) and an archive copy.
8. Confirm the recipient can open every file and that formats match the requirement (e.g. PDF, STEP, native CAD).

## Pitfalls
- BOM quantities or part numbers not matching the drawing.
- Revisions applied to some files but not others.
- Missing units, scale or format information on the cover sheet.
- Sending native CAD files without a neutral format or a PDF.
- No record of who approved a release.
- Overwriting a released drawing without a revision.

## Verification
- Part numbers, BOM items and drawings cross-reference without contradiction.
- Every drawing has a revision table entry for the current issue.
- The package includes the required formats and a cover sheet.
- Issue status and approver are recorded.
- An archive copy of the released set exists.
