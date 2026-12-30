---
name: macos-administration
description: "Administer macOS hosts — users, launchd, Homebrew, permissions, MDM profiles and system settings."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, macos, administration, operations, it]
    related_skills: [windows-administration, linux-administration, gui-interaction, application-configuration, software-installation]
    category: system
---

# macOS Administration

macOS administration covers the recurring operational tasks on Macs: user accounts, launchd agents and daemons, Homebrew and other package managers, file permissions and privacy controls, configuration profiles and MDM, and System Settings. Methods are described generically; the macOS release decides the exact labels.

Knowledge-only: no software is required.

## When to Use
- Planning or reviewing changes to a Mac (accounts, services, software, profiles).
- Explaining where a macOS setting lives and how to inspect it.
- Interpreting launchd jobs, permission prompts or update behaviour.
- Preparing a change that a macOS administrator will execute.

Not for: driving the GUI directly (use `gui-interaction`), installing software step-by-step (use `software-installation`), or configuring a single app (use `application-configuration`).

## Procedure
1. Confirm the macOS release (`sw_vers`), the hardware architecture (Apple silicon or Intel) and whether the Mac is MDM-managed (`profiles status -type enrollment`).
2. Identify the owning layer: System Settings, `defaults` domains, launchd agents and daemons (`launchctl list`, `/Library/LaunchDaemons`, `/Library/LaunchAgents`), Homebrew (`brew`), permissions and privacy controls, or configuration profiles.
3. Inspect the current state first: `launchctl print`, `defaults read`, `brew list`, `profiles show`.
4. Make the smallest change; prefer System Settings or `defaults` for user preferences and launchd plists for services.
5. Record what changed and how to reverse it.
6. Verify by re-reading the state and checking `log show` for the relevant subsystem.

## Pitfalls
- Editing a system launchd plist in place; use a per-user agent or a managed profile instead.
- Mixing Intel and Apple silicon Homebrew prefixes.
- Assuming a GUI toggle changed the underlying `defaults` value without checking.
- Ignoring Privacy & Security (TCC) prompts, which block automation until granted.
- Forgetting that MDM profiles can override local settings and revert them.
- Deleting files under `/System` or `/Library` that are protected by System Integrity Protection.

## Verification
- macOS release, architecture and enrollment status are recorded.
- Current state was inspected before the change.
- The change and its reversal are documented.
- Post-change state and the relevant unified log entries were re-read.
- The knowledge-only statement is included.
