---
title: "Financial Risk Analysis"
sidebar_label: "Financial Risk Analysis"
description: "Measure and stress financial risk — market, credit and liquidity risk, VaR, scenarios, hedging and exposures"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Financial Risk Analysis

Measure and stress financial risk — market, credit and liquidity risk, VaR, scenarios, hedging and exposures.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/finance/financial-risk-analysis` |
| Path | `optional-skills/finance/financial-risk-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `risk`, `var`, `stress-testing`, `hedging` |
| Related skills | [`cash-flow-analysis`](/docs/user-guide/skills/bundled/finance/finance-cash-flow-analysis), [`corporate-finance`](/docs/user-guide/skills/bundled/finance/finance-corporate-finance), [`risk-management`](/docs/user-guide/skills/bundled/business/business-risk-management), [`financial-forecasting`](/docs/user-guide/skills/optional/finance/finance-financial-forecasting) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Financial Risk Analysis

Financial risk analysis measures how market moves, counterparties and funding conditions can affect a firm's value and cash. The work is to identify exposures, quantify them with appropriate methods, stress them, and present the results with their limits.

The terminal toolset runs the user's risk scripts or libraries (Python, R, SQL). Position data, market data, risk factors and model parameters must be supplied by the user; the agent cannot verify that a risk platform or data feed is configured — confirm with the user before giving system-specific steps. This is analysis, not investment advice.

## When to Use
- Measuring market risk exposure to interest rates, FX, commodity or equity moves.
- Computing Value at Risk, expected shortfall or scenario losses.
- Assessing credit exposure, counterparty limits and concentration.
- Stress-testing cash flow, funding and liquidity under adverse scenarios.
- Reviewing hedging instruments, hedge ratios and effectiveness.

Not for: corporate operational risk registers (use `risk-management`), cash forecasting (use `financial-forecasting`), or capital decisions (use `corporate-finance`).

## Procedure
1. Confirm the portfolio or entity, positions, currency, horizon and risk appetite limits.
2. Identify and map exposures to risk factors: rate, FX, price, credit and liquidity.
3. Validate the data: positions reconcile, prices are dated, and missing values are handled explicitly.
4. Choose the method: historical simulation, parametric, Monte Carlo or scenario analysis, and justify it.
5. Compute VaR and expected shortfall with a stated confidence level and holding period; report method limits.
6. Run stress scenarios and sensitivities on the largest exposures, including tail and correlation-break cases.
7. Review hedges: instrument, notional, maturity, basis risk and effectiveness.
8. Summarise exposures against limits, the key vulnerabilities and what the models do not capture.

## Pitfalls
- Assuming normal distributions and ignoring fat tails.
- Using VaR alone, without expected shortfall or stress results.
- Stale or mismatched position and market data.
- Ignoring liquidity risk and the cost of unwinding.
- Presenting model output without its assumptions and limitations.

## Verification
- Positions and risk factors reconcile to the source and are dated.
- Method, confidence level and holding period are stated with justification.
- VaR is reported with expected shortfall and stress scenarios.
- Hedges are assessed for basis risk and effectiveness.
- Exposures are compared against limits and model limits are disclosed.
