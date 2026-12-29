---
title: "Cosmology Research"
sidebar_label: "Cosmology Research"
description: "Cosmology research — expansion history, CMB, large-scale structure, dark matter and parameter inference"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Cosmology Research

Cosmology research — expansion history, CMB, large-scale structure, dark matter and parameter inference.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/cosmology-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `cosmology`, `cmb`, `dark-energy`, `large-scale-structure`, `inference` |
| Related skills | [`astrophysics-research`](/docs/user-guide/skills/bundled/space/space-astrophysics-research), [`stellar-evolution-research`](/docs/user-guide/skills/bundled/space/space-stellar-evolution-research), [`astronomy-research`](/docs/user-guide/skills/bundled/space/space-astronomy-research), [`arxiv`](/docs/user-guide/skills/bundled/research/research-arxiv) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Cosmology Research

Cosmology studies the origin, structure and evolution of the universe as a whole. This skill covers the standard model, its observational pillars, the tensions between probes and the statistical methods used to infer parameters.

Knowledge-only: no software is required.

## When to Use
- Explaining or appraising evidence for the expansion history and the standard cosmological model.
- Comparing CMB, BAO, supernova and large-scale-structure constraints.
- Discussing the Hubble tension, the S8 tension or dark-sector models.
- Planning or interpreting cosmological parameter inference.

Not for: galactic or stellar astrophysics (use `astrophysics-research` or `stellar-evolution-research`), or raw survey data reduction (use `astronomical-data-analysis`).

## Procedure
1. State the cosmological model, its parameters and the data sets being combined.
2. Identify the probe: CMB anisotropies, BAO, Type Ia supernovae, weak lensing, redshift-space distortions or cluster counts.
3. Describe how each probe constrains parameters and what systematics it carries.
4. Combine constraints with their covariance; do not average independent likelihoods as if they were uncorrelated.
5. Quantify tensions in sigma, accounting for the different parameter spaces.
6. Test alternatives (modified gravity, varying dark energy, extra relativistic species) and say what data would distinguish them.
7. Report the result with its model dependence and the assumptions that could shift it.

## Pitfalls
- Comparing parameter values from different model assumptions without re-fitting.
- Treating a tension as a discovery before systematics are excluded.
- Quoting a Hubble constant or fluctuation amplitude without the probe and model.
- Treating a distance ladder and a CMB value as if they measured the same quantity.
- Presenting a simulation result as an observation.

## Verification
- Model, parameters and data sets are named.
- Each probe's systematics are acknowledged.
- Tensions are quantified in sigma with the parameter space stated.
- Conclusions separate measurement from model assumption.
- The knowledge-only statement is included.
