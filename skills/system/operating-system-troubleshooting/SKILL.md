---
name: operating-system-troubleshooting
description: "Diagnose operating-system faults — boot failures, crashes, driver issues, updates and instability."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, troubleshooting, diagnostics, boot, crashes, it]
    related_skills: [system-diagnostics, log-analysis, file-system-management, software-installation, endpoint-security-management]
    category: system
---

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
