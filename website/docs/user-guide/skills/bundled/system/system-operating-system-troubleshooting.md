---
title: "Operating System Troubleshooting"
sidebar_label: "Operating System Troubleshooting"
description: "Diagnose operating-system faults — boot failures, crashes, driver issues, updates and instability"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Operating System Troubleshooting

Diagnose operating-system faults — boot failures, crashes, driver issues, updates and instability.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/operating-system-troubleshooting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `troubleshooting`, `diagnostics`, `boot`, `crashes`, `it` |
| Related skills | [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics), [`log-analysis`](/docs/user-guide/skills/bundled/system/system-log-analysis), [`file-system-management`](/docs/user-guide/skills/bundled/system/system-file-system-management), [`software-installation`](/docs/user-guide/skills/bundled/system/system-software-installation), [`endpoint-security-management`](/docs/user-guide/skills/bundled/system/system-endpoint-security-management) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Operating System Troubleshooting

Operating-system troubleshooting is the structured process of finding why a computer will not boot, crashes, hangs, behaves inconsistently after an update, or reports hardware errors. It applies to Windows, Linux and macOS alike, with platform-specific tools.

Knowledge-only: no software is required.

## When to Use
- A machine fails to boot, restarts unexpectedly, or shows a stop screen.
- A system became unstable, slow or broken after an update, driver change or install.
- Errors appear in the system event log or kernel messages.
- Planning a safe recovery or rollback path.

Not for: performance measurement (use `system-diagnostics`), log forensics (use `log-analysis`), or installing or rolling back software (use `software-installation`).

## Procedure
1. Gather the symptom precisely: what the user did, what happened, when it started, and whether it is reproducible.
2. Capture the state before changing anything: recent updates, driver changes, new software, hardware changes, disk space and uptime.
3. Collect evidence: event logs or journal, kernel messages, crash dumps, boot logs, SMART or hardware health, and the exact error text.
4. Classify the fault: boot stage (firmware, bootloader, kernel, user session), hardware (disk, memory, thermal), driver, software update or configuration.
5. Form one hypothesis and test it with the least invasive action (safe mode, recovery environment, last known good configuration, rolling back the last change).
6. If the fix works, record the root cause and prevention; if not, return to evidence collection rather than stacking changes.
7. Preserve the original state so recovery is possible (backup, restore point, snapshot).

## Pitfalls
- Changing several things at once, which makes the cause unknowable.
- Ignoring the first error in a log; later errors are often consequences.
- Assuming a hardware fault without checking disk, memory and thermal evidence.
- Losing the evidence by rebooting or clearing logs before reading them.
- Recommending a destructive reinstall before a rollback or recovery has been tried.
- Forgetting that a bad update or driver is the common cause after a change.

## Verification
- Symptom, timeline and last change are recorded.
- Evidence was collected before changes.
- The fault was classified and the tested hypothesis is stated.
- The fix (or rollback) was verified and the root cause recorded.
- The knowledge-only statement is included.
