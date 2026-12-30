---
title: "System Diagnostics — Diagnose system health — CPU, memory, disk, processes, services and hardware from live evidence"
sidebar_label: "System Diagnostics"
description: "Diagnose system health — CPU, memory, disk, processes, services and hardware from live evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# System Diagnostics

Diagnose system health — CPU, memory, disk, processes, services and hardware from live evidence.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/system-diagnostics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `diagnostics`, `performance`, `health`, `hardware`, `it` |
| Related skills | [`log-analysis`](/docs/user-guide/skills/bundled/system/system-log-analysis), [`operating-system-troubleshooting`](/docs/user-guide/skills/bundled/system/system-operating-system-troubleshooting), [`system-performance-optimization`](/docs/user-guide/skills/optional/system/system-system-performance-optimization), [`linux-administration`](/docs/user-guide/skills/bundled/system/system-linux-administration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# System Diagnostics

System diagnostics is measuring a machine's current state to find what is wrong or what is limiting it: CPU, memory, disk and I/O, processes, services, network and hardware health.

Knowledge-only: no software is required.

## When to Use
- A machine is slow, unresponsive or running out of resources.
- You need a baseline of health before a change or to compare after.
- A service or process is consuming unexpected resources.
- You need to decide whether a problem is hardware or software.

Not for: tuning performance (use `system-performance-optimization`), reading logs (use `log-analysis`), or fixing boot or crash faults (use `operating-system-troubleshooting`).

## Procedure
1. State the symptom and the time window; check uptime and whether the problem is current or historical.
2. Collect a snapshot: CPU load and top processes, memory and swap, disk space and I/O, process states, service health, temperature or thermal throttling.
3. Compare against the baseline: is usage sustained or bursty, which process owns the resource, is there a recent change?
4. Isolate the resource: CPU-bound, memory-bound, I/O-bound, network-bound, or a service failure.
5. Correlate with logs and recent changes (updates, new software, configuration).
6. Report the evidence (numbers, top consumers, timestamps) and the most likely cause, clearly separating observed facts from inference.
7. If the cause is not clear, specify what additional data would distinguish the remaining hypotheses.

## Pitfalls
- Judging from one snapshot instead of a short window.
- Blaming the top CPU process without checking memory pressure, swap or I/O.
- Ignoring container or VM limits that cap what the host shows.
- Assuming a hardware fault before checking thermal and disk health.
- Running the diagnostic after a reboot, losing the state that caused the symptom.
- Presenting an inference as a measured fact.

## Verification
- Symptom, time window and uptime are recorded.
- CPU, memory, disk, I/O, processes and services were measured.
- Top consumers and recent changes were identified with timestamps.
- Observed facts are separated from inferences.
- Remaining hypotheses and the data needed to resolve them are listed.
- The knowledge-only statement is included.
