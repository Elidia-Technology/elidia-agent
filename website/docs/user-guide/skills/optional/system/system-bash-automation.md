---
title: "Bash Automation"
sidebar_label: "Bash Automation"
description: "Automate POSIX shell tasks with Bash — scripts, pipelines, text processing, error handling and scheduling"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Bash Automation

Automate POSIX shell tasks with Bash — scripts, pipelines, text processing, error handling and scheduling.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/system/bash-automation` |
| Path | `optional-skills/system/bash-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `bash`, `shell`, `automation`, `linux`, `scripting` |
| Related skills | [`linux-administration`](/docs/user-guide/skills/bundled/system/system-linux-administration), [`macos-administration`](/docs/user-guide/skills/bundled/system/system-macos-administration), [`powershell-automation`](/docs/user-guide/skills/optional/system/system-powershell-automation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Bash Automation

Bash automation covers writing and running shell scripts for Linux and macOS: arguments, pipelines, text processing, error handling, quoting and scheduling. This skill applies it through the terminal toolset.

The terminal toolset runs the user's shell. Bash and any utilities the script relies on must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Writing or reviewing a Bash script for Linux or macOS tasks.
- Automating file, process, text or log operations.
- Choosing between a one-liner, a script with `set -euo pipefail`, or a more structured language.
- Diagnosing a script that fails under different shells or paths with spaces.

Not for: designing GUI automation (use `desktop-application-automation`), general OS administration concepts (use `linux-administration` or `macos-administration`), or Windows automation (use `powershell-automation`).

## Procedure
1. Confirm the target OS, shell (`bash --version`) and any portability constraints (macOS ships Bash 3.2 and BSD tools).
2. State the goal, inputs and expected outputs; decide whether the script is read-only by default with an explicit flag for changes.
3. Start the script with `#!/usr/bin/env bash` and `set -euo pipefail`; quote every expansion (`"$var"`, `"$@"`).
4. Inspect before acting: list matches before a delete or move; avoid wildcards on untrusted paths.
5. Use explicit exit codes and `trap` for cleanup; check command status instead of ignoring failures.
6. Test on safe data, then verify the resulting state; run `shellcheck` when available.
7. Record the script's arguments, side effects and how to reverse them.

## Pitfalls
- Leaving variables unquoted, which breaks on spaces and glob characters.
- Using `set -e` without understanding its exceptions in pipelines, subshells and conditions.
- Relying on GNU-only flags on macOS or on Bash 4+ features under Bash 3.2.
- Deleting or moving files with a wildcard before listing the matches.
- Running a script as root when the task only needs user permissions.
- Ignoring the exit status of a command inside a pipeline.

## Verification
- OS, shell version and portability constraints are recorded.
- The script uses `set -euo pipefail` and quotes all expansions.
- Destructive operations list matches first and require explicit intent.
- The script was tested on safe data and the resulting state re-checked.
- `shellcheck` was run when available, and side effects/reversal are documented.
