---
title: "File System Management — Manage files and filesystems — layout, permissions, mounts, backups, cleanup and search"
sidebar_label: "File System Management"
description: "Manage files and filesystems — layout, permissions, mounts, backups, cleanup and search"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# File System Management

Manage files and filesystems — layout, permissions, mounts, backups, cleanup and search.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/file-system-management` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `filesystem`, `storage`, `permissions`, `backup`, `cleanup` |
| Related skills | [`software-installation`](/docs/user-guide/skills/bundled/system/system-software-installation), [`application-configuration`](/docs/user-guide/skills/bundled/system/system-application-configuration), [`endpoint-security-management`](/docs/user-guide/skills/bundled/system/system-endpoint-security-management), [`system-diagnostics`](/docs/user-guide/skills/bundled/system/system-system-diagnostics) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# File System Management

File system management covers organising, searching, securing and maintaining files and filesystems: directory layout, permissions and ownership, mounts and partitions, disk usage, cleanup, and backups.

Knowledge-only: no software is required.

## When to Use
- Explaining or planning a directory layout or storage cleanup.
- Diagnosing permission, ownership or mount problems.
- Planning a backup or restore and checking it works.
- Finding large files or unexpected disk usage.

Not for: diagnosing disk hardware or performance (use `system-diagnostics`), installing software (use `software-installation`), or hardening an endpoint (use `endpoint-security-management`).

## Procedure
1. Identify the platform, filesystem type and mount points (`df -h`, `lsblk`, `mount`, or the Windows Disk Management view).
2. Define the goal: reorganise, free space, fix permissions, mount, or back up.
3. Measure before acting: `du` on the target, file counts, ownership and permissions.
4. Choose the safe method: `mv` over copy-then-delete, explicit paths over wildcards, and a backup or snapshot before bulk changes.
5. Apply least privilege: the minimum read/write/execute needed, correct ownership, and no world-writable modes.
6. For backups, define what is included, how often, where it is stored, and test a restore.
7. Verify: check the resulting layout, permissions, free space, and that the backup can be read.

## Pitfalls
- Running a recursive delete or move on a path that contains unexpected data.
- Using wildcards without listing the matches first.
- Changing ownership or permissions recursively on a system path.
- Copying without preserving permissions, timestamps or extended attributes when they matter.
- Assuming a backup exists because a job was scheduled; test the restore.
- Filling the disk while moving or copying data without checking free space first.

## Verification
- Platform, filesystem type and mount points are recorded.
- Before-state (size, count, permissions) was measured.
- Bulk or destructive operations were preceded by a backup or snapshot.
- Post-state layout, permissions and free space were re-checked.
- The knowledge-only statement is included.
