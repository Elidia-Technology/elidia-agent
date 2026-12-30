---
name: devops-engineering
description: "Run DevOps — environments, deployment, monitoring, incident response and infrastructure as code."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, devops, deployment, monitoring, infrastructure]
    related_skills: [cloud-architecture, ci-cd-engineering, application-security, performance-optimization, software-architecture]
    category: software-development
    requires_toolsets: [terminal]
---

# DevOps Engineering

DevOps engineering connects development and operations: repeatable environments, automated deployment, monitoring and alerting, incident response and infrastructure defined as code.

Access to servers, cloud accounts and CI systems must be supplied and authorized by the user; the agent cannot verify that an environment exists or is configured — confirm the target and permissions before changing anything, and prefer non-production environments for experiments.

## When to Use
- Setting up or reviewing environments and deployment processes.
- Diagnosing a service outage or unhealthy deployment.
- Adding monitoring, alerts and health checks.
- Writing or reviewing infrastructure as code.
- Planning a rollback or recovery procedure.

Not for: designing pipelines in detail (use `ci-cd-engineering`), cloud architecture decisions (use `cloud-architecture`), or application performance tuning (use `performance-optimization`).

## Procedure
1. Confirm the target environment, its access and the current state before changing anything.
2. Define the desired state as code: infrastructure, configuration and secrets referenced from a secret manager.
3. Make deployments repeatable: versioned artifacts, automated steps, health checks and rollback.
4. Add observability: logs, metrics, traces, health endpoints and alerts tied to symptoms.
5. Run changes through review and staging first; never edit production directly.
6. Document incident response: who is paged, how to roll back, and where the runbooks are.
7. Verify the deployed service responds and the health checks pass.
8. Record changes so the next person can reproduce them.

## Pitfalls
- Editing production servers by hand and losing the change.
- Secrets in code, scripts or logs.
- Alerts that fire on noise or miss the actual failure.
- Deployments without health checks or rollback.
- Infrastructure changes made outside version control.
- Assuming a service is running without checking health.

## Verification
- The target environment and access are confirmed.
- Infrastructure and configuration are versioned as code.
- Deployments include health checks and rollback.
- Alerts and dashboards exist for the critical paths.
- The running service is verified after the change.
