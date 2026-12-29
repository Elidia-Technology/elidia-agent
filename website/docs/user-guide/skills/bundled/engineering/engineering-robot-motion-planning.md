---
title: "Robot Motion Planning"
sidebar_label: "Robot Motion Planning"
description: "Robot motion planning — configuration space, sampling and optimisation planners, collision checks, trajectories"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Robot Motion Planning

Robot motion planning — configuration space, sampling and optimisation planners, collision checks, trajectories.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/engineering/robot-motion-planning` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `robotics`, `motion-planning`, `trajectory`, `path-planning` |
| Related skills | [`robotics-engineering`](/docs/user-guide/skills/bundled/engineering/engineering-robotics-engineering), [`control-systems`](/docs/user-guide/skills/bundled/engineering/engineering-control-systems), [`sensor-integration`](/docs/user-guide/skills/bundled/engineering/engineering-sensor-integration), [`embedded-systems`](/docs/user-guide/skills/bundled/engineering/engineering-embedded-systems) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Robot Motion Planning

Robot motion planning finds a collision-free, dynamically feasible path from start to goal in the robot's configuration space, then turns it into a timed trajectory a controller can follow. The work is choosing the right planner for the problem, validating it against real geometry and constraints, and measuring planning time and success rate.

Knowledge-only: no software is required.

## When to Use
- Choosing and configuring a planner for a robot arm, mobile base or manipulator.
- Defining configuration space, collision models and constraints for a task.
- Turning a geometric path into a time-parameterised trajectory.
- Diagnosing a planner that fails, is too slow or produces jerky motion.

Not for: building the robot platform (use `robotics-engineering`), tuning the feedback controller (use `control-systems`), or sensor selection (use `sensor-integration`).

## Procedure
1. Define the configuration space: degrees of freedom, joint limits, workspace bounds and the goal tolerance.
2. Build the collision model: robot geometry, environment representation, self-collision pairs and safety margins.
3. Choose a planner by problem type: sampling-based (RRT, RRT*, PRM) for high-dimensional or complex spaces; optimisation-based (CHOMP, TrajOpt) for smooth, constrained trajectories; search-based for grids and mobile robots.
4. Tune the planner: step size, goal bias, connection radius and time budget; check success rate and planning time over many trials.
5. Check path feasibility against dynamics: velocity, acceleration, jerk and torque limits.
6. Time-parameterise the path (for example time-optimal path parameterisation) and check the resulting trajectory.
7. For kinodynamic or dynamic-environment cases, add replanning and recovery behaviour.
8. Validate in simulation with the real robot model, then on hardware with safety limits enabled.

## Pitfalls
- Planning in joint space with a collision model that ignores the real tool or payload.
- A single successful run treated as proof; planning must be measured over many random starts and goals.
- Ignoring dynamic limits until the trajectory is handed to the controller.
- Too small a safety margin, so the path is valid in simulation but scrapes in reality.
- Not handling planning failure, leaving the robot without a defined safe state.
- Replanning too often at high frequency and starving the controller.

## Verification
- Configuration space, joint limits and collision model are documented and match the robot.
- Success rate and planning time are measured over a representative batch of start/goal pairs.
- Trajectories satisfy velocity, acceleration and torque limits.
- Planning failures produce a defined safe response, not an undefined state.
- Simulated trajectories are validated on hardware within safety limits.
