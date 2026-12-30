---
name: software-installation
description: "Install, upgrade and remove software across platforms — package managers, installers, dependencies and rollback."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, software, installation, packages, upgrades, it]
    related_skills: [application-configuration, file-system-management, operating-system-troubleshooting, endpoint-security-management]
    category: system
---

# Software Installation

Software installation covers getting programs onto a machine and keeping them current: package managers, installers, dependency resolution, side-by-side versions, and safe removal or rollback.

Knowledge-only: no software is required.

## When to Use
- Choosing how to install or upgrade software on Windows, Linux or macOS.
- Resolving a failed install, missing dependency or conflicting version.
- Planning a safe uninstall or rollback.
- Comparing a vendor installer against a system package manager.

Not for: configuring the installed app (use `application-configuration`), fixing OS faults after an install (use `operating-system-troubleshooting`), or securing an endpoint (use `endpoint-security-management`).

## Procedure
1. Confirm the platform, architecture and OS release; identify the package manager in use (`apt`, `dnf`, `zypper`, `pacman`, `brew`, `winget`, `choco`, or an MSI/EXE installer).
2. Check the official source and the expected version; prefer the package manager or a signed installer from the vendor.
3. Record the current version and the install location before changing it.
4. Install or upgrade; capture the exit status and any dependency messages.
5. Verify the installed version and that the program runs (a version command or a smoke test).
6. Document how to roll back (previous package version, restore point, uninstaller).
7. For removals, confirm the target and whether user data or config should be preserved.

## Pitfalls
- Installing from an unofficial source or an unsigned installer.
- Mixing package managers that track the same program and corrupting each other's state.
- Ignoring a dependency conflict or forcing an install that breaks other packages.
- Removing an application without checking for shared dependencies.
- Assuming an installer succeeded without running a version or smoke check.
- Installing into a path that needs elevation but running without it.

## Verification
- Platform, architecture, package manager and source are recorded.
- Before-version and install location were captured.
- The install/upgrade command's exit status was checked.
- The installed version and a smoke test were verified.
- The rollback or uninstall path is documented.
- The knowledge-only statement is included.
