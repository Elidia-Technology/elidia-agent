---
name: enterprise-architecture
description: "Map capabilities, applications, data and technology — current and target architecture, gaps and roadmap."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [business, architecture, capability, roadmap]
    related_skills: [enterprise-digital-transformation, business-process-optimization, risk-management]
    category: business
    requires_toolsets: [terminal]
---

# Enterprise Architecture

An architecture modelling or repository tool (Archi, Structurizr, LeanIX, Sparx EA or similar) must be installed or licensed by the user for interactive modelling; the agent cannot verify that a desktop or SaaS tool is installed — confirm with the user before giving application-specific steps. Inventories, models and diagrams can be produced as text or Markdown from the information the user supplies.

## When to Use
- Documenting current-state capabilities, applications, data and technology.
- Defining a target-state architecture and the gaps to close.
- Producing a sequenced architecture roadmap.

Not for: programme planning (use `enterprise-digital-transformation`) or process redesign (use `business-process-optimization`).

## Procedure
1. Confirm scope, stakeholders, drivers and the decisions the architecture must support.
2. Inventory business capabilities, applications, data and infrastructure from the material supplied.
3. Map dependencies and identify gaps, redundancies and risks.
4. Define target-state principles and components.
5. Sequence a roadmap with dependencies and migration options.
6. Record decisions, assumptions and items to confirm.

## Pitfalls
- Designing a target state disconnected from business capabilities.
- Inventing an inventory the user did not supply.
- Ignoring licensing, integration or cost constraints.
- Producing diagrams without the decisions they support.

## Verification
- Every inventory item traces to supplied evidence or is marked as to confirm.
- Gaps are linked to capabilities and roadmap items.
- Decisions and assumptions are recorded.
- No licensing, cost or integration claim is made without evidence.
