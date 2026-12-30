---
name: financial-planning
description: "Build financial plans and forecasts — revenue, costs, cash, scenarios and runway with stated assumptions."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [business, finance, forecast, cash]
    related_skills: [business-planning, risk-management, excel-author, 3-statement-model]
    category: business
    requires_toolsets: [terminal]
---

# Financial Planning

A spreadsheet or modelling tool (Excel, Google Sheets, an openpyxl-based workflow or an FP&A system) must be installed or accessible by the user for building models; the agent cannot verify that a desktop application or connected system is available — confirm with the user before giving application-specific steps. The `excel-author` skill can build the workbook once the model structure is agreed.

## When to Use
- Building a budget, forecast or multi-scenario financial plan.
- Assessing runway, break-even or the financial impact of a decision.
- Reviewing a plan for hidden assumptions and consistency.

Not for: tax, audit or investment advice — flag where a qualified accountant is needed — or writing the business plan narrative (use `business-planning`).

## Procedure
1. Confirm the planning horizon, currency, unit and the decisions the plan supports.
2. Define the drivers (volume, price, headcount, churn) and base assumptions with sources.
3. Build revenue, cost and cash forecasts and check that the statements tie.
4. Run base, downside and upside scenarios and sensitivities.
5. Compute runway, break-even and key ratios.
6. Present assumptions, risks and monitoring metrics.

## Pitfalls
- Hardcoded numbers that hide the assumptions behind them.
- Statements that do not tie across revenue, cost and cash.
- A single scenario presented as the plan.
- Ignoring working capital and timing of cash.

## Verification
- Every driver has a source or an explicit assumption label.
- The statements tie and cash reconciles.
- Scenarios use consistent assumptions.
- All assumptions are listed for review.
