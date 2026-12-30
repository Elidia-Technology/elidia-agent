---
name: astrophysics-research
description: "Theory and physical interpretation in astrophysics — radiation, plasmas, compact objects and evidence."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astrophysics, theory, radiation, plasmas, compact-objects]
    related_skills: [astronomy-research, cosmology-research, stellar-evolution-research, arxiv]
    category: space
---

# Astrophysics Research

Astrophysics turns observations into physics. This skill covers order-of-magnitude reasoning, radiative processes, fluid and plasma physics, compact objects, gravitational-wave and high-energy astrophysics, and the statistical inference that ties models to data.

Knowledge-only: no software is required.

## When to Use
- Interpreting spectra, light curves or images with a physical model.
- Estimating orders of magnitude — luminosity, temperature, energy budget, timescale.
- Researching accretion, jets, gravitational waves or cosmic rays.
- Appraising the assumptions and uncertainties of an astrophysical model.

Not for: observational planning and catalogs (use `astronomy-research`), stellar evolution specifically (use `stellar-evolution-research`), or cosmological parameters (use `cosmology-research`).

## Procedure
1. Write the physical question and the observable it predicts.
2. Convert data to physical units explicitly: flux, luminosity, magnitude systems, cgs and SI.
3. Identify the dominant emission or transport process — blackbody, synchrotron, bremsstrahlung, inverse Compton, line emission — and the regime that applies.
4. Apply conservation laws and scaling relations, carrying units through every step.
5. State the model's assumptions (geometry, equilibrium, optical depth, magnetic field) and where they break.
6. Compare with independent evidence: other wavelengths, time variability, population statistics.
7. Report measurement, distance and model uncertainties separately.

## Pitfalls
- Mixing magnitude systems or flux units without conversion.
- Treating a distance estimate as exact; luminosity scales as distance squared.
- Applying a scaling relation outside the sample it was fitted on.
- Ignoring optical depth, beaming or relativistic effects.
- Presenting a model fit without its degeneracies.

## Verification
- Units are carried through and converted explicitly.
- Every physical assumption is stated and tested against the data.
- Uncertainties separate measurement, distance and model contributions.
- Independent evidence is cited with identifiers.
- The knowledge-only statement is included.
