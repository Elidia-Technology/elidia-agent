---
title: "Powershell Automation"
sidebar_label: "Powershell Automation"
description: "Automate Windows and cross-platform tasks with PowerShell — objects, pipelines, remoting and modules"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Powershell Automation

Automate Windows and cross-platform tasks with PowerShell — objects, pipelines, remoting and modules.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/system/powershell-automation` |
| Path | `optional-skills/system/powershell-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `powershell`, `automation`, `windows`, `scripting` |
| Related skills | [`windows-administration`](/docs/user-guide/skills/bundled/system/system-windows-administration), [`desktop-application-automation`](/docs/user-guide/skills/bundled/system/system-desktop-application-automation), [`bash-automation`](/docs/user-guide/skills/optional/system/system-bash-automation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# PowerShell Automation

PowerShell automates Windows and cross-platform administration with objects and pipelines rather than plain text: cmdlets, providers, modules, remoting and scheduled scripts. This skill covers designing and running PowerShell automation through the terminal toolset.

The terminal toolset runs the user's shell. PowerShell (Windows PowerShell 5.1 or PowerShell 7 `pwsh`) and any required modules must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Writing or reviewing a PowerShell script for Windows or cross-platform tasks.
- Automating file, process, service, registry or event-log operations.
- Choosing between a one-liner and a reusable script with parameters.
- Diagnosing a script that behaves differently under Windows PowerShell and `pwsh`.

Not for: designing GUI automation (use `desktop-application-automation`), general OS administration concepts (use `windows-administration`), or POSIX shell scripting (use `bash-automation`).

## Procedure
1. Confirm the PowerShell edition and version (`$PSVersionTable`), the OS and whether the script must run on both Windows PowerShell 5.1 and PowerShell 7.
2. State the goal, inputs and expected output; decide whether the script should be read-only by default with an explicit switch for changes.
3. Prefer cmdlets and typed objects over string parsing; use `Get-*` to inspect before `Set-*` or `Remove-*`.
4. Write parameters with validation, use `-WhatIf`/`-Confirm` for destructive operations, and set `$ErrorActionPreference = 'Stop'` with explicit `try`/`catch`.
5. Use `Join-Path` and the provider paths rather than string concatenation; handle spaces in paths.
6. Test on safe data first, then verify the resulting state; check exit codes and `$LASTEXITCODE` for native commands.
7. Record the script's parameters, side effects and how to reverse them.

## Pitfalls
- Assuming `pwsh` and Windows PowerShell 5.1 behave identically.
- Continuing after a non-terminating error because `$ErrorActionPreference` was not set.
- Parsing formatted text output instead of using the objects returned by cmdlets.
- Running a destructive command without `-WhatIf` or confirmation.
- Hard-coding paths, credentials or machine names in the script.
- Ignoring the execution policy or module availability on the target machine.

## Verification
- PowerShell edition/version and OS are recorded.
- The script has validated parameters and explicit error handling.
- Destructive operations are gated by confirmation or `-WhatIf`.
- The script was tested on safe data and the resulting state re-checked.
- Side effects and reversal are documented.
