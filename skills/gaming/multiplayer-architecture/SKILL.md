---
name: multiplayer-architecture
description: "Design multiplayer games — client-server model, replication, lag compensation, matchmaking and authority."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, multiplayer, networking, netcode, replication]
    related_skills: [gameplay-programming, game-development, software-architecture, game-testing]
    category: gaming
---

# Multiplayer Architecture

Multiplayer architecture decides who owns each piece of game state and how it stays consistent across players. The work is to choose the network model, define authority and replication, and plan for latency, cheating and reconnection.

Knowledge-only: no software is required.

## When to Use
- Designing netcode for a co-op, competitive or persistent online game.
- Choosing peer-to-peer, listen server or dedicated server.
- Planning replication, prediction, lag compensation and reconciliation.
- Reviewing an existing multiplayer design for desyncs or exploits.

Not for: coding gameplay systems (use `gameplay-programming`), backend API design (use `software-architecture`), or engine networking setup (use `unity-development` or `unreal-engine-development`).

## Procedure
1. Define the player counts, session model and the acceptable latency (RTT).
2. Choose the topology: peer-to-peer, listen server or dedicated server.
3. Define authority: who simulates movement, combat, physics and the world state.
4. Choose replication strategy: server-authoritative state, client prediction, reconciliation.
5. Plan lag compensation and hit validation, and how the server prevents cheating.
6. Design matchmaking, lobby, reconnection and host migration.
7. Plan the bandwidth budget per player and the update rate.
8. Define tests for desync, packet loss, high latency and host failure.

## Pitfalls
- Trusting the client for anything that matters (damage, inventory, position).
- Predicting without reconciliation, so clients diverge from the server.
- Per-player bandwidth that scales badly with entity count.
- No reconnection or host-migration path, so one drop ends the match.
- Testing only on a local network with near-zero latency.

## Verification
- Authority for every game state is written down.
- The replication and reconciliation model is specified per system.
- Anti-cheat assumptions name what the server validates.
- Bandwidth and update-rate budgets are estimated per player.
- Desync, packet loss, high latency and host failure have tests.
