---
title: "Pcb Design — PCB design — stackup, placement, routing, design rules, DRC, Gerber and assembly outputs"
sidebar_label: "Pcb Design"
description: "PCB design — stackup, placement, routing, design rules, DRC, Gerber and assembly outputs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Pcb Design

PCB design — stackup, placement, routing, design rules, DRC, Gerber and assembly outputs.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/pcb-design` |
| Path | `optional-skills/engineering/pcb-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `pcb`, `layout`, `routing`, `gerber`, `drc`, `eda` |
| Related skills | [`schematic-design`](/docs/user-guide/skills/bundled/engineering/engineering-schematic-design), [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design), [`electronic-simulation`](/docs/user-guide/skills/optional/engineering/engineering-electronic-simulation), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# PCB Design

PCB design turns a schematic netlist into a physical board: stackup, placement, routing, planes, design rules and manufacturing outputs. The work is to satisfy electrical, thermal and mechanical constraints while producing files a fabricator and assembler can build without questions.

EDA tools (KiCad, Altium Designer, Eagle or similar) and their command-line interfaces must be installed by the user; the agent cannot verify which tool, version or library is present — confirm with the user before giving tool-specific commands.

## When to Use
- Laying out a board from a reviewed schematic.
- Defining stackup, layer count, impedance and design rules.
- Checking a layout for DRC, connectivity or signal integrity issues.
- Exporting Gerber, drill, pick-and-place and BOM files for fabrication and assembly.

Not for: drawing the schematic (use `schematic-design`), choosing the circuit (use `electronic-circuit-design`), or simulating the circuit (use `electronic-simulation`).

## Procedure
1. Confirm the EDA tool and version, the board outline, mounting and connector positions, and the layer budget.
2. Define the stackup with the fabricator: layer count, dielectric, copper weight, impedance targets and via types.
3. Set design rules from the fabricator's capability: trace/space, via drill, annular ring, solder mask and silkscreen.
4. Place components by signal flow and mechanical constraints: connectors at the edge, decoupling near pins, power stages with thermal room, keep-outs respected.
5. Route by priority: power first with adequate width, then critical high-speed and clock nets, then the rest; keep return paths continuous.
6. Add planes, stitching vias and shielding where the signal integrity review requires them.
7. Run DRC and connectivity checks until clean, and review against the schematic and the layout checklist.
8. Export Gerber, drill, pick-and-place, BOM and assembly drawing; open the outputs in a viewer and check against the layout.

## Pitfalls
- Design rules looser than the fabricator's real capability, so boards come back shorted or open.
- Decoupling capacitors placed far from the pins they serve.
- Broken return paths under high-speed traces or across splits.
- Traces and vias under or too close to components, blocking assembly.
- Silkscreen over pads or missing reference designators.
- Trusting a DRC pass without checking the exported files in a viewer.

## Verification
- Stackup and design rules match the fabricator's confirmed capability.
- DRC and connectivity checks are clean, with any waivers listed.
- Layout review checklist is completed for power, return paths and placement.
- Exported Gerber, drill and assembly files were opened and checked against the layout.
- BOM and pick-and-place match the schematic and the chosen parts.
