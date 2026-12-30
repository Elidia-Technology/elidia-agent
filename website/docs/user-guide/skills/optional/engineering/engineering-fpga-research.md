---
title: "Fpga Research — FPGA research — HDL, HLS, simulation, synthesis, timing closure and open-source FPGA toolchains"
sidebar_label: "Fpga Research"
description: "FPGA research — HDL, HLS, simulation, synthesis, timing closure and open-source FPGA toolchains"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Fpga Research

FPGA research — HDL, HLS, simulation, synthesis, timing closure and open-source FPGA toolchains.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/fpga-research` |
| Path | `optional-skills/engineering/fpga-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `fpga`, `hdl`, `verilog`, `vhdl`, `synthesis`, `research` |
| Related skills | [`digital-electronics`](/docs/user-guide/skills/bundled/engineering/engineering-digital-electronics), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing), [`machine-learning-engineering`](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# FPGA Research

FPGA research explores digital architectures on reconfigurable hardware: writing HDL, simulating behaviour, synthesising and closing timing, and reproducing or extending published accelerator and logic designs. The work is to verify the design in simulation, meet timing on the target device, and measure real performance against a baseline.

HDL simulators and synthesis tools (Verilator, Icarus Verilog, cocotb, Yosys, nextpnr, or vendor tools such as Vivado or Quartus) must be installed by the user; the agent cannot verify which tools or target device are present — confirm with the user before giving tool-specific commands.

## When to Use
- Implementing or reproducing a digital architecture on an FPGA.
- Writing testbenches and running simulation for an HDL design.
- Synthesising and closing timing on a target device.
- Benchmarking an accelerator or logic design against a software baseline.

Not for: board-level logic design (use `digital-electronics`), analog design (use `analog-electronics`), or training models (use `deep-learning`).

## Procedure
1. Write the research question: what architecture, what baseline and what metric (throughput, latency, area, power, energy).
2. Specify the design in HDL (Verilog, SystemVerilog or VHDL) or a high-level synthesis flow, with interfaces and clock domains defined first.
3. Build a self-checking testbench that compares against a golden model; run simulation until it passes.
4. Synthesise and check resource usage (LUTs, FFs, DSPs, BRAM) and clock frequency on the target.
5. Close timing: inspect critical paths, pipeline, retime or restructure until the constraint is met with margin.
6. Run on the board and measure real throughput, latency and power; compare with simulation and with the baseline.
7. Record the tool versions, constraints, device part and reproduction steps.
8. Report results honestly, including what did not meet the target and why.

## Pitfalls
- Claiming a design works from simulation alone without synthesis or on-board measurement.
- Testbench that checks only a few vectors, missing corner cases.
- Ignoring timing constraints or relying on synthesis defaults.
- Comparing against a baseline run on different hardware or conditions.
- Resource or frequency claims without the device part and tool version stated.
- Not recording the reproduction steps, so the result cannot be checked.

## Verification
- The research question, baseline and metric are stated before implementation.
- A self-checking testbench passes and covers corner cases.
- Synthesis resource usage and achieved clock frequency are recorded with tool versions.
- Timing is closed against constraints, or the shortfall is reported.
- On-board measurements are compared with simulation and the baseline, with conditions stated.
