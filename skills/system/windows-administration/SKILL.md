---
name: windows-administration
description: "Administer Windows hosts — accounts, services, registry, policy, updates, drivers and event logs."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, windows, administration, operations, it]
    related_skills: [linux-administration, macos-administration, powershell-automation, system-diagnostics, endpoint-security-management]
    category: system
---

# Windows Administration

Windows administration covers the recurring operational tasks on Windows workstations and servers: local accounts and groups, services, scheduled tasks, the registry, Group Policy, Windows Update, drivers and event logs. This skill describes the methods and decision points; the host, its edition and its policies remain the source of truth.

Knowledge-only: no software is required.

## When to Use
- Planning or reviewing changes to a Windows host (accounts, services, policy, updates).
- Explaining where a Windows setting lives and how to inspect it.
- Interpreting Windows event logs, service states or update failures.
- Preparing a change that a Windows administrator will execute.

Not for: writing automation scripts (use `powershell-automation`), diagnosing performance (use `system-diagnostics`), or hardening an endpoint (use `endpoint-security-management`).

## Procedure
1. Confirm the Windows edition and version (`winver`, `systeminfo`), the role (workstation or server), and whether the host is domain-joined or managed by MDM.
2. Identify the owning layer for the change: Settings UI, Control Panel, Group Policy (`gpedit` / `gpresult`), the registry (`reg query`), services (`sc query`), scheduled tasks (`schtasks /query`) or a management tool.
3. Inspect the current state before changing it: read the registry key, policy value, service configuration or log entries.
4. Make the smallest change that satisfies the requirement; prefer the supported management surface (policy or tool) over direct registry edits.
5. Record what changed, where, and how to undo it (exported registry key, policy value, service configuration).
6. Verify by re-reading the state and checking the relevant event log (System, Application, Security, or a service-specific log).

## Pitfalls
- Editing the registry without exporting the key first — a mistyped path can leave a host unbootable or a service broken.
- Confusing local Group Policy with domain policy; `gpresult` shows which wins.
- Changing a service's startup type or account without checking its dependencies.
- Assuming an update installed; Windows Update history and `Get-HotFix` can disagree.
- Forgetting that 32-bit registry views and per-user `HKCU` settings differ from machine-wide keys.
- Applying a change on a server that requires a reboot without a maintenance window.

## Verification
- Edition, version, domain/MDM status and role are recorded.
- The owning layer and current state were inspected before the change.
- The change, its location and its undo step are documented.
- Post-change state and the relevant event log were re-read.
- The knowledge-only statement is included.
