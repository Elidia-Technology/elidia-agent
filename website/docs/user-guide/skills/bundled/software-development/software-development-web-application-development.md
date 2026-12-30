---
title: "Web Application Development — Build web applications — routing, sessions, state, real-time features and security"
sidebar_label: "Web Application Development"
description: "Build web applications — routing, sessions, state, real-time features and security"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Web Application Development

Build web applications — routing, sessions, state, real-time features and security.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/web-application-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `web-app`, `routing`, `sessions`, `security` |
| Related skills | [`frontend-development`](/docs/user-guide/skills/bundled/software-development/software-development-frontend-development), [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`website-development`](/docs/user-guide/skills/bundled/software-development/software-development-website-development), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Web Application Development

Web application development builds interactive, stateful web software: accounts, sessions, routing, data-heavy views, real-time updates and client-server flows. Unlike a website, an application must handle user state, authorisation and concurrent interaction correctly.

Knowledge-only: no software is required.

## When to Use
- Building or changing a web application with accounts, data and interaction.
- Implementing authentication, sessions or role-based access.
- Adding real-time features such as streaming or live updates.
- Structuring client state and server communication.
- Reviewing a web application for security and correctness risks.

Not for: static or content sites (use `website-development`), native mobile apps (use `mobile-application-development`), or backend service design (use `backend-development`).

## Procedure
1. Map the user roles, permissions and the screens each role can reach.
2. Choose a rendering and routing approach that fits the data and interactivity needs.
3. Implement authentication and session handling with secure cookies, expiry and rotation; enforce authorisation on the server for every route and action.
4. Define the client data layer: fetching, caching, invalidation and error policy.
5. Isolate tenant and user data on every query and response; never trust client-supplied identifiers for access.
6. For real-time features, define the transport, reconnect and backpressure behaviour.
7. Protect state-changing actions against cross-site request forgery and abuse.
8. Test the main flows, permission boundaries and failure states.

## Pitfalls
- Authorisation decided in the client or from URL parameters.
- Session cookies without secure, same-site and expiry settings.
- Cross-tenant data access through an unvalidated identifier.
- Real-time connections that leak between users or reconnect forever.
- Client state that survives logout or is shared across accounts.
- Missing rate limits on authentication and expensive actions.
- Trusting a hidden UI element as an access control.

## Verification
- Server-side authorisation is enforced on every route and action.
- Session and cookie settings meet security requirements.
- Tenant and user data isolation is tested.
- Real-time connections handle reconnect and isolation.
- Failure and permission boundaries have tests.
- Main flows are verified in a running application.
