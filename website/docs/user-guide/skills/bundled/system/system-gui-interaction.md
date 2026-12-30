---
title: "Gui Interaction"
sidebar_label: "Gui Interaction"
description: "Interact with graphical interfaces — screenshots, clicks, keyboard input, menus and accessibility trees"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Gui Interaction

Interact with graphical interfaces — screenshots, clicks, keyboard input, menus and accessibility trees.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/system/gui-interaction` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `system`, `gui`, `interaction`, `accessibility`, `automation`, `desktop` |
| Related skills | [`desktop-application-automation`](/docs/user-guide/skills/bundled/system/system-desktop-application-automation), [`macos-administration`](/docs/user-guide/skills/bundled/system/system-macos-administration), [`file-system-management`](/docs/user-guide/skills/bundled/system/system-file-system-management), [`windows-administration`](/docs/user-guide/skills/bundled/system/system-windows-administration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# GUI Interaction

GUI interaction is how an agent or operator reads and drives a graphical desktop: taking screenshots, locating elements, clicking, typing, using menus and reading the accessibility tree. It is the low-level layer under desktop application automation.

Knowledge-only: no software is required.

## When to Use
- A user asks to perform or explain an action in a desktop app with no API.
- Deciding how to find an element: accessibility tree, menu, keyboard shortcut, or screenshot.
- Planning verification after a GUI action.
- Explaining input, focus and permission behaviour on a platform.

Not for: multi-step app automation design (use `desktop-application-automation`), shell scripting (use `bash-automation` or `powershell-automation`), or administering an OS (use `windows-administration` / `linux-administration` / `macos-administration`).

## Procedure
1. Confirm the target platform, display and window state; bring the target window to the front and confirm it has focus.
2. Read the accessibility tree first; use roles, names and labels rather than pixels.
3. When no accessible element exists, use screenshots and visual reasoning; note the coordinates are display-relative.
4. Perform one action at a time, then re-read the state to confirm it took effect.
5. Prefer keyboard shortcuts and menu paths over clicks on transient elements.
6. If input fails, check permissions (accessibility / input monitoring), focus, and whether a modal dialog is blocking.
7. Record the actions and any screenshots for the user.

## Pitfalls
- Clicking before confirming the window is focused.
- Treating a screenshot coordinate as stable across resolutions, scaling or themes.
- Ignoring a modal dialog that blocks the rest of the UI.
- Typing into the wrong field because the previous action did not complete.
- Forgetting that accessibility and input permissions are granted per app.
- Assuming an action succeeded without re-reading the screen or tree.

## Verification
- Platform, window focus and display scaling are recorded.
- Elements were located via the accessibility tree where possible.
- Each action was followed by a state check.
- Permissions and blockers (dialogs, focus) were checked.
- The knowledge-only statement is included.
