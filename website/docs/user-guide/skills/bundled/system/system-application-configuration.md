---
title: "Application Configuration"
sidebar_label: "Application Configuration"
description: "Configure applications and services — settings, profiles, defaults, environment and migration"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Application Configuration

Configure applications and services — settings, profiles, defaults, environment and migration.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/application-configuration` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `configuration`, `settings`, `profiles`, `environment`, `it` |
| Related skills | [`software-installation`](/docs/user-guide/skills/bundled/system/system-software-installation), [`file-system-management`](/docs/user-guide/skills/bundled/system/system-file-system-management), [`endpoint-security-management`](/docs/user-guide/skills/bundled/system/system-endpoint-security-management), [`windows-administration`](/docs/user-guide/skills/bundled/system/system-windows-administration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Application Configuration

Application configuration is the practice of changing and managing the settings of installed programs and services safely: locating the right config source, editing it without corruption, applying changes, and migrating or backing up settings.

Knowledge-only: no software is required.

## When to Use
- Explaining where an application keeps its settings and which source wins.
- Planning a configuration change with a rollback.
- Migrating settings between machines or versions.
- Troubleshooting why a setting does not take effect.

Not for: installing or removing software (use `software-installation`), OS-level administration (use the platform administration skill), or diagnosing system faults (use `operating-system-troubleshooting`).

## Procedure
1. Identify the application, its version and how it is launched.
2. Determine the configuration precedence: defaults, system-wide config, user profile, project config, command-line flags or environment variables — and which one wins.
3. Locate the active config source and read it; confirm whether it is user-writable and version-controlled.
4. Back up the file before editing; make the smallest change that achieves the goal.
5. Apply the change through the app's supported mechanism where possible (a settings UI, `defaults write`, a config command, or a reload), rather than editing a cache or binary store.
6. Restart or reload the application/service if required and confirm the setting took effect.
7. Document the changed key, its old value and how to revert it.

## Pitfalls
- Editing a config that is overridden by a higher-precedence source.
- Breaking syntax (quotes, indentation, escaping) in a config file.
- Losing the original file with no backup.
- Changing a setting that is managed by policy or MDM and silently reverted.
- Editing a file the running process rewrote on exit, discarding the change.
- Leaving secrets or tokens in a shared config file.

## Verification
- Application version and configuration precedence are recorded.
- The active config source was located and read before editing.
- A backup was made and the change was minimal.
- The setting's effect was verified after reload/restart.
- The changed key, old value and revert step are documented.
- The knowledge-only statement is included.
