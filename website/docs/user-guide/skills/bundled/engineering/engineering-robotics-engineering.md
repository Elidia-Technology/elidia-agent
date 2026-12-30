---
title: "Robotics Engineering"
sidebar_label: "Robotics Engineering"
description: "Robotics engineering — kinematics, actuators, sensing, software architecture, calibration and safety"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Robotics Engineering

Robotics engineering — kinematics, actuators, sensing, software architecture, calibration and safety.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/robotics-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `robotics`, `kinematics`, `actuators`, `control`, `safety` |
| Related skills | [`robot-motion-planning`](/docs/user-guide/skills/bundled/engineering/engineering-robot-motion-planning), [`control-systems`](/docs/user-guide/skills/bundled/engineering/engineering-control-systems), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`hardware-prototyping`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-prototyping) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Robotics Engineering

Robotics engineering builds machines that sense, decide and act in the physical world. The work is to connect mechanics, actuators, sensing, control and software into one system whose behaviour can be calibrated, measured and trusted around people and property.

Knowledge-only: no software is required.

## When to Use
- Designing a robot or robotic subsystem from requirements to first prototype.
- Choosing kinematics, actuators and sensors for a task and workspace.
- Planning the software architecture and the calibration of a new platform.
- Reviewing a robot design for safety, maintainability or performance gaps.

Not for: computing collision-free paths (use `robot-motion-planning`), tuning a controller (use `control-systems`), or choosing and fusing sensors (use `sensor-integration`).

## Procedure
1. State the task, payload, workspace, cycle time, accuracy, environment and safety requirements.
2. Choose the kinematic structure (serial, parallel, mobile, hybrid) and compute reach, workspace and dexterity at the required poses.
3. Size actuators and transmissions from static and dynamic torque, speed, inertia and thermal limits, with margin.
4. Define the sensing set: joint encoders, IMU, force/torque, vision, proximity and safety sensors, and how they are fused.
5. Define the software architecture: perception, estimation, planning, control, safety monitor and the interfaces between them.
6. Plan calibration: kinematic parameters, sensor extrinsics, tool centre point and repeatability measurement.
7. Design safety into the platform: e-stop, limits, speed/force monitoring, guarding and failure modes.
8. Build a minimum viable platform and measure accuracy, repeatability and cycle time before adding features.

## Pitfalls
- Designing for reach without checking dexterity and singularity at the required poses.
- Sizing actuators from static load alone, ignoring inertia and thermal duty.
- Calibrating only the tool and not the base or sensors.
- A software stack with no safety monitor or no defined failure behaviour.
- Ignoring cable routing, compliance and maintenance access in the mechanical design.
- Testing only in simulation and not measuring repeatability on the real machine.

## Verification
- Task, payload, workspace and accuracy requirements are written and mapped to design choices.
- Actuator sizing shows torque, speed and thermal margin.
- Calibration procedure and measured repeatability exist for the real platform.
- Safety functions and failure modes are defined and tested.
- Software interfaces between estimation, planning and control are documented.
