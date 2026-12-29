---
title: "System Performance Optimization"
sidebar_label: "System Performance Optimization"
description: "Tune system performance — measure bottlenecks, tune CPU, memory, disk, I/O and services"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# System Performance Optimization

Tune system performance — measure bottlenecks, tune CPU, memory, disk, I/O and services.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/system/system-performance-optimization` |
| Path | `optional-skills/system/system-performance-optimization` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `performance`, `tuning`, `optimization`, `cpu`, `memory`, `disk` |
| Related skills | [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics), [`performance-optimization`](/docs/user-guide/skills/optional/software-development/software-development-performance-optimization), [`log-analysis`](/docs/user-guide/skills/bundled/system/system-log-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# System Performance Optimization

System performance optimization is measuring where a machine spends its time and resources, then changing only what the measurement justifies: CPU scheduling, memory and swap, disk and I/O, service startup, power and thermal settings. This skill uses the terminal toolset for measurement and tuning.

The terminal toolset runs the user's shell. Profiling and tuning tools (for example `top`, `perf`, `iostat`, `sysctl` and platform equivalents) must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- A machine is slow and the bottleneck must be identified before tuning.
- Comparing performance before and after a change.
- Deciding whether to add resources, change settings, or fix a misbehaving process.
- Reviewing a proposed tuning change for risk.

Not for: first-pass health measurement (use `system-diagnostics`), application-level optimization (use `performance-optimization`), or log interpretation (use `log-analysis`).

## Procedure
1. Define the workload and the metric that matters (latency, throughput, CPU, memory, disk I/O, power) and record a baseline.
2. Measure under realistic load for a short window; identify the saturated resource and its top consumers.
3. Form one hypothesis about the bottleneck (CPU-bound, memory pressure, swap, disk I/O, thermal throttling, background service).
4. Change one setting at a time: scheduler or power profile, swap behaviour, I/O scheduler, service startup, caching.
5. Re-measure with the same workload and compare against the baseline; keep only changes that help.
6. Record every change, its rationale and how to revert it; avoid persistent tuning that has no measured benefit.

## Pitfalls
- Tuning before measuring, or measuring under a different workload than the baseline.
- Changing multiple settings at once, making the effect of each unknowable.
- Applying kernel or system tuning that is unsupported by the distribution or hardware.
- Ignoring thermal throttling, which makes tuning appear ineffective.
- Optimising a background service at the cost of the user's interactive workload.
- Keeping a persistent change that only helped in a one-off test.

## Verification
- Workload, metric and baseline are recorded.
- The saturated resource and top consumers were identified by measurement.
- Changes were made one at a time and re-measured against the baseline.
- Unsupported or unhelpful changes were reverted.
- Every retained change has a rationale and a revert step.
