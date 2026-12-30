---
title: "Digital Electronics"
sidebar_label: "Digital Electronics"
description: "Digital electronics — logic families, timing, state machines, clocking, metastability and verification"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Digital Electronics

Digital electronics — logic families, timing, state machines, clocking, metastability and verification.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/digital-electronics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `digital`, `logic`, `timing`, `state-machine`, `verification` |
| Related skills | [`analog-electronics`](/docs/user-guide/skills/bundled/engineering/engineering-analog-electronics), [`fpga-research`](/docs/user-guide/skills/optional/engineering/engineering-fpga-research), [`schematic-design`](/docs/user-guide/skills/bundled/engineering/engineering-schematic-design), [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Digital Electronics

Digital electronics design combines logic gates, flip-flops and memories into circuits that compute and communicate correctly at a target clock rate. The work is to choose logic families and timing budgets, handle clock-domain crossings and reset, and verify the design before and after it is built.

Knowledge-only: no software is required.

## When to Use
- Designing combinational and sequential logic for a board or subsystem.
- Calculating timing budgets across logic paths and interfaces.
- Designing state machines, counters and handshake protocols.
- Reviewing clocking, reset, metastability and verification for a digital design.

Not for: analog front ends (use `analog-electronics`), FPGA implementation and synthesis (use `fpga-research`), or circuit architecture (use `electronic-circuit-design`).

## Procedure
1. Write the function as a truth table, state table or protocol description before choosing parts.
2. Choose the logic family by voltage, speed, power and drive requirements; check fan-out and level compatibility.
3. Partition into combinational logic, registers and state machines; separate control and datapath.
4. Define the clock architecture: sources, division, enable and reset, and every clock-domain crossing.
5. Calculate timing: setup and hold, clock-to-out, propagation delay and interface budgets, including margin for temperature and voltage.
6. Handle metastability with synchronisers, handshakes or FIFOs for every asynchronous input and clock crossing.
7. Design reset and power-on behaviour: defined state, reset synchronisation and safe defaults.
8. Verify: simulate the logic and timing where tools allow, then check on hardware with a logic analyser.

## Pitfalls
- Ignoring setup and hold margins or relying on typical rather than worst-case delays.
- Unsynchronised asynchronous inputs causing metastability.
- Multiple clocks with no defined relationship and no crossing strategy.
- Reset that does not reach every register, or releases asynchronously.
- Fan-out or level mismatch between logic families.
- No power-on safe state, so outputs glitch during start-up.

## Verification
- Truth table, state table and timing budget are documented.
- Every asynchronous input and clock crossing has a defined synchroniser or protocol.
- Timing analysis uses worst-case data and shows positive margin.
- Simulation or bench measurement confirms the logic function and timing.
- Reset, power-on and fault states are defined and tested.
