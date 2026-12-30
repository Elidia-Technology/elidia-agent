---
name: frontend-development
description: "Build frontend interfaces — components, state, accessibility, rendering and user feedback."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, frontend, ui, components, accessibility]
    related_skills: [web-application-development, website-development, full-stack-development, mobile-application-development, software-architecture]
    category: software-development
---

# Frontend Development

Frontend development builds the part of an application users see and interact with: components, client state, data fetching, rendering, accessibility and feedback for loading, empty and error states. The interface should stay predictable across screen sizes, input methods and network conditions.

Knowledge-only: no software is required.

## When to Use
- Building or changing a user interface, component or page.
- Structuring client-side state and data fetching.
- Improving accessibility, responsiveness or perceived performance.
- Reviewing frontend code for correctness and maintainability.

Not for: server-side logic (use `backend-development`), static marketing sites (use `website-development`), or native mobile apps (use `mobile-application-development`).

## Procedure
1. Start from the user flow and the data the screen needs; list the states: loading, empty, error, partial and success.
2. Break the UI into components with clear props and responsibilities; keep presentational components separate from data and side effects.
3. Choose state placement deliberately — local component state, shared store or server cache — and avoid duplicating derived state.
4. Fetch data with explicit loading and error handling; never assume a request succeeds.
5. Make interactions work by keyboard and screen reader: semantic elements, focus management, labels and alt text.
6. Test the layout at the target viewport sizes and with long or missing content.
7. Handle performance: defer non-critical work, avoid unnecessary re-renders, and size images and bundles.
8. Verify with the states, inputs and screen sizes that matter, not just the happy path.

## Pitfalls
- Assuming data exists and crashing on empty or error responses.
- Storing the same data in several places and letting them drift.
- Using non-semantic elements for buttons and links without keyboard support.
- Blocking the UI on every request with no skeleton or fallback.
- Ignoring mobile viewports and touch targets.
- Rendering large lists without virtualisation or pagination.
- Treating a visual check as sufficient without testing the states.

## Verification
- Loading, empty, error and success states are implemented and tested.
- Keyboard navigation and screen-reader labels work for interactive elements.
- Layout is checked at the target viewport sizes.
- Data fetching handles failure and retry.
- No duplicated source of truth for derived data.
- The component is verified with representative data, not only defaults.
