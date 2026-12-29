---
name: space-technology-research
description: "Space technology research — spacecraft subsystems, environment, materials, qualification and readiness."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [space-technology, spacecraft, subsystems, radiation, qualification]
    related_skills: [space-mission-research, orbital-mechanics, electronic-circuit-design, hardware-testing]
    category: space
---

# Space Technology Research

Space technology research covers the hardware and subsystems that fly — power, thermal, attitude control, propulsion, communications, avionics and structures — and the environment and qualification standards they must survive.

Knowledge-only: no software is required.

## When to Use
- Researching spacecraft subsystems and their trade-offs.
- Assessing the space environment: radiation, plasma, debris, atomic oxygen, thermal extremes.
- Planning qualification and testing: thermal-vacuum, vibration, radiation.
- Evaluating a technology's readiness level and flight heritage.
- Researching launch, in-space manufacturing or additive manufacturing.

Not for: mission-level planning (use `space-mission-research`), or circuit design (use `electronic-circuit-design`).

## Procedure
1. State the subsystem, mission class, orbit and lifetime.
2. Identify the dominant environment and its requirements: radiation dose, temperature range, vibration.
3. Review the candidate technology against performance, mass, power, cost and heritage.
4. Check the readiness level and the evidence behind it (flight, test or analysis).
5. Specify the qualification and acceptance test flow.
6. Identify the applicable standards and interfaces (ECSS, NASA, CubeSat, ITU).
7. Report the trade-offs, risks and what must be tested before flight.

## Pitfalls
- Assuming a readiness level from a laboratory demonstration.
- Ignoring radiation effects (total ionising dose, single-event effects) for long missions.
- Underestimating thermal or power margins.
- Treating commercial off-the-shelf hardware as qualified without evidence.
- Confusing a standard's edition with a generic requirement.

## Verification
- Orbit, lifetime and environment are stated.
- Every technology claim cites heritage or test evidence.
- Readiness level and qualification status are explicit.
- Applicable standards are named with their edition.
- The knowledge-only statement is included.
