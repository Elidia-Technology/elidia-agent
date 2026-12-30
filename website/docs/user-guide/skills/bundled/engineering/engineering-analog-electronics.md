---
title: "Analog Electronics — Analog electronics — op-amps, biasing, filters, noise, grounding and ADC interfaces"
sidebar_label: "Analog Electronics"
description: "Analog electronics — op-amps, biasing, filters, noise, grounding and ADC interfaces"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Analog Electronics

Analog electronics — op-amps, biasing, filters, noise, grounding and ADC interfaces.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/analog-electronics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `analog`, `op-amp`, `filter`, `noise`, `grounding` |
| Related skills | [`digital-electronics`](/docs/user-guide/skills/bundled/engineering/engineering-digital-electronics), [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Analog Electronics

Analog electronics conditions continuous signals: amplifying, filtering, biasing and buffering them before conversion or drive. The work is to design around real device limits — gain-bandwidth, offset, noise, impedance and stability — and to lay out grounds and returns so the circuit behaves as designed.

Knowledge-only: no software is required.

## When to Use
- Designing an analog signal chain from a sensor or transducer to an ADC.
- Selecting and applying op-amps, references, filters and regulators.
- Diagnosing noise, oscillation, offset or distortion in an analog circuit.
- Reviewing analog layout, grounding and decoupling.

Not for: digital logic and timing (use `digital-electronics`), circuit architecture (use `electronic-circuit-design`), or sensor calibration (use `sensor-integration`).

## Procedure
1. Define the signal: source impedance, amplitude, bandwidth, accuracy, noise floor and load.
2. Choose the topology: amplifier configuration, gain distribution, input impedance and output drive.
3. Check the device against the requirement: gain-bandwidth product, slew rate, offset voltage and drift, bias current, noise density and supply range.
4. Design the bias and reference: stable reference, input common-mode range, and decoupling on every supply pin.
5. Design filtering: cutoff, order and component tolerance, matched to the noise bandwidth.
6. Calculate noise: source and resistor thermal noise, amplifier voltage and current noise, and total integrated noise at the ADC.
7. Design grounding and layout: separate analog and digital returns, star or plane strategy, short feedback loops and guard traces.
8. Verify: simulate the signal chain, then measure gain, bandwidth, noise, offset and stability on the bench.

## Pitfalls
- Choosing an op-amp by supply voltage alone, ignoring gain-bandwidth, slew rate or input bias current.
- Not budgeting for offset voltage and drift over temperature.
- Unstable op-amp due to capacitive load or missing feedback compensation.
- Mixed signal and power returns causing noise coupling.
- Filters built from loose-tolerance components so the cutoff moves out of spec.
- Measuring noise without the intended bandwidth, so the figure is not comparable.

## Verification
- Signal requirement and error budget are written for the full chain.
- Each device's limits are checked against the requirement with margin.
- Noise calculation matches a bench measurement in the stated bandwidth.
- Gain, bandwidth, offset and distortion are measured across the operating range.
- Grounding and decoupling follow the layout review checklist.
