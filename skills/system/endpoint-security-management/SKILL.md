---
name: endpoint-security-management
description: "Manage endpoint security — hardening, patching, antivirus, firewall, least privilege and incident response."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, security, endpoint, hardening, patching, it]
    related_skills: [application-security, system-diagnostics, file-system-management, windows-administration]
    category: system
---

# Endpoint Security Management

Endpoint security management covers protecting laptops, desktops and servers: reducing attack surface, keeping software patched, configuring antivirus and firewall, enforcing least privilege, and responding to suspicious activity.

Knowledge-only: no software is required.

## When to Use
- Planning hardening or a security baseline for a workstation or server.
- Reviewing patch status, antivirus state, firewall rules or account privileges.
- Responding to a suspected compromise or malicious file.
- Preparing an audit of endpoint controls.

Not for: application-level vulnerabilities (use `application-security`), performance diagnosis (use `system-diagnostics`), or file-system housekeeping (use `file-system-management`).

## Procedure
1. Establish scope: which endpoints, OS versions, management tooling and compliance baseline apply.
2. Inventory the controls: patch level, antivirus/EDR status, firewall configuration, disk encryption, account privileges and admin rights, remote-access services.
3. Identify gaps against the baseline and prioritise by risk (exposed services, missing patches, excessive privileges).
4. Apply changes through the management tool or supported policy; record each change and its rollback.
5. For suspicious activity: isolate the endpoint from the network, preserve volatile evidence, capture logs, and follow the incident-response plan.
6. Verify the controls are active and report the evidence with dates and versions.

## Pitfalls
- Disabling antivirus or firewall "temporarily" and leaving it disabled.
- Granting standing administrator rights when least privilege would suffice.
- Treating a single scan as proof of clean; verify EDR status and definitions.
- Changing firewall or remote-access rules and locking out the administrator.
- Destroying evidence by cleaning or rebooting before capture.
- Assuming a control is enforced by policy without checking the endpoint state.

## Verification
- Scope, OS versions and baseline are recorded.
- Control inventory and gaps are listed with evidence.
- Changes were made through managed policy with rollback noted.
- Incident steps preserved evidence before any cleanup.
- Active controls were re-checked with dates and versions.
- The knowledge-only statement is included.
