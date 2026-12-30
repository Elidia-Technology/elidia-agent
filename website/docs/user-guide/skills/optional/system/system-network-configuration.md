---
title: "Network Configuration — Configure host networking — interfaces, routes, DNS, firewall rules and connectivity testing"
sidebar_label: "Network Configuration"
description: "Configure host networking — interfaces, routes, DNS, firewall rules and connectivity testing"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Network Configuration

Configure host networking — interfaces, routes, DNS, firewall rules and connectivity testing.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/system/network-configuration` |
| Path | `optional-skills/system/network-configuration` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `network`, `configuration`, `dns`, `firewall`, `routing` |
| Related skills | [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics), [`remote-system-administration`](/docs/user-guide/skills/optional/system/system-remote-system-administration), [`endpoint-security-management`](/docs/user-guide/skills/bundled/system/system-endpoint-security-management), [`virtual-machine-management`](/docs/user-guide/skills/optional/system/system-virtual-machine-management) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Network Configuration

Network configuration covers a host's own networking: interfaces and addresses, routes, DNS resolution, firewall rules and testing connectivity. This skill uses the terminal toolset for inspection and changes.

The terminal toolset runs the user's shell. Network tools and privileges (for example `ip`, `ifconfig`, `nmcli`, `netsh`, firewall command-line tools) must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps. Keep an existing out-of-band session open when changing remote access.

## When to Use
- A host cannot reach the network or a specific service.
- Configuring an interface, static address, route or DNS server.
- Reviewing or changing firewall rules.
- Testing connectivity and interpreting the result.

Not for: diagnosing host resource health (use `system-diagnostics`), administering a remote host (use `remote-system-administration`), or hardening an endpoint (use `endpoint-security-management`).

## Procedure
1. Identify the platform and network manager in use (NetworkManager, `systemd-networkd`, netplan, Windows network stack, macOS network preferences).
2. Inspect the current state: interfaces and addresses, routing table, DNS configuration, active firewall rules and listening ports.
3. State the intended change and its blast radius; keep an existing session open so a mistake does not lock out access.
4. Make the smallest change through the platform's configuration mechanism; prefer persistent configuration over ad-hoc commands when the change should survive reboot.
5. Test: interface state, address, route lookup, DNS resolution, reachability and port connectivity.
6. Record the change, its scope and how to revert it; re-check firewall and remote-access rules for least privilege.

## Pitfalls
- Changing the firewall or remote-access rule while connected only through that path.
- Editing a persistent config without reloading or without checking it parses.
- Mixing ad-hoc commands with the network manager, so the manager overwrites them.
- Leaving DNS or proxy settings inconsistent between system and application.
- Opening a listening port to all interfaces when only a local address is needed.
- Assuming a connection works because ping succeeds; ping may be blocked while the service is reachable or vice versa.

## Verification
- Platform, network manager and current state are recorded.
- The change's blast radius and rollback are documented, with an out-of-band session kept open.
- The change was applied through the supported mechanism and tested (address, route, DNS, port).
- Firewall and remote-access rules follow least privilege.
