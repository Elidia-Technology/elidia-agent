---
name: astronomical-data-analysis
description: "Analyse astronomical data — FITS images, spectra, light curves, catalogs and statistical inference."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astronomy, data-analysis, fits, photometry, spectroscopy]
    related_skills: [telescope-data-interpretation, astronomy-research, exoplanet-research, jupyter-live-kernel]
    category: space
    requires_toolsets: [terminal]
---

# Astronomical Data Analysis

Astronomical data analysis turns FITS images, spectra and light curves into measurements. The terminal toolset runs the user's Python (astropy, numpy, scipy, pandas) or other analysis environment.

Analysis environments and data must be provided or made accessible by the user; the agent cannot verify that a dataset, environment or script is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Reducing or analysing FITS images, spectra or light curves.
- Running photometry, astrometry or spectral fitting.
- Cross-matching catalogs and computing statistics on a sample.
- Checking a pipeline's calibration and reproducibility.

Not for: interpreting instrument data products (use `telescope-data-interpretation`), or theory (use `astrophysics-research`).

## Procedure
1. Confirm the data product, instrument, calibration state and the question.
2. Inspect headers and metadata: WCS, units, gain, read noise, exposure, filter.
3. Reduce or validate: bias, dark, flat, bad-pixel masks, cosmic-ray rejection.
4. Measure with a stated method and error model (aperture or PSF photometry, spectral extraction, periodogram).
5. Propagate uncertainties and check residuals against the noise model.
6. Validate on a known source or a synthetic input; record versions and parameters.
7. Report results with their calibration, selection and limitations.

## Pitfalls
- Ignoring header metadata or unit conventions.
- Treating correlated noise as white noise.
- Using a detection threshold that changes with the sample.
- Fitting a model without checking residuals or degeneracies.
- Not recording software versions and parameters.

## Verification
- Data product, calibration state and question are stated.
- Metadata (WCS, units, exposure) are checked.
- Uncertainties and residuals are reported.
- The method is reproducible from the recorded parameters.
- Limitations are stated.
