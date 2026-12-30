---
title: "Virtual Machine Management"
sidebar_label: "Virtual Machine Management"
description: "Manage virtual machines — create, configure, snapshot, network and operate VMs and hypervisors"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Virtual Machine Management

Manage virtual machines — create, configure, snapshot, network and operate VMs and hypervisors.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/system/virtual-machine-management` |
| Path | `optional-skills/system/virtual-machine-management` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `virtualization`, `virtual-machine`, `hypervisor`, `operations` |
| Related skills | [`docker-management`](/docs/user-guide/skills/optional/devops/devops-docker-management), [`network-configuration`](/docs/user-guide/skills/optional/system/system-network-configuration), [`remote-system-administration`](/docs/user-guide/skills/optional/system/system-remote-system-administration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Virtual Machine Management

Virtual machine management covers running and operating VMs: choosing and configuring a hypervisor, creating and configuring guests, snapshots and backups, networking and storage, and resource limits. This skill uses the terminal toolset for host-side operations.

The terminal toolset runs the user's shell. The hypervisor and its command-line tools (for example VirtualBox, VMware, Hyper-V, QEMU/KVM or `virsh`) must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Creating, configuring or operating a virtual machine on a workstation or server.
- Planning snapshots, backups or migration of a VM.
- Reviewing VM networking and storage configuration.
- Troubleshooting a VM that will not start or is slow.

Not for: container management (use `docker-management`), host network configuration (use `network-configuration`), or administering a remote host over SSH (use `remote-system-administration`).

## Procedure
1. Identify the hypervisor, its version, host resources (CPU, memory, disk) and the guest OS required.
2. Check capacity before creating or resizing a VM: CPU overcommit, memory, disk space and network bridging.
3. Create or configure the guest with explicit resource limits, a documented network mode and a storage path.
4. Take a snapshot before risky changes and test that it can be restored; define what a backup excludes.
5. Start the guest, verify boot and network reachability, and record its configuration.
6. For changes, shut down cleanly, apply the change, and verify again; keep a known-good snapshot.

## Pitfalls
- Overcommitting host memory or CPU until the host and guests thrash.
- Assuming a snapshot is a backup; snapshots share storage and are not independent copies.
- Using the wrong network mode (NAT, bridged, host-only) and losing reachability.
- Changing a guest's disk size or controller while a snapshot exists.
- Losing the guest console access by misconfiguring the network or firewall.
- Running a guest without installing the hypervisor's integration tools when needed for shutdown or time sync.

## Verification
- Hypervisor, version, host resources and guest requirements are recorded.
- Capacity was checked before creating or resizing.
- Snapshot/backup was taken and a restore tested before risky changes.
- Guest boot and network reachability were verified.
- The configuration, network mode and restore path are documented.
