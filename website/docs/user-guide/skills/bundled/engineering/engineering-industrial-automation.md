---
title: "Industrial Automation — Industrial automation — PLC, SCADA, fieldbus, safety functions, commissioning and OEE"
sidebar_label: "Industrial Automation"
description: "Industrial automation — PLC, SCADA, fieldbus, safety functions, commissioning and OEE"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Industrial Automation

Industrial automation — PLC, SCADA, fieldbus, safety functions, commissioning and OEE.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/industrial-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `automation`, `plc`, `scada`, `industrial`, `safety` |
| Related skills | [`control-systems`](/docs/user-guide/skills/bundled/engineering/engineering-control-systems), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`hardware-prototyping`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-prototyping), [`operations-management`](/docs/user-guide/skills/bundled/business/business-operations-management) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Industrial Automation

Industrial automation designs the control and monitoring of machines, lines and plants: PLC logic, HMI and SCADA, fieldbuses, safety functions and commissioning. The work is to make the process reliable, safe, observable and maintainable, and to prove it on site.

Knowledge-only: no software is required.

## When to Use
- Designing PLC, HMI or SCADA control for a machine or process.
- Choosing fieldbus, I/O and safety architecture for a line.
- Planning commissioning, handover and operator procedures.
- Diagnosing sequence faults, interlock failures or poor OEE.

Not for: continuous control loop tuning (use `control-systems`), sensor selection (use `sensor-integration`), or general operations management (use `operations-management`).

## Procedure
1. Write the functional description: states, transitions, interlocks, alarms, setpoints and operator actions.
2. Define the control architecture: PLC, remote I/O, HMI, SCADA, historian and the network segmentation between them.
3. Choose fieldbus and I/O by determinism, distance, noise and device support.
4. Design the safety functions separately from standard control: risk assessment, safety category (ISO 13849 or IEC 62061), safe inputs and outputs.
5. Write the sequence as state machine or sequential function chart, with explicit fault states and recovery paths.
6. Define alarms, interlocks and permissives, and how the operator acknowledges and resets each.
7. Plan commissioning: I/O checks, loop checks, dry runs, interlock tests and operator acceptance.
8. Measure OEE and use downtime data to prioritise improvements.

## Pitfalls
- Mixing safety functions into standard PLC logic instead of a dedicated safety layer.
- Sequences with no defined fault state or recovery, so a fault leaves the machine in an ambiguous state.
- Alarm flooding with no priority or acknowledgement model.
- Undocumented interlocks, so a bypass is left in production.
- No I/O or loop check before the first dry run.
- Skipping operator acceptance and training, so the line runs differently from the design.

## Verification
- Functional description covers states, transitions, interlocks and alarms.
- Safety functions have a risk assessment and a stated category or performance level.
- I/O, loop and interlock tests are recorded with results.
- Fault and recovery behaviour is tested, including power loss and restart.
- OEE and downtime data are collected and reviewed with operations.
