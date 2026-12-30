---
title: "Endpoint Security Management"
sidebar_label: "Endpoint Security Management"
description: "Manage endpoint security — hardening, patching, antivirus, firewall, least privilege and incident response"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Endpoint Security Management

Manage endpoint security — hardening, patching, antivirus, firewall, least privilege and incident response.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/endpoint-security-management` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `security`, `endpoint`, `hardening`, `patching`, `it` |
| Related skills | [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security), [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics), [`file-system-management`](/docs/user-guide/skills/bundled/system/system-file-system-management), [`windows-administration`](/docs/user-guide/skills/bundled/system/system-windows-administration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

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
