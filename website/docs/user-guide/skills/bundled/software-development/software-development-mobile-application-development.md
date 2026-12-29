---
title: "Mobile Application Development"
sidebar_label: "Mobile Application Development"
description: "Build mobile apps — platform structure, offline behaviour, permissions, updates and release"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Mobile Application Development

Build mobile apps — platform structure, offline behaviour, permissions, updates and release.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/mobile-application-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `mobile`, `ios`, `android`, `offline` |
| Related skills | [`frontend-development`](/docs/user-guide/skills/bundled/software-development/software-development-frontend-development), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`web-application-development`](/docs/user-guide/skills/bundled/software-development/software-development-web-application-development), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`quality-assurance`](/docs/user-guide/skills/bundled/software-development/software-development-quality-assurance) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Mobile Application Development

Mobile application development builds apps for phones and tablets: platform conventions, navigation, offline and sync behaviour, permissions, device capabilities and release through app stores. Mobile adds constraints a web app does not have — limited resources, unreliable networks and platform review.

Knowledge-only: no software is required.

## When to Use
- Building or changing a mobile app for iOS, Android or both.
- Designing offline behaviour and synchronisation.
- Adding device features such as camera, location, notifications or storage.
- Preparing an app for store submission.
- Reviewing a mobile app for performance or privacy issues.

Not for: the backend services the app calls (use `api-development`), or web-only applications (use `web-application-development`).

## Procedure
1. Choose the target platforms and the development approach — native, cross-platform or hybrid — from the team and feature needs.
2. Map navigation and the states of each screen, including offline, loading and permission-denied states.
3. Decide what data is stored on the device and how it syncs; define conflict and retry behaviour.
4. Request permissions only when needed, explain why, and handle denial gracefully.
5. Keep the main thread free of I/O and heavy work; measure startup and scroll performance.
6. Handle app lifecycle: background, resume, network loss and low memory.
7. Prepare release settings: signing, versioning, privacy declarations and store metadata.
8. Test on real devices and slow networks, including permission and upgrade paths.

## Pitfalls
- Assuming the network is always available.
- Storing sensitive data unencrypted on the device.
- Requesting all permissions at first launch.
- Blocking the main thread and causing jank.
- Forgetting migration of local data across app versions.
- Ignoring background and resume states.
- Store metadata or privacy declarations that do not match what the app does.

## Verification
- Offline, loading and permission-denied states are handled.
- Sensitive data is encrypted at rest and in transit.
- Performance is measured on target devices.
- Lifecycle transitions are handled and tested.
- Release signing, versioning and privacy declarations are complete.
- The app is tested on real hardware, not only an emulator.
