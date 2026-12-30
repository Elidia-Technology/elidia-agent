---
name: planetary-position-calculation
description: "Compute planetary positions, ascendant and houses with astronomical software for astrological study."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astrology, ephemeris, positions, calculation, astronomy]
    related_skills: [birth-chart-interpretation, vedic-astrology, western-astrology, celestial-mechanics]
    category: astrology
    requires_toolsets: [terminal]
prerequisites:
  commands: [python3]
---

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
