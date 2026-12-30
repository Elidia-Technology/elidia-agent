---
title: "Schematic Design — Schematic design — symbols, hierarchy, net naming, electrical rules and layout handoff"
sidebar_label: "Schematic Design"
description: "Schematic design — symbols, hierarchy, net naming, electrical rules and layout handoff"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Schematic Design

Schematic design — symbols, hierarchy, net naming, electrical rules and layout handoff.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/schematic-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `electronics`, `schematic`, `eda`, `netlist`, `review` |
| Related skills | [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design), [`pcb-design`](/docs/user-guide/skills/optional/engineering/engineering-pcb-design), [`digital-electronics`](/docs/user-guide/skills/bundled/engineering/engineering-digital-electronics), [`engineering-drawing`](/docs/user-guide/skills/bundled/engineering/engineering-engineering-drawing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Schematic Design

Schematic design is the formal, readable statement of a circuit: symbols, connections, values and notes that a reviewer, a layout engineer and a firmware developer can all check. The work is to make the intent unambiguous so that electrical rule checks, layout and bring-up all start from a correct netlist.

Knowledge-only: no software is required.

## When to Use
- Capturing a reviewed circuit architecture as schematic sheets.
- Organising a multi-sheet design with hierarchy and reusable blocks.
- Reviewing a schematic for connectivity, net naming and electrical rule errors before layout.
- Preparing a schematic handoff to layout, firmware and test.

Not for: deciding the circuit architecture (use `electronic-circuit-design`), routing a board (use `pcb-design`), or logic-level design (use `digital-electronics`).

## Procedure
1. Choose the sheet structure before drawing: one sheet per functional block, or hierarchy for repeated blocks such as channels or power rails.
2. Place power and ground symbols consistently, and keep every rail named the same way on every sheet.
3. Use the vendor datasheet's pinout and reference application; do not invent a symbol from memory.
4. Draw signal flow left to right, inputs to outputs, with short wires and named nets for long connections.
5. Give every net a meaningful name; reserve auto-generated net names for local, single-sheet nets only.
6. Add values, tolerances, ratings and key notes beside components; add no-connect flags where intentional.
7. Run the electrical rule check (ERC): unconnected pins, power pin conflicts, duplicate names and single-node nets.
8. Do a peer review against the block diagram: every net, rail and interface present, no floating inputs, pull-ups and decoupling accounted for.
9. Freeze the netlist and note the revision handed to layout.

## Pitfalls
- Drawing from memory instead of the datasheet, producing wrong pin numbers or swapped pins.
- Inconsistent rail or ground names across sheets, which silently splits a net.
- Using auto-named nets for inter-sheet connections so the hierarchy is invisible.
- Leaving unused inputs floating or output drivers shorted to rails.
- Mixing symbol pin conventions between library versions.
- Handing off before ERC is clean and the peer review is recorded.

## Verification
- ERC reports no unconnected pins, conflicts or single-node nets that are not explicitly justified.
- Every rail, interface and test point from the block diagram is present in the netlist.
- Net names and sheet structure are consistent across the hierarchy.
- Component values, tolerances and ratings match the selection record.
- The reviewed revision and netlist are identified for the layout handoff.
