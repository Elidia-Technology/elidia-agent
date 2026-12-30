---
title: "Control Systems"
sidebar_label: "Control Systems"
description: "Control systems — plant modelling, PID and state-space design, stability, discretisation and commissioning"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Control Systems

Control systems — plant modelling, PID and state-space design, stability, discretisation and commissioning.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/control-systems` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `control`, `pid`, `state-space`, `stability`, `tuning` |
| Related skills | [`robotics-engineering`](/docs/user-guide/skills/bundled/engineering/engineering-robotics-engineering), [`robot-motion-planning`](/docs/user-guide/skills/bundled/engineering/engineering-robot-motion-planning), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`industrial-automation`](/docs/user-guide/skills/bundled/engineering/engineering-industrial-automation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Control Systems

Control systems engineering designs the feedback that makes a plant behave as required: stable, fast enough, accurate and robust to disturbances and model error. The work is to model the plant, choose a control structure, analyse stability and margins, then tune and commission on real hardware.

Knowledge-only: no software is required.

## When to Use
- Designing a controller for a motor, thermal loop, process, actuator or robot axis.
- Tuning a PID or state-space controller and proving stability margins.
- Deciding between PID, cascade, feed-forward, LQR or MPC for a requirement.
- Diagnosing oscillation, steady-state error, saturation or sluggish response.

Not for: planning collision-free robot paths (use `robot-motion-planning`), building the robot (use `robotics-engineering`), or PLC-level automation (use `industrial-automation`).

## Procedure
1. Write the control requirement: setpoint, rise time, overshoot, settling time, steady-state error, disturbance rejection and bandwidth.
2. Model the plant: first-order, second-order, dead time, actuator saturation and sensor delay; identify parameters from measurements where possible.
3. Choose the control structure: PID, cascade, feed-forward plus feedback, state feedback, or MPC, and justify it against the requirement.
4. Design in the continuous domain: open-loop gain, phase margin (typically 45–60 degrees), gain margin and crossover frequency.
5. Discretise with a sample rate at least 10–20 times the bandwidth, and account for computation and sensor delay.
6. Implement with anti-windup, output limiting and bumpless transfer; check saturation and reset behaviour.
7. Tune on the real plant: start with safe gains, step the setpoint and disturbance, and measure the response.
8. Verify stability and performance against the requirement across operating points and parameter variation.

## Pitfalls
- Tuning gains by trial and error without a plant model or stability margin check.
- Ignoring actuator saturation, dead time or sensor delay, which cause instability in reality.
- Sample rate too low for the loop bandwidth, or computation delay unaccounted for.
- No anti-windup, so the integrator winds up during saturation.
- Testing at one operating point and assuming the loop is robust everywhere.
- Confusing steady-state error with disturbance rejection.

## Verification
- The requirement is written as measurable time-domain and frequency-domain targets.
- The plant model and its assumptions are documented, with measured parameters where available.
- Stability margins are calculated and meet the stated limits.
- Step and disturbance responses are measured on real hardware and compared with the requirement.
- Saturation, anti-windup and fault behaviour are tested, not only the linear case.
