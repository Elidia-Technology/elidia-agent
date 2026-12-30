---
title: "Iot Development — IoT development — MQTT, CoAP, BLE, LoRaWAN, edge gateways, device management, provisioning and OTA"
sidebar_label: "Iot Development"
description: "IoT development — MQTT, CoAP, BLE, LoRaWAN, edge gateways, device management, provisioning and OTA"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Iot Development

IoT development — MQTT, CoAP, BLE, LoRaWAN, edge gateways, device management, provisioning and OTA.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/engineering/iot-development` |
| Path | `optional-skills/engineering/iot-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `engineering`, `iot`, `mqtt`, `ble`, `lorawan`, `edge`, `device-management`, `security` |
| Related skills | [`embedded-systems`](/docs/user-guide/skills/bundled/engineering/engineering-embedded-systems), [`firmware-development`](/docs/user-guide/skills/optional/engineering/engineering-firmware-development), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`devops-engineering`](/docs/user-guide/skills/optional/software-development/software-development-devops-engineering) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# IoT Development

IoT development connects devices to gateways and cloud services: choosing a protocol, designing the edge and cloud architecture, provisioning identities and securing updates. The work is to make the device path reliable on unreliable networks and power budgets, and to keep every device identifiable and updatable.

Protocol tooling (Mosquitto, an MQTT client, LoRaWAN or BLE stacks, a cloud SDK) must be installed by the user; the agent cannot verify which broker, gateway or cloud service is configured — confirm with the user before giving service-specific steps.

## When to Use
- Choosing a protocol and architecture for a connected device product.
- Designing device provisioning, identity and OTA update.
- Building an edge gateway or cloud ingestion pipeline.
- Diagnosing connectivity, power or message-loss problems.

Not for: MCU peripheral configuration (use `microcontroller-programming`), firmware build and update mechanics (use `firmware-development`), or backend API design (use `api-development`).

## Procedure
1. Write the device requirements: data rate, latency, range, battery life, environment and number of devices.
2. Choose the link and protocol: BLE, Wi-Fi, LoRaWAN, cellular, MQTT, CoAP or HTTP, matched to range, power and infrastructure.
3. Design the data model: topics, payload schema, versioning, quality of service and retry semantics.
4. Design identity and provisioning: unique credentials per device, secure storage, factory or field provisioning and revocation.
5. Design security: TLS or DTLS, certificate rotation, secure boot and signed updates.
6. Design power: duty cycle, sleep modes, radio budget and battery life estimate.
7. Design the edge or cloud pipeline: ingestion, buffering, storage, alerting and device management.
8. Test: offline behaviour, reconnect, duplicate delivery, firmware update and power consumption.

## Pitfalls
- Shared credentials across devices, so one leaked device compromises the fleet.
- No offline buffering, so a network drop loses data.
- MQTT topics or payloads without versioning, breaking clients on change.
- Radio always on, killing battery life.
- OTA without signature verification or rollback.
- Estimating power from the datasheet instead of measuring the duty cycle.

## Verification
- Protocol choice is justified against range, power and infrastructure.
- Every device has a unique identity with a rotation and revocation plan.
- Payload schema and topics are versioned and documented.
- Offline, reconnect, duplicate and update scenarios are tested.
- Battery life is measured or calculated from measured duty cycle and radio current.
