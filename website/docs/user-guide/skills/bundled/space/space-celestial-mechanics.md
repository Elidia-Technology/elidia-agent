---
title: "Celestial Mechanics — Two-body and N-body celestial mechanics — orbits, coordinates, time scales and ephemerides"
sidebar_label: "Celestial Mechanics"
description: "Two-body and N-body celestial mechanics — orbits, coordinates, time scales and ephemerides"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Celestial Mechanics

Two-body and N-body celestial mechanics — orbits, coordinates, time scales and ephemerides.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/celestial-mechanics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astronomy`, `celestial-mechanics`, `orbits`, `coordinates`, `ephemerides` |
| Related skills | [`orbital-mechanics`](/docs/user-guide/skills/bundled/space/space-orbital-mechanics), [`astronomy-research`](/docs/user-guide/skills/bundled/space/space-astronomy-research), [`exoplanet-research`](/docs/user-guide/skills/bundled/space/space-exoplanet-research), [`planetary-science`](/docs/user-guide/skills/bundled/space/space-planetary-science) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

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
