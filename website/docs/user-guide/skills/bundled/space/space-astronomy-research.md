---
title: "Astronomy Research — Plan and appraise observational astronomy research — targets, surveys, catalogs and evidence"
sidebar_label: "Astronomy Research"
description: "Plan and appraise observational astronomy research — targets, surveys, catalogs and evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Astronomy Research

Plan and appraise observational astronomy research — targets, surveys, catalogs and evidence.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/astronomy-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astronomy`, `research`, `observations`, `surveys`, `catalogs` |
| Related skills | [`astrophysics-research`](/docs/user-guide/skills/bundled/space/space-astrophysics-research), [`celestial-mechanics`](/docs/user-guide/skills/bundled/space/space-celestial-mechanics), [`telescope-data-interpretation`](/docs/user-guide/skills/optional/space/space-telescope-data-interpretation), [`arxiv`](/docs/user-guide/skills/bundled/research/research-arxiv) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Astronomy Research

Observational astronomy starts from the sky: what is observable, with which instrument, and how the measurement is calibrated. This skill covers research design and literature appraisal across optical, infrared, radio, X-ray and space-based observatories.

Knowledge-only: no software is required.

## When to Use
- Framing an observational astronomy research question or proposal.
- Selecting surveys, catalogs and archives for a target or population.
- Appraising published observations for calibration, completeness and systematics.
- Planning an observing run or a follow-up programme.

Not for: orbital and coordinate calculations (use `celestial-mechanics`), analysis of FITS data (use `astronomical-data-analysis`), or physical interpretation (use `astrophysics-research`).

## Procedure
1. State the science question, target class, wavelength regime and required sensitivity.
2. Identify the relevant surveys and archives — e.g. Gaia, SDSS, Pan-STARRS, ZTF, Rubin/LSST, 2MASS, WISE, radio and X-ray archives — and check coverage, depth and epoch.
3. Check the literature through ADS and arXiv; record identifiers (DOI, arXiv ID, ADS bibcode) for every claim.
4. Assess observability: coordinates, altitude, airmass, season, lunar phase, seeing, weather and instrument availability.
5. Review calibration: photometric and astrometric standards, flux calibration, extinction, background subtraction and completeness limits.
6. Separate detection from measurement; state signal-to-noise, selection effects and upper limits.
7. Summarise the evidence, the gaps and the observations that would resolve them.

## Pitfalls
- Confusing a catalog entry with a confirmed detection; many entries are candidates.
- Ignoring selection effects, Malmquist bias and survey incompleteness.
- Treating a single epoch or filter as a physical measurement.
- Quoting a figure without checking the source's calibration or unit system.
- Resolving a source by name alone instead of by coordinates, which can match several objects.

## Verification
- Every claim is tied to a named survey, catalog or paper with its identifier.
- Coordinates, epoch and wavelength are stated for each measurement.
- Selection effects, calibration and systematics are discussed.
- Upper limits are reported as limits, not as detections.
- The knowledge-only statement is included.
