---
title: "Electronic Simulation — Electronic simulation — SPICE, mixed-signal, thermal and EMC modelling with result validation"
sidebar_label: "Electronic Simulation"
description: "Electronic simulation — SPICE, mixed-signal, thermal and EMC modelling with result validation"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Electronic Simulation

Electronic simulation — SPICE, mixed-signal, thermal and EMC modelling with result validation.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/electronic-simulation` |
| Path | `optional-skills/engineering/electronic-simulation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `simulation`, `spice`, `mixed-signal`, `thermal`, `verification` |
| Related skills | [`analog-electronics`](/docs/user-guide/skills/bundled/engineering/engineering-analog-electronics), [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design), [`pcb-design`](/docs/user-guide/skills/optional/engineering/engineering-pcb-design), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Electronic Simulation

Electronic simulation predicts how a circuit, board or assembly behaves before and alongside hardware: SPICE for analog and mixed-signal behaviour, logic and timing simulation for digital, and thermal or electromagnetic models where they matter. The work is to build a model that answers a specific question and to validate its predictions against measurement.

Simulation tools (ngspice, LTspice, KiCad's simulator, QUCS, or a finite-element or thermal solver) must be installed by the user; the agent cannot verify which simulator or model library is present — confirm with the user before giving tool-specific commands.

## When to Use
- Simulating an analog or mixed-signal circuit before building it.
- Checking stability, noise, transient behaviour or worst-case tolerance of a design.
- Predicting thermal behaviour or power dissipation of a board.
- Comparing simulation results with bench measurements to find a model error.

Not for: bench measurement and test plans (use `hardware-testing`), schematic capture (use `schematic-design`), or HDL implementation (use `fpga-research`).

## Procedure
1. State the question the simulation must answer: operating point, transient, AC, noise, worst-case or thermal.
2. Build the model from real device models and datasheet parameters; record every parameter and its source.
3. Set up the simulation: supply, temperature, corners, load and the measurement probes.
4. Run the baseline case and check convergence and plausibility before trusting results.
5. Run corner and tolerance analysis where the question requires it, not only typical values.
6. Compare simulation output with bench measurement where hardware exists; explain and fix any mismatch.
7. Record the netlist, model versions, simulator version and settings for reproducibility.
8. Report results with the question, conditions and uncertainty, not just a number.

## Pitfalls
- Trusting a simulation without checking convergence or plausibility.
- Using typical-only models when the question is about worst-case tolerance.
- Datasheet parameters entered without their temperature or test conditions.
- Comparing simulation with a measurement taken under different load or bandwidth.
- Not recording model and simulator versions, so results cannot be reproduced.
- Using a thermal model without boundary conditions that match the real enclosure.

## Verification
- The question and the simulated conditions are written down.
- Model parameters and their sources are recorded.
- Results are checked for plausibility and convergence, and corners are run where required.
- Simulation and measurement agree, or the difference is explained.
- Netlist, simulator version and settings are stored for reproduction.
