---
title: "Telescope Data Interpretation — Interpret telescope data products — headers, calibration, artifacts, signal and noise"
sidebar_label: "Telescope Data Interpretation"
description: "Interpret telescope data products — headers, calibration, artifacts, signal and noise"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Telescope Data Interpretation

Interpret telescope data products — headers, calibration, artifacts, signal and noise.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/space/telescope-data-interpretation` |
| Path | `optional-skills/space/telescope-data-interpretation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `telescope`, `data-reduction`, `fits`, `calibration`, `artifacts` |
| Related skills | [`astronomical-data-analysis`](/docs/user-guide/skills/optional/space/space-astronomical-data-analysis), [`astronomy-research`](/docs/user-guide/skills/bundled/space/space-astronomy-research), [`astrophotography`](/docs/user-guide/skills/optional/space/space-astrophotography), [`medical-imaging-analysis`](/docs/user-guide/skills/optional/medical/medical-medical-imaging-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Telescope Data Interpretation

Telescope data interpretation reads instrument products correctly: what was observed, how it was calibrated, what the noise is and which features are real. The terminal toolset lets the agent inspect FITS headers, reduce images and run diagnostics.

Data products, instrument documentation and reduction software must be supplied or accessible; the agent cannot verify that a pipeline or dataset is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Deciding whether a feature in an image or spectrum is real.
- Reading FITS headers, WCS, calibration keywords and provenance.
- Diagnosing artifacts: saturation, cosmic rays, fringing, scattered light, bad pixels.
- Planning a reduction sequence or checking a pipeline's output.

Not for: statistical analysis of a sample (use `astronomical-data-analysis`), or imaging aesthetics (use `astrophotography`).

## Procedure
1. Identify the instrument, mode, exposure and calibration files.
2. Read the headers: WCS, gain, read noise, filter, airmass, time and quality flags.
3. List the reduction steps already applied and the ones missing.
4. Estimate the noise budget: photon, read, background and systematic.
5. Look for artifacts and explain their cause before calling a detection.
6. Compare with an independent observation or a reference source where possible.
7. State the confidence and what follow-up would confirm it.

## Pitfalls
- Treating a processing artifact as a source.
- Ignoring WCS errors or coordinate frame mismatches.
- Using an image without checking saturation or bad pixels.
- Assuming a pipeline's default calibration is correct for this instrument.
- Quoting a measurement without its noise estimate.

## Verification
- Instrument, mode and calibration files are identified.
- Headers and noise budget are stated.
- Artifacts are explained or ruled out.
- Detections are separated from upper limits.
- Confidence and follow-up are stated.
