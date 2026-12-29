---
name: ci-cd-engineering
description: "Build CI/CD pipelines — builds, tests, artifacts, environments and release automation."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, ci-cd, pipelines, automation, releases]
    related_skills: [devops-engineering, software-testing, cloud-architecture, application-security, quality-assurance]
    category: software-development
    requires_toolsets: [terminal]
---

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
