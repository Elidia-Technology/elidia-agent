---
title: "Full Stack Development — Build full-stack features end to end — frontend, backend, API and persistence wired together"
sidebar_label: "Full Stack Development"
description: "Build full-stack features end to end — frontend, backend, API and persistence wired together"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Full Stack Development

Build full-stack features end to end — frontend, backend, API and persistence wired together.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/full-stack-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `full-stack`, `integration`, `end-to-end`, `delivery` |
| Related skills | [`frontend-development`](/docs/user-guide/skills/bundled/software-development/software-development-frontend-development), [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`database-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-database-architecture), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Full-Stack Development

Full-stack development delivers a feature across every layer it touches — interface, API, business logic and data — so the pieces actually work together. A feature is complete only when the whole path from the user's action to the stored result has been verified.

Knowledge-only: no software is required.

## When to Use
- Building a feature that spans frontend, backend and database.
- Reviewing whether a feature is truly wired end to end.
- Planning the work needed to connect existing pieces.
- Diagnosing a bug that could live in any layer.

Not for: deep work in a single layer (use `frontend-development`, `backend-development` or `database-architecture`), or designing the API contract alone (use `api-development`).

## Procedure
1. Trace the complete path before writing code: user action → UI state → API call → server handling → database → response → UI update.
2. Define the contract once: request and response shapes, status codes, error cases and types — shared by both sides.
3. Build from the data outwards: schema first, then service, then endpoint, then UI, so each layer matches the next.
4. Keep field names, types and validation consistent across every layer; a mismatch is a defect.
5. Enforce authorisation on the server for the new path, and check tenant and user scoping.
6. Wire loading, error and empty states in the UI for the new path.
7. Test the path at the boundaries — API call, service rule, database write and UI behaviour — not just each layer in isolation.
8. Verify the feature in a running environment end to end before reporting it done.

## Pitfalls
- Building each layer to a different assumed contract.
- Mocking the API in tests and never verifying the real connection.
- Authorisation enforced only in the UI.
- Forgetting error and empty states in the UI.
- Leaving a layer half-wired and calling it complete.
- Assuming a shared type is enforced when each side defines its own.
- Not checking the feature in a running system.

## Verification
- The full path is traced and verified in a running environment.
- Contracts match across UI, API and database.
- Server-side authorisation is enforced for the new path.
- Loading, error and empty states are handled.
- Tests cover the boundaries, not only isolated units.
- No layer is left unwired.
