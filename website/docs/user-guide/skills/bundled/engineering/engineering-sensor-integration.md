---
title: "Sensor Integration — Sensor integration — selection, conditioning, ADC, calibration, filtering, fusion and timing"
sidebar_label: "Sensor Integration"
description: "Sensor integration — selection, conditioning, ADC, calibration, filtering, fusion and timing"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Sensor Integration

Sensor integration — selection, conditioning, ADC, calibration, filtering, fusion and timing.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/sensor-integration` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `sensors`, `calibration`, `filtering`, `sensor-fusion`, `hardware` |
| Related skills | [`embedded-systems`](/docs/user-guide/skills/bundled/engineering/engineering-embedded-systems), [`control-systems`](/docs/user-guide/skills/bundled/engineering/engineering-control-systems), [`robotics-engineering`](/docs/user-guide/skills/bundled/engineering/engineering-robotics-engineering), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Sensor Integration

Sensor integration takes a physical measurement from the sensor to a trustworthy digital value: conditioning, conversion, calibration, filtering and timing, then fusion where several sensors measure one quantity. The work is to make the data accurate, repeatable and time-aligned enough for the control or decision that consumes it.

Knowledge-only: no software is required.

## When to Use
- Selecting a sensor for a measurement range, accuracy, bandwidth or environment.
- Designing the analog front end and ADC interface for a sensor.
- Planning calibration and compensation for offset, gain, temperature and drift.
- Fusing multiple sensors or diagnosing noisy, biased or delayed readings.

Not for: writing the firmware driver (use `microcontroller-programming`), designing the control loop (use `control-systems`), or bench verification of the system (use `hardware-testing`).

## Procedure
1. Define the measurement: quantity, range, required accuracy and resolution, bandwidth, update rate, environment and lifetime.
2. Choose the sensor technology and check its accuracy budget, drift, response time, supply and interface.
3. Design the signal chain: excitation, amplification, filtering, level shifting, ADC reference and anti-aliasing.
4. Set the sampling and timing: sample rate, synchronisation with other sensors, timestamping and latency budget.
5. Calibrate: measure offset and gain at known inputs, characterise temperature dependence, and record coefficients.
6. Filter and fuse: choose filtering (low-pass, median, Kalman) and fusion (complementary, EKF, UKF) matched to the noise model.
7. Handle faults: saturation, open/short, out-of-range, stale data and timeout, with a defined degraded mode.
8. Verify accuracy and repeatability against a reference instrument across the operating range.

## Pitfalls
- Selecting a sensor by datasheet accuracy without checking the whole signal chain and drift.
- Ignoring the ADC reference, input impedance or aliasing.
- Calibrating at one temperature or one point only.
- Mixing sensor timestamps, so fused data is inconsistent.
- Filtering that adds latency beyond the control budget.
- No fault detection, so a stuck sensor is trusted forever.

## Verification
- Measurement requirement and accuracy budget are written and traced through the signal chain.
- Calibration coefficients, conditions and residuals are recorded.
- Accuracy and repeatability are measured against a reference across the range.
- Timing, synchronisation and latency are measured and within budget.
- Fault and degraded-mode behaviour is tested with a disconnected or saturated sensor.
