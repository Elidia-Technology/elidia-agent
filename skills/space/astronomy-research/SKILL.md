---
name: astronomy-research
description: "Plan and appraise observational astronomy research — targets, surveys, catalogs and evidence."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astronomy, research, observations, surveys, catalogs]
    related_skills: [astrophysics-research, celestial-mechanics, telescope-data-interpretation, arxiv]
    category: space
---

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
