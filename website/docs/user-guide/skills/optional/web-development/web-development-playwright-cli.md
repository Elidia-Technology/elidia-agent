---
title: "Playwright Cli"
sidebar_label: "Playwright Cli"
description: "Automate a real browser with Microsoft's Playwright CLI (`@playwright/cli`) — open pages, click, type, fill, screenshot, trace/video, accessibility snapshots..."
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Playwright Cli

Automate a real browser with Microsoft's Playwright CLI (`@playwright/cli`) — open pages, click, type, fill, screenshot, trace/video, accessibility snapshots, and run Playwright test scripts against web apps. Use when the user needs deterministic browser automation, E2E testing, or UI verification beyond what Elidia's browser tool covers. Off-by-default: enable by installing `@playwright/cli`.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/web-development/playwright-cli` |
| Path | `optional-skills/web-development/playwright-cli` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | Apache-2.0 |
| Platforms | linux, macos, windows |
| Tags | `Browser-Automation`, `Web`, `Testing`, `Screenshots`, `E2E` |
| Related skills | [`fastmcp`](/docs/user-guide/skills/optional/mcp/mcp-fastmcp), [`native-mcp`](/docs/user-guide/skills/bundled/mcp/mcp-native-mcp) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Playwright CLI

Microsoft's **@playwright/cli** — deterministic browser automation for coding
agents and E2E testing. It drives a real Chromium/Firefox/WebKit browser:
open/goto, click, type, fill, screenshot, network observation, accessibility
snapshots, tracing/video. Apache-2.0, Microsoft-maintained, free.

## When to Use

Use this skill when the user asks for browser automation or UI verification that
the built-in browser tool does not cover well — for example:

- deterministic **screenshots** of a page or flow (before/after UI changes).
- **E2E / smoke tests** against a web app the user is building.
- **accessibility snapshots** (ARIA tree) for a11y verification.
- **tracing / video** of a user flow for debugging.
- scripting a repeatable browser interaction (login → navigate → assert → capture).

It complements (does not replace) Elidia's built-in browser tool.

## Prerequisites

```bash
npm install -g @playwright/cli
npx playwright install chromium   # install the browser the first time
```

Confirm it is available before use:

```bash
npx playwright --version
```

## Core operations

- **Open a page:** `npx playwright open <url>` (interactive) or a script with
  `page.goto(url)`.
- **Screenshot:** `page.screenshot({ path: "out.png", fullPage: true })`.
- **Click / type / fill:** `page.click(sel)`, `page.fill(sel, value)`,
  `page.type(sel, text)`.
- **Accessibility snapshot:** `page.accessibility.snapshot()`.
- **Trace / video:** `page.context().tracing.start()`, then
  `page.context().tracing.stop({ path: "trace.zip" })`.
- **Test runner:** `npx playwright test` for spec files under `tests/`.

## Scope notes

- This runs a real browser on the user's machine. It is **off-by-default** — the
  user must install `@playwright/cli` and the browser first; the skill only
  documents and guides use.
- Keep to the user's stated target. Do not use it to automate access the user is
  not authorized to have, or to exfiltrate data beyond the user's scope.
- Screenshots/traces are artifacts the user asked for; write them to the
  working directory and report the paths. Never fabricate results — capture and
  report what actually happened in the browser.

## Related

- `apify-mcp` — for higher-volume scraping pipelines via Apify Actors.
- Elidia's built-in browser tool — for in-session browser inspection.
