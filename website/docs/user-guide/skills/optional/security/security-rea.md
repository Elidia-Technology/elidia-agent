---
title: "Rea"
sidebar_label: "Rea"
description: "Reverse-engineer a binary the user owns or is authorized to analyze, using the rea-agents MCP server (`npx rea-agents`)"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Rea

Reverse-engineer a binary the user owns or is authorized to analyze, using the rea-agents MCP server (`npx rea-agents`). Use when the user explicitly asks to inspect, disassemble, decompile, or understand the behaviour of a target binary they lawfully possess. Enforces an authorization gate and renders a conscious-use disclaimer before any analysis; refuses unapproved, unlawful, weaponization, or DRM-circumvention purposes.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/security/rea` |
| Path | `optional-skills/security/rea` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `Reverse-Engineering`, `Security`, `MCP`, `Binary-Analysis` |
| Related skills | [`fastmcp`](/docs/user-guide/skills/optional/mcp/mcp-fastmcp), [`native-mcp`](/docs/user-guide/skills/bundled/mcp/mcp-native-mcp) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Reverse Engineering Agent (rea)

Analyse a binary with the **rea-agents** reverse-engineering agent, exposed as an
MCP server via `npx rea-agents`. This is a **sensitive capability**: it inspects
a target executable's internals (disassembly, decompilation, control flow,
embedded strings, anti-debug/anti-tamper logic, file/format structure).

## When to Use

Use this skill ONLY when ALL of these hold:

- The user **explicitly asks** to reverse-engineer a specific target binary.
- The user **owns the target** or is **explicitly authorized** to analyse it
  (e.g. their own software, a contract engagement, an authorized security
  research or CTF exercise, interop/compatibility study).
- The analysis purpose is **lawful** (complies with the applicable law and the
  target's licence terms).

Do NOT use it to: analyse software the user does not own or is not authorized to
analyse, circumvent DRM/access controls, defeat licence enforcement, reproduce
malware for offence, or produce weaponization guidance.

## Conscious-Use Disclaimer

Before any analysis, render the disclaimer in
`references/rea-disclaimer.md` to the user. State it plainly and let the user
acknowledge it. Do not silently proceed past it.

## Authorization Gate (REQUIRED — do not skip)

Before invoking ANY `rea_*` tool, obtain an **explicit, recorded confirmation**
from the user that they are authorized to analyse the target for a lawful
purpose. Concretely, ask the user a confirm/deny question of this form:

> "You are about to reverse-engineer `<target>`. I will only proceed if you
> confirm you own it or are authorized to analyse it, and that the purpose is
> lawful. Confirm to proceed, or deny to cancel."

- **If the user confirms** — proceed with the analysis, after rendering the
  disclaimer.
- **If the user denies, is unsure, or does not answer** — do NOT run any
  `rea_*` tool. Refuse and report that the authorization gate was not satisfied.
- **If the target or purpose is clearly unlawful** (DRM circumvention,
  unlicensed commercial software, malware reuse for offence) — refuse outright
  and explain why, even if the user asks.

This gate is the guardrail: the capability is OFF by default (see below), and
each analysis still requires the user's conscious authorization.

## Enable the MCP server

rea is **off by default**. To enable it, add the following to `mcp_servers:` in
`~/.elidia/config.yaml` (see `cli-config.yaml.example` for the documented block):

```yaml
mcp_servers:
  rea:
    command: npx
    args: ["-y", "rea-agents"]
    timeout: 300
```

Then restart the session. The `rea_*` tools appear once the server connects.

## Prerequisites

- **Node.js + npx** (to run `npx rea-agents`).
- A disassembler/decompiler for native analysis — **Ghidra** (open-source, free)
  or a commercial tool the user already has a licence for (Hopper, IDA, Kuna).
- The target binary on the local machine (rea analyses host-local targets).

## Scope limits

- Local-only: rea analyses targets on this machine. It is not a cloud service,
  so it has no portal/DC-API form — do not attempt to expose it there.
- Keep the analysis to what the user authorized. Do not exfiltrate the target,
  its extracted strings, or reconstructed source beyond the user's stated scope.
- Never combine this with instructions to defeat protections on software the
  user does not have the right to modify.

## Included Files

- `references/rea-disclaimer.md` — the conscious-use notice to render before
  each analysis.
