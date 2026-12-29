---
title: "Application Security — Secure applications — threat modeling, input validation, authn/authz, secrets and dependency risk"
sidebar_label: "Application Security"
description: "Secure applications — threat modeling, input validation, authn/authz, secrets and dependency risk"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Application Security

Secure applications — threat modeling, input validation, authn/authz, secrets and dependency risk.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/software-development/application-security` |
| Path | `optional-skills/software-development/application-security` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `security`, `threat-modeling`, `authentication`, `vulnerabilities` |
| Related skills | [`devops-engineering`](/docs/user-guide/skills/optional/software-development/software-development-devops-engineering), [`cloud-architecture`](/docs/user-guide/skills/optional/software-development/software-development-cloud-architecture), [`data-protection-compliance`](/docs/user-guide/skills/bundled/legal/legal-data-protection-compliance), [`web-pentest`](/docs/user-guide/skills/optional/security/security-web-pentest), [`quality-assurance`](/docs/user-guide/skills/bundled/software-development/software-development-quality-assurance) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Application Security

Application security finds and fixes weaknesses in software before they are exploited: threat modeling, input validation, authentication and authorization, secret handling, dependency risk and secure configuration.

The codebase and any test environment must be provided by the user; the agent cannot verify that an application is deployed or that a vulnerability scanner is configured — confirm with the user before running tools or acting on findings, and never test systems the user does not own or is not authorized to test.

## When to Use
- Reviewing a feature or change for security risks.
- Threat modeling a new system or data flow.
- Auditing authentication, authorization or session handling.
- Checking dependencies and configuration for known risks.

Not for: general quality review (use `quality-assurance`), compliance mapping (use `data-protection-compliance`), or penetration testing of third-party systems.

## Procedure
1. Identify assets, trust boundaries and the data that must be protected.
2. Threat model the flows: who can reach what, and where untrusted input enters.
3. Validate and encode input at every boundary; use parameterized queries and output encoding.
4. Verify authentication and authorization on the server for every protected action, including tenant isolation.
5. Keep secrets in configuration or a secret manager, never in source or logs; rotate exposed ones.
6. Audit dependencies for known vulnerabilities and pin versions.
7. Configure secure defaults: least privilege, no wildcard CORS, safe headers, rate limits.
8. Test the controls: authorization bypass, injection, broken access and failure handling.

## Pitfalls
- Client-side authorization treated as sufficient.
- Secrets committed to source control.
- Trusting user-supplied IDs for access decisions.
- Disabling TLS verification or using insecure defaults.
- Dependency vulnerabilities left unpatched.
- Error messages that expose stack traces or internal details.
- Testing production or third-party systems without authorization.

## Verification
- Assets, boundaries and threats are documented.
- Authorization is enforced server-side and tested.
- Inputs are validated and encoded.
- Secrets are not in source or logs.
- Dependency audit results are reviewed.
- Security tests cover the main abuse cases.
