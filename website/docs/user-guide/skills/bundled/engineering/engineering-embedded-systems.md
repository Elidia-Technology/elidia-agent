---
title: "Embedded Systems"
sidebar_label: "Embedded Systems"
description: "Embedded systems — hardware/software partitioning, RTOS, interrupts, boot, power and reliability design"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Embedded Systems

Embedded systems — hardware/software partitioning, RTOS, interrupts, boot, power and reliability design.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/embedded-systems` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `embedded`, `firmware`, `rtos`, `real-time`, `hardware` |
| Related skills | [`firmware-development`](/docs/user-guide/skills/optional/engineering/engineering-firmware-development), [`microcontroller-programming`](/docs/user-guide/skills/optional/engineering/engineering-microcontroller-programming), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`iot-development`](/docs/user-guide/skills/optional/engineering/engineering-iot-development) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Embedded Systems

Embedded systems engineering decides how a product's hardware and software split the work, and how the firmware meets its timing, power and reliability requirements. The work is architecture: peripherals, memory map, scheduling, interrupt budget, boot path and failure handling, before any code is written.

Knowledge-only: no software is required.

## When to Use
- Planning a new embedded product or re-architecting an existing one.
- Choosing bare-metal, RTOS or embedded Linux for a workload.
- Defining the interrupt, memory and power budget for firmware.
- Reviewing a design for boot reliability, watchdog behaviour or update safety.

Not for: writing firmware code (use `firmware-development`), peripheral register programming (use `microcontroller-programming`), or network connectivity (use `iot-development`).

## Procedure
1. List the product requirements: sample rates, deadlines, latency, power budget, storage, connectivity and safety requirements.
2. Partition hardware and software: what is done in peripherals or logic, what in firmware, what in a host or cloud.
3. Choose the execution model: bare-metal superloop, RTOS tasks or embedded Linux, and justify it against the deadline and complexity budget.
4. Draw the resource map: memory regions, peripheral ownership, DMA channels, interrupts and their priorities.
5. Set the timing budget per task: period, worst-case execution time, deadline and stack size.
6. Design the boot and update path: bootloader, recovery mode, image verification and rollback on failure.
7. Design the power and reliability strategy: low-power modes, wake sources, watchdog, brown-out and error logging.
8. Define the interfaces between modules and the debug/telemetry path, then review the design against every requirement.

## Pitfalls
- Picking an RTOS or Linux because it is familiar instead of matching the deadline and memory budget.
- Sharing a peripheral between tasks without an ownership and locking rule.
- Interrupt handlers that do work instead of deferring it, or priorities that starve a critical task.
- A bootloader with no recovery path, so one bad update bricks the device.
- Ignoring stack usage in worst-case call paths.
- Treating the watchdog as a formality instead of designing what happens when it fires.

## Verification
- Each requirement maps to a task, peripheral or hardware block with a stated margin.
- The execution model choice has a written justification against deadlines and memory.
- Peripheral ownership, interrupt priorities and stack budgets are documented and reviewed.
- Boot, update, recovery and watchdog behaviour are defined and testable.
- The power budget sums to within the supply limit for worst-case and typical operation.
