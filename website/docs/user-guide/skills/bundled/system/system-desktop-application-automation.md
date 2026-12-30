---
title: "Desktop Application Automation"
sidebar_label: "Desktop Application Automation"
description: "Automate desktop applications — UI scripting, window control, clipboard, macros and batch operations"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Desktop Application Automation

Automate desktop applications — UI scripting, window control, clipboard, macros and batch operations.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/desktop-application-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `automation`, `desktop`, `ui-scripting`, `macros`, `productivity` |
| Related skills | [`gui-interaction`](/docs/user-guide/skills/bundled/system/system-gui-interaction), [`powershell-automation`](/docs/user-guide/skills/optional/system/system-powershell-automation), [`bash-automation`](/docs/user-guide/skills/optional/system/system-bash-automation), [`application-configuration`](/docs/user-guide/skills/bundled/system/system-application-configuration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Desktop Application Automation

Desktop application automation drives GUI programs on a user's machine to repeat tasks: opening documents, filling forms, exporting reports, renaming batches or moving data between apps. It complements CLI automation when no command-line interface exists.

Knowledge-only: no software is required.

## When to Use
- A task must be repeated across desktop apps that expose no API or CLI.
- Explaining which automation approach fits: UI automation, keyboard macros, clipboard, or app-native scripting.
- Planning a safe automation that a user or script will run.
- Designing error handling and verification for a GUI workflow.

Not for: writing the actual GUI-driving script (use `gui-interaction`), OS shell scripting (use `powershell-automation` or `bash-automation`), or changing app settings (use `application-configuration`).

## Procedure
1. Check whether the app has a CLI, API or scripting interface; prefer it over GUI automation.
2. Identify the smallest reliable target: menu command, keyboard shortcut, accessibility element, or image/coordinates (last resort).
3. Confirm the environment: OS, display scaling, language and keyboard layout, window state and permissions (accessibility / automation access).
4. Build the automation in small steps and verify after each: focus the window, select the element, perform the action, confirm the result.
5. Add waits for UI readiness rather than fixed sleeps, and fail with a clear error if the expected state is not reached.
6. Make the script idempotent and safe to re-run; avoid destructive actions without confirmation.
7. Test on a copy of the data and record how to stop a runaway automation.

## Pitfalls
- Hard-coded screen coordinates, which break on resolution, scaling or language changes.
- Fixed sleeps instead of waiting for the UI to be ready.
- Automating with the wrong keyboard layout or input method.
- Acting on the focused window without confirming which app has focus.
- Ignoring accessibility permissions, which make input silently fail.
- Automating a destructive action with no confirmation or dry-run step.

## Verification
- The app was checked for a CLI/API before choosing GUI automation.
- Environment, permissions and window state are recorded.
- Each step verifies the expected state before continuing.
- The automation is idempotent, stoppable and tested on safe data.
- The knowledge-only statement is included.
