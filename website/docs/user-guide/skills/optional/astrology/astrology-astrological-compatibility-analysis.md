---
title: "Astrological Compatibility Analysis"
sidebar_label: "Astrological Compatibility Analysis"
description: "Analyse chart compatibility within astrological traditions — synastry, composites and Ashtakoota matching"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Astrological Compatibility Analysis

Analyse chart compatibility within astrological traditions — synastry, composites and Ashtakoota matching.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/astrology/astrological-compatibility-analysis` |
| Path | `optional-skills/astrology/astrological-compatibility-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astrology`, `compatibility`, `synastry`, `ashtakoota`, `cultural-studies` |
| Related skills | [`birth-chart-interpretation`](/docs/user-guide/skills/bundled/astrology/astrology-birth-chart-interpretation), [`vedic-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-vedic-astrology), [`western-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-western-astrology), [`planetary-position-calculation`](/docs/user-guide/skills/optional/astrology/astrology-planetary-position-calculation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Astrological Compatibility Analysis

Compatibility analysis compares two charts. Western traditions use synastry and composite charts; Vedic traditions use systems such as Ashtakoota (Guna Milan) matching. This skill covers running those comparisons with ephemeris software for cultural, educational and self-reflective purposes.

Astrology is a cultural and historical belief system, not a scientifically validated predictive method. Compatibility scores and comparisons are interpretive and cultural, never a factual assessment of a relationship or a basis for a life decision.

The terminal toolset runs the user's Python environment. Ephemeris libraries and chart data must be provided by the user; the agent cannot verify an environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Comparing two charts within the rules of a named tradition.
- Computing traditional matching factors (e.g. Ashtakoota kootas) for study.
- Producing a synastry aspect list or a composite chart for educational discussion.
- Explaining how compatibility systems work culturally and historically.

Not for: relationship counselling or decisions about a real relationship — refer to qualified professionals; or single-chart reading (use `birth-chart-interpretation`).

## Procedure
1. Confirm both sets of inputs: date, time (with time zone and daylight saving), place, zodiac/ayanamsa and house system.
2. Confirm which tradition and method the user wants: Western synastry, composite/midpoint chart, or a Vedic matching system such as Ashtakoota.
3. Compute both charts with the ephemeris (see `planetary-position-calculation`), recording library and version.
4. For synastry: list cross-aspects between the two charts with orbs; for composites: compute midpoint or time-space positions and say which method was used.
5. For Vedic matching: compute the traditional factors from Moon nakshatra and rashi (e.g. Varna, Vashya, Tara, Yoni, Graha Maitri, Gana, Bhakoot, Nadi) and report the traditional score and interpretation as the tradition defines it.
6. Present results as a comparison within the tradition, noting school and rule dependence.
7. State clearly that this is cultural interpretation, not prediction, and not relationship advice.

## Pitfalls
- Treating a matching score or synastry list as a verdict on a relationship.
- Comparing tropical and sidereal charts without conversion.
- Using an uncertain birth time, which changes the Moon's nakshatra and matching factors.
- Mixing methods from different traditions into one score.
- Presenting tradition-specific rules as universal or evidence-based.

## Verification
- Inputs, zodiac, ayanamsa and house system are recorded for both charts.
- The method and tradition are named, with library version.
- Scores and aspects are reported as the tradition defines them.
- The cultural, non-predictive framing and "not relationship advice" statement are explicit.
