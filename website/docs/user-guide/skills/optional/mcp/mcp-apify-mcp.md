---
title: "Apify Mcp"
sidebar_label: "Apify Mcp"
description: "Run Apify Actors as MCP tools through `apify/apify-mcp-server` — turn-key web-scraping, crawling, data-extraction, and content-acquisition pipelines (search ..."
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Apify Mcp

Run Apify Actors as MCP tools through `apify/apify-mcp-server` — turn-key web-scraping, crawling, data-extraction, and content-acquisition pipelines (search engines, social media, e-commerce, reviews, SERP, and 40+ prebuilt Actors) without writing crawler code. Off-by-default: enable by wiring `mcp_servers.apify` with an APIFY_TOKEN.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/mcp/apify-mcp` |
| Path | `optional-skills/mcp/apify-mcp` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `Web-Scraping`, `Crawling`, `Data-Extraction`, `MCP`, `Actors`, `Automation` |
| Related skills | [`playwright-cli`](/docs/user-guide/skills/optional/web-development/web-development-playwright-cli) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Apify MCP

Apify's **apify-mcp-server** exposes Apify Actors as MCP tools. Actors are
turn-key cloud crawlers/scrapers — search-engine results, social media,
e-commerce, reviews, and dozens of prebuilt pipelines — run with a single
`actor.call()` from any connected MCP client. MIT, Apify-maintained.

## When to Use

Use this skill when the user wants structured web extraction at scale without
writing crawler code:

- **Prebuilt Actors** for common sources (Google SERP, Amazon, YouTube, Reddit,
  Twitter/X, eBay, product reviews).
- **Run a named Actor** with input JSON and retrieve its output dataset.
- **Higher-volume / cloud crawling** where a local Playwright script would be
  slow, rate-limited, or need proxy rotation (Apify provides proxies).
- **On-demand pipelines** the user can rerun from MCP without a separate app.

It complements (does not replace) the `playwright-cli` skill: Playwright for
deterministic local browser automation, Apify for hosted, scalable Actors.

## Prerequisites

```bash
npm install -g apify-mcp-server
export APIFY_TOKEN="<your apify account token>"
```

The token is **required** — Actor runs are billed to the Apify account per-run
(usage-based). Confirm availability:

```bash
npx apify-mcp-server --version
```

## Configuration

Wire it as an off-by-default MCP server in `cli-config.yaml` (see
`cli-config.yaml.example`). It stays commented out until the user opts in and
supplies a token:

```yaml
mcp_servers:
  apify:
    command: npx
    args: ["-y", "apify-mcp-server"]
    env:
      APIFY_TOKEN: "<user-supplied>"
    timeout: 300
```

## Core operations

- **List available Actors / tools** — the MCP server exposes an `actor` tool
  (run any Actor by name with input) and discovery helpers.
- **Run an Actor:** call `actor` with `{ name: "<actor-id>", input: {...} }`.
- **Read results:** the run's default dataset is returned as the tool result;
  persist large outputs to a file and report the path.

## Scope notes

- **Off-by-default and paid:** the server requires an Apify token and each Actor
  run consumes account credits/billing. Do not enable it without the user's
  explicit opt-in and token. No secrets in code or chat — the token comes from
  the user's environment/config, never from a hardcoded value.
- **Target scope:** only extract data the user is authorized to access and that
  respects the source's terms of service. Do not use Actors to bypass access
  controls, harvest personal data beyond scope, or attack third parties.
- **Result handling:** write outputs to the working directory and report paths;
  do not fabricate results.

## Related

- `playwright-cli` — deterministic local browser automation (contrast/complement).
- Elidia's built-in browser tool — for in-session browser inspection.
