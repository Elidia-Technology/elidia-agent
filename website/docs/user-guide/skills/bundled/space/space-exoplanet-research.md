---
title: "Exoplanet Research — Exoplanet research — detection, characterisation, atmospheres, habitability and occurrence rates"
sidebar_label: "Exoplanet Research"
description: "Exoplanet research — detection, characterisation, atmospheres, habitability and occurrence rates"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Exoplanet Research

Exoplanet research — detection, characterisation, atmospheres, habitability and occurrence rates.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/exoplanet-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `exoplanets`, `transits`, `radial-velocity`, `atmospheres`, `habitability` |
| Related skills | [`astronomy-research`](/docs/user-guide/skills/bundled/space/space-astronomy-research), [`planetary-science`](/docs/user-guide/skills/bundled/space/space-planetary-science), [`stellar-evolution-research`](/docs/user-guide/skills/bundled/space/space-stellar-evolution-research), [`astronomical-data-analysis`](/docs/user-guide/skills/optional/space/space-astronomical-data-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Exoplanet Research

Exoplanet research finds and characterises planets around other stars. This skill covers detection methods, false-positive vetting, atmospheric characterisation, habitability and population statistics.

Knowledge-only: no software is required.

## When to Use
- Interpreting a transit, radial-velocity, microlensing or direct-imaging detection.
- Vetting a candidate and assessing false-positive scenarios.
- Researching atmospheres through transmission, emission or phase curves.
- Evaluating habitability and biosignature claims.
- Discussing occurrence rates and architectures from Kepler, TESS or ground surveys.

Not for: solar-system bodies (use `planetary-science`), or raw light-curve processing (use `astronomical-data-analysis`).

## Procedure
1. Identify the detection method and the observable it measures: depth, semi-amplitude, magnification or contrast.
2. Derive the planet parameters and propagate the stellar uncertainties.
3. Vet false positives: eclipsing binaries, blends, stellar activity and instrumental systematics.
4. For atmospheres, state the technique (transmission, emission, phase curve) and the retrieval assumptions.
5. Assess habitability with explicit criteria: insolation, stellar type and activity, atmosphere and detectability.
6. Compare with population statistics and note completeness and selection.
7. Report the confidence and the follow-up observations that would confirm the result.

## Pitfalls
- Treating a candidate as confirmed before vetting.
- Ignoring stellar radius and mass uncertainty in the planet radius.
- Over-interpreting a low signal-to-noise atmospheric feature.
- Claiming a biosignature from a single molecule without abiotic context.
- Comparing occurrence rates from surveys with different completeness.

## Verification
- Method, observable and derived parameters are stated with uncertainties.
- False-positive scenarios are addressed.
- Atmospheric claims state technique and significance.
- Habitability criteria are explicit.
- The knowledge-only statement is included.
