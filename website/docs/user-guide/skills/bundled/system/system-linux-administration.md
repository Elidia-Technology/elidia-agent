---
title: "Linux Administration"
sidebar_label: "Linux Administration"
description: "Administer Linux hosts — users, permissions, systemd services, packages, storage, kernels and logs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Linux Administration

Administer Linux hosts — users, permissions, systemd services, packages, storage, kernels and logs.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/linux-administration` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `linux`, `administration`, `operations`, `it` |
| Related skills | [`windows-administration`](/docs/user-guide/skills/bundled/system/system-windows-administration), [`macos-administration`](/docs/user-guide/skills/bundled/system/system-macos-administration), [`bash-automation`](/docs/user-guide/skills/optional/system/system-bash-automation), [`log-analysis`](/docs/user-guide/skills/bundled/system/system-log-analysis), [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Linux Administration

Linux administration covers the day-to-day operation of a Linux host: users and groups, file permissions, systemd units, package management, storage and filesystems, kernels, networking basics and logs. Methods are described generically; the distribution's package manager and conventions decide the exact commands.

Knowledge-only: no software is required.

## When to Use
- Planning or reviewing changes to a Linux server or workstation.
- Explaining where a Linux setting lives and how to inspect it.
- Interpreting service states, boot problems, permission errors or package issues.
- Preparing a change that a Linux administrator will execute.

Not for: writing shell automation (use `bash-automation`), deep performance tuning (use `system-performance-optimization`), or log forensics (use `log-analysis`).

## Procedure
1. Identify the distribution and release (`/etc/os-release`), the init system (systemd, OpenRC, SysVinit) and the role of the host.
2. Identify the owning layer: user management (`useradd`, `usermod`, `passwd`), permissions (`chmod`, `chown`, ACLs), systemd units (`systemctl`, `journalctl`), packages (`apt`, `dnf`, `zypper`, `pacman`), storage (`lsblk`, `df`, `mount`, `fstab`), or the kernel (`uname -r`, `dmesg`).
3. Inspect the current state before changing anything: `systemctl status`, `journalctl -u <unit>`, `ls -l`, `df -h`, package logs.
4. Make the smallest change; prefer distribution tools and declarative configuration over ad-hoc edits.
5. Record what changed and how to reverse it (package downgrade, unit override, fstab entry).
6. Verify by re-reading the state and checking the service journal or system log.

## Pitfalls
- Editing a systemd unit file in place; use a drop-in override under `/etc/systemd/system/<unit>.d/`.
- Running a package manager while another instance holds the lock.
- Changing permissions recursively on the wrong path, or using world-writable modes.
- Forgetting to run `systemctl daemon-reload` after a unit change.
- Assuming a command exists on every distribution; check before recommending it.
- Changing firewall rules or SSH configuration without keeping an existing session open to test.

## Verification
- Distribution, release and init system are recorded.
- Current state was inspected before the change.
- The change and its reversal are documented.
- Post-change state and the service journal or system log were re-read.
- The knowledge-only statement is included.
