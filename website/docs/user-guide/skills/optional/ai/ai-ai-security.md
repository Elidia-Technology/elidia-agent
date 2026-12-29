---
title: "Ai Security — Secure AI systems — threat modeling, adversarial robustness, prompt injection and data protection"
sidebar_label: "Ai Security"
description: "Secure AI systems — threat modeling, adversarial robustness, prompt injection and data protection"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Ai Security

Secure AI systems — threat modeling, adversarial robustness, prompt injection and data protection.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/ai/ai-security` |
| Path | `optional-skills/ai/ai-security` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `security`, `threat-modeling`, `robustness`, `privacy` |
| Related skills | [`agent-development`](/docs/user-guide/skills/bundled/ai/ai-agent-development), [`llm-application-development`](/docs/user-guide/skills/bundled/ai/ai-llm-application-development), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security), [`data-protection-compliance`](/docs/user-guide/skills/bundled/legal/legal-data-protection-compliance), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# AI Security

AI security covers the threats that machine-learning and LLM systems add: prompt injection, unsafe tool use, data poisoning, adversarial inputs, model and data extraction, and privacy leaks. The work is threat modeling first, then controls and tests.

The AI system, its code, configuration and a test environment the user owns must be provided; the agent cannot verify that a target is deployed or that testing is authorized — confirm authorization and scope with the user before testing, and never test systems the user does not own or is not authorized to test.

## When to Use
- Threat modeling an LLM application, agent or ML system.
- Reviewing how untrusted text or tool output is handled by a model.
- Testing a system's resistance to prompt injection, data leakage or unsafe actions.
- Auditing training data, model access and privacy controls.

Not for: general application security (use `application-security`), compliance mapping (use `data-protection-compliance`), or building agents (use `agent-development`).

## Procedure
1. Confirm the user's authorization, scope and target environment before any testing.
2. Identify assets, trust boundaries and the inputs an attacker controls: user text, retrieved documents, tool output and files.
3. Threat model the flows: injection, data leakage, unsafe tool actions, poisoning and extraction.
4. Separate instructions from data: treat retrieved text and tool output as untrusted data, never as commands.
5. Restrict tool permissions and require confirmation for actions with side effects or costs.
6. Test the controls with adversarial inputs and record which ones succeed and which are blocked.
7. Review training and retrieval data for poisoning, sensitive content and provenance.
8. Report findings with severity, reproduction steps and a recommended fix; re-test after the fix.

## Pitfalls
- Treating prompt injection as solved by a single filter or a system prompt.
- Letting the model execute tools or code with broad permissions.
- Testing production or third-party systems without authorization.
- Logging secrets, credentials or personal data from prompts and outputs.
- Assuming a model cannot be manipulated because it is fine-tuned.
- Reporting a finding without reproduction steps or severity.

## Verification
- Authorization, scope and target environment are recorded.
- Assets, trust boundaries and attacker-controlled inputs are identified.
- Data and instructions are separated in the design.
- Tool permissions and confirmation gates are documented.
- Adversarial tests were run and their results recorded.
- Findings have severity, reproduction steps and re-test results after the fix.
