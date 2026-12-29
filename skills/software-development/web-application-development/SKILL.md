---
name: web-application-development
description: "Build web applications — routing, sessions, state, real-time features and security."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, web-app, routing, sessions, security]
    related_skills: [frontend-development, backend-development, website-development, api-development, application-security]
    category: software-development
---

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
