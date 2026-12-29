---
title: "Ci Cd Engineering — Build CI/CD pipelines — builds, tests, artifacts, environments and release automation"
sidebar_label: "Ci Cd Engineering"
description: "Build CI/CD pipelines — builds, tests, artifacts, environments and release automation"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Ci Cd Engineering

Build CI/CD pipelines — builds, tests, artifacts, environments and release automation.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/software-development/ci-cd-engineering` |
| Path | `optional-skills/software-development/ci-cd-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `ci-cd`, `pipelines`, `automation`, `releases` |
| Related skills | [`devops-engineering`](/docs/user-guide/skills/optional/software-development/software-development-devops-engineering), [`software-testing`](/docs/user-guide/skills/bundled/software-development/software-development-software-testing), [`cloud-architecture`](/docs/user-guide/skills/optional/software-development/software-development-cloud-architecture), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security), [`quality-assurance`](/docs/user-guide/skills/bundled/software-development/software-development-quality-assurance) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# CI/CD Engineering

CI/CD engineering builds the automation that takes a change from commit to production: building, testing, packaging artifacts, deploying to environments and controlling releases.

Repository access, runner availability and deployment targets must be supplied by the user; the agent cannot verify that a pipeline runner, registry or environment is configured — confirm with the user before changing pipeline configuration or triggering deployments.

## When to Use
- Creating or improving a CI pipeline.
- Adding automated tests, linting or security checks to a build.
- Designing deployment stages, approvals and rollback.
- Diagnosing a failing build or a slow pipeline.

Not for: infrastructure definition (use `devops-engineering`), or test design (use `software-testing`).

## Procedure
1. Confirm the repository, branches, runners and target environments.
2. Define the pipeline stages: checkout, install, lint, test, build, package, publish, deploy.
3. Cache dependencies and artifacts so builds are fast and reproducible; pin tool versions.
4. Run the same checks locally where possible so failures are reproducible.
5. Separate environments (test, staging, production) with explicit approvals for production.
6. Publish immutable artifacts and record the version with each deployment.
7. Add rollback or redeploy-from-artifact steps.
8. Verify the pipeline on a real branch and record the actual result.

## Pitfalls
- Pipelines that pass locally but differ in CI because versions are unpinned.
- Secrets printed in build logs.
- Tests that need the network or fail intermittently.
- Deploying without an approval gate to production.
- Builds that are not reproducible from the same commit.
- Assuming a deployment succeeded without checking its result.

## Verification
- The pipeline runs from a clean checkout and its result is recorded.
- Tool and dependency versions are pinned.
- Secrets are injected, not stored in the pipeline file.
- Production deployment requires an explicit gate.
- Rollback is defined and tested.
