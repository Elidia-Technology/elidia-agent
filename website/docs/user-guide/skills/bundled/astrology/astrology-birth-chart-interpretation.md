---
title: "Birth Chart Interpretation"
sidebar_label: "Birth Chart Interpretation"
description: "Read a natal chart as an interpretive exercise — inputs, house systems, aspects and synthesis"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Birth Chart Interpretation

Read a natal chart as an interpretive exercise — inputs, house systems, aspects and synthesis.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/astrology/birth-chart-interpretation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astrology`, `natal-chart`, `interpretation`, `cultural-studies` |
| Related skills | [`vedic-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-vedic-astrology), [`western-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-western-astrology), [`planetary-position-calculation`](/docs/user-guide/skills/optional/astrology/astrology-planetary-position-calculation), [`astrological-compatibility-analysis`](/docs/user-guide/skills/optional/astrology/astrology-astrological-compatibility-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Birth Chart Interpretation

Birth-chart interpretation is the core interpretive act of astrology: turning a set of planetary positions into a reading. This skill covers the method and the honest boundaries of that act.

Astrology is a cultural and historical belief system, not a scientifically validated predictive method. A chart reading is an interpretation within a tradition, never a factual prediction or professional advice.

Knowledge-only: no software is required.

## When to Use
- Reading a natal chart for cultural, educational or self-reflective purposes.
- Structuring an interpretation so it is traceable to the chart's inputs.
- Explaining how house systems, orbs and birth-time uncertainty change a reading.
- Preparing an interpretation for review or teaching.

Not for: computing positions (use `planetary-position-calculation`), tradition-specific rules (use `vedic-astrology` or `western-astrology`), or compatibility work (use `astrological-compatibility-analysis`).

## Procedure
1. Confirm the inputs: date, time (with time zone and daylight saving), place (latitude/longitude), and the zodiac/ayanamsa. Flag any uncertainty in birth time.
2. Identify the convention: zodiac (tropical or sidereal), house system and aspect orbs.
3. Map the chart: ascendant, midheaven, Sun, Moon, planets by sign and house, and the aspects between them.
4. Read in layers:
   - Core triad (Sun, Moon, ascendant);
   - Personal planets (Mercury, Venus, Mars) and their aspects;
   - Social and outer planets (Jupiter, Saturn, Uranus, Neptune, Pluto) by sign, house and aspect;
   - Chart shape, hemispheric emphasis and angular placements;
   - Any tradition-specific factors (e.g. nakshatras, dashas, dignity).
5. Synthesise: identify the dominant themes, tensions and strengths the tradition would emphasise, citing the placements behind each claim.
6. State limits: birth-time sensitivity, school dependence and the interpretive nature of the reading.
7. Close with a reminder that this is cultural interpretation, not prediction or advice.

## Pitfalls
- Interpreting without confirming time zone, daylight saving and coordinates.
- Reading a rounded birth time as precise; the ascendant can move a degree every four minutes.
- Over-weighting outer planets and ignoring the Sun–Moon–ascendant foundation.
- Presenting the reading as psychological fact or a forecast.
- Ignoring the house system when placements are near a cusp.

## Verification
- Inputs, zodiac, ayanamsa and house system are stated.
- Every claim is traceable to a placement or aspect in the chart.
- Birth-time sensitivity and school dependence are noted.
- The reading is explicitly framed as cultural interpretation, not prediction.
- The knowledge-only statement is included.
