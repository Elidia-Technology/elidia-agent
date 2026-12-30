---
title: "Astrophotography — Astrophotography — planning, acquisition, calibration frames, stacking and post-processing"
sidebar_label: "Astrophotography"
description: "Astrophotography — planning, acquisition, calibration frames, stacking and post-processing"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Astrophotography

Astrophotography — planning, acquisition, calibration frames, stacking and post-processing.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/space/astrophotography` |
| Path | `optional-skills/space/astrophotography` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astrophotography`, `imaging`, `stacking`, `calibration`, `telescopes` |
| Related skills | [`telescope-data-interpretation`](/docs/user-guide/skills/optional/space/space-telescope-data-interpretation), [`astronomy-research`](/docs/user-guide/skills/bundled/space/space-astronomy-research), [`astronomical-data-analysis`](/docs/user-guide/skills/optional/space/space-astronomical-data-analysis), [`commercial-photography`](/docs/user-guide/skills/optional/media/media-commercial-photography) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Astrophotography

Astrophotography is a data problem as much as an imaging one: plan the target, acquire calibrated frames, stack them and process the result without inventing detail. The terminal toolset lets the agent run stacking and processing software (e.g. Siril, DeepSkyStacker, PixInsight, Python) and inspect files.

Software, camera, mount and location details must be supplied by the user; the agent cannot verify that an application, driver or location is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Planning a deep-sky, lunar, planetary or solar imaging session.
- Choosing exposure, gain, offset, dithering and calibration frames.
- Stacking and processing lights with calibration frames.
- Diagnosing tracking, guiding or focusing problems.

Not for: scientific measurement of a dataset (use `astronomical-data-analysis`), or telescope reduction diagnostics (use `telescope-data-interpretation`).

## Procedure
1. Confirm the target, location, date, equipment and light-pollution level.
2. Check observability: altitude, moon phase, seeing, transparency and weather.
3. Choose exposure and gain for the sky background and read noise; plan dithering.
4. Capture calibration frames — bias, dark and flat — matching the lights.
5. Stack with outlier rejection and align on stars; check registration and star shape.
6. Process conservatively: gradient removal, colour calibration, stretching and noise reduction without fabricating structure.
7. Record the workflow and equipment so the result is reproducible.

## Pitfalls
- Stretching or sharpening until noise looks like detail.
- Using mismatched calibration frames (temperature, exposure, filter).
- Ignoring moon, light pollution or dew.
- Guiding errors that show as elongated stars.
- Looking at the Sun without a certified solar filter — this is dangerous.

## Verification
- Target, location, date and equipment are recorded.
- Calibration frames match the lights.
- Stacking and processing steps are reproducible.
- Noise and artifacts are checked before judging detail.
- Safety warnings for solar imaging are stated.
