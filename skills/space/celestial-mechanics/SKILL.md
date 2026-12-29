---
name: celestial-mechanics
description: "Two-body and N-body celestial mechanics — orbits, coordinates, time scales and ephemerides."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astronomy, celestial-mechanics, orbits, coordinates, ephemerides]
    related_skills: [orbital-mechanics, astronomy-research, exoplanet-research, planetary-science]
    category: space
---

# Celestial Mechanics

Celestial mechanics describes the motion of natural bodies. This skill covers the two-body problem, Keplerian elements, coordinate frames, time scales, perturbations and ephemeris use.

Knowledge-only: no software is required.

## When to Use
- Converting between orbital elements, positions and velocities.
- Working with coordinate frames (equatorial, ecliptic, galactic) and time scales (UTC, TT, TDB, JD, MJD).
- Estimating perturbations: J2, third-body effects, resonances, precession and nutation.
- Interpreting or producing ephemerides for planets, moons, asteroids or exoplanets.

Not for: spacecraft manoeuvre design (use `orbital-mechanics`), or observational planning (use `astronomy-research`).

## Procedure
1. State the bodies, masses, epoch and reference frame.
2. Choose the model — two-body Kepler, restricted three-body or N-body — and justify it.
3. Solve the two-body problem: vis-viva, orbital elements from state vectors and the inverse.
4. Apply time-scale conversions and frame rotations; state the convention (IAU, J2000, ICRF).
5. Add perturbations in order of size and estimate their effect on the quantities of interest.
6. Check against an ephemeris such as JPL Horizons or SPICE kernels where available.
7. Report residuals and the validity range of the approximation.

## Pitfalls
- Mixing frames or epochs (J2000 vs of-date) without conversion.
- Confusing mean, osculating and Keplerian elements.
- Neglecting light-time or aberration when timing precision matters.
- Assuming a circular orbit where eccentricity is non-negligible.
- Quoting an ephemeris outside its valid time span.

## Verification
- Frames, epochs and time scales are stated for every quantity.
- The model and its neglected terms are named.
- Results are checked against an independent ephemeris or a limiting case.
- Residuals and validity range are reported.
- The knowledge-only statement is included.
