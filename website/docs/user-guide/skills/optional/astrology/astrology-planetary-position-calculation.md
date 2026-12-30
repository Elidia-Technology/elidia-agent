---
title: "Planetary Position Calculation"
sidebar_label: "Planetary Position Calculation"
description: "Compute planetary positions, ascendant and houses with astronomical software for astrological study"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Planetary Position Calculation

Compute planetary positions, ascendant and houses with astronomical software for astrological study.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/astrology/planetary-position-calculation` |
| Path | `optional-skills/astrology/planetary-position-calculation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `astrology`, `ephemeris`, `positions`, `calculation`, `astronomy` |
| Related skills | [`birth-chart-interpretation`](/docs/user-guide/skills/bundled/astrology/astrology-birth-chart-interpretation), [`vedic-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-vedic-astrology), [`western-astrology`](/docs/user-guide/skills/bundled/astrology/astrology-western-astrology), [`celestial-mechanics`](/docs/user-guide/skills/bundled/space/space-celestial-mechanics) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Planetary Position Calculation

Astrological charts begin with positions on the sky: planetary longitudes, the ascendant and the midheaven. Those are astronomical quantities and can be computed with ephemeris software such as the Swiss Ephemeris (via `pyswisseph`), Skyfield or `astropy`. This skill covers computing them accurately for astrological study.

The positions are astronomical; their astrological interpretation is a cultural and historical belief system, not a scientifically validated predictive method. Computed positions are inputs to interpretive research, never a forecast.

The terminal toolset runs the user's Python environment. Ephemeris libraries and data files must be installed or provided by the user; the agent cannot verify that an environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Computing planetary longitudes and houses for a birth chart or event chart.
- Converting between tropical and sidereal zodiacs with a named ayanamsa.
- Checking a chart from an astrology program against an independent ephemeris.
- Producing positions for historical or research work.

Not for: interpreting the result (use `birth-chart-interpretation`), or orbit determination (use `orbital-mechanics`).

## Procedure
1. Confirm inputs: date and time with time zone and daylight saving, latitude and longitude, and the required zodiac/ayanamsa and house system.
2. Convert local time to UTC and to Julian Day (UTC).
3. Compute geocentric apparent positions for the bodies required (Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto, and the lunar nodes if needed), recording the ephemeris used and its version.
4. Compute the ascendant, midheaven and house cusps for the chosen house system at the given location and time.
5. Convert ecliptic longitudes to signs and degrees; for sidereal work apply the named ayanamsa and state it.
6. Compute aspects between bodies with the declared orb set.
7. Record every input, library version and convention so the result is reproducible.
8. Present positions as astronomical data; do not attach predictions.

## Pitfalls
- Using local time as UTC, or ignoring daylight saving — a common source of wrong ascendants.
- Mixing tropical and sidereal longitudes, or mixing ayanamsas.
- Treating a rounded birth time as exact; the ascendant moves about one degree every four minutes.
- Using different ephemeris sources or topocentric vs geocentric settings without noting it.
- Assuming a library is installed without checking.

## Verification
- UTC time, coordinates, zodiac, ayanamsa and house system are recorded.
- The ephemeris library and version are stated.
- Positions are reproducible from the recorded inputs.
- No predictive claim is attached to the computed positions.
- The interpretive, cultural framing is explicit.
