---
title: "Color Grading — Grade film and video — primary correction, shot matching, looks and LUTs — in a grading app or FFmpeg"
sidebar_label: "Color Grading"
description: "Grade film and video — primary correction, shot matching, looks and LUTs — in a grading app or FFmpeg"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Color Grading

Grade film and video — primary correction, shot matching, looks and LUTs — in a grading app or FFmpeg.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/color-grading` |
| Path | `optional-skills/media/color-grading` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `film`, `color`, `post-production`, `grading` |
| Related skills | [`cinematography`](/docs/user-guide/skills/bundled/media/media-cinematography), [`lighting-design`](/docs/user-guide/skills/bundled/media/media-lighting-design), [`film-editing`](/docs/user-guide/skills/optional/media/media-film-editing), [`visual-effects`](/docs/user-guide/skills/optional/media/media-visual-effects) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Color Grading

The `ffmpeg` command-line tool must be installed and on PATH for the CLI steps (the skill declares it as a prerequisite and the skill catalogue checks it). A desktop editing or design application (DaVinci Resolve, Adobe Premiere Pro, Final Cut Pro, Adobe After Effects or similar) must be installed by the user for interactive work; the agent cannot verify that a GUI application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Matching shots within a scene or across scenes.
- Creating a look or applying a LUT.
- Fixing exposure, white balance or colour problems.

Not for: lighting the scene (use `lighting-design`) or cutting the edit (use `film-editing`).

## Procedure
1. Confirm the delivery spec (colour space, gamma, bit depth, codec) and the source footage format.
2. Normalise the image: white balance, exposure and contrast, checking scopes (waveform, vectorscope).
3. Match shots within each scene using a reference shot; fix skin tones first.
4. Apply the look (LUT or custom curves) and adjust intensity; review on a calibrated display.
5. Check broadcast or legal limits if required and verify with scopes.
6. Export graded masters in the required format and keep the project and node tree.

## Pitfalls
- Grading on an uncalibrated display.
- Clipping highlights or over-saturating; check scopes rather than eyes alone.
- Applying a LUT without the matching input colour space.

## Verification
- Scopes confirm legal levels and balanced skin tones.
- Every shot in a scene is matched to the reference.
- Export format, bit depth and colour space match the spec.
