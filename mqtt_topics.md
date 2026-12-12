# MQTT Topic Map — Handover Draft

## Confirmed in the supplied Member 2 firmware

| Topic | Direction | Purpose |
|---|---|---|
| `beehive/hive-01/telemetry` | ESP32 → backend | Environmental and weight telemetry |
| `beehive/hive-01/commands` | backend → ESP32 | Fan and LED commands |
| `beehive/hive-01/actuators/state` | ESP32 → backend | Confirmed fan/LED state after command execution |

## Backend topics requiring confirmation from Member 3

The following topics appear in the broader backend project documentation, but are not declared in the supplied ESP32 firmware. Confirm their final names and publishers/subscribers with Member 3 before treating them as verified:

- `beehive/hive-01/sound/features`
- `beehive/hive-01/twin/predictions`
- `beehive/hive-01/alerts`

## Flow overview

```mermaid
flowchart TB
  ESP[ESP32 / Member 2] -->|telemetry| BACKEND[Python Backend / Member 3]
  BACKEND -->|commands| ESP
  ESP -->|confirmed actuator state| BACKEND
  SOUND[Sound analysis / Member 4] --> BACKEND
  BACKEND --> DB[(SQLite / Member 8)]
  DB --> REPORT[Daily Summary and PDF / Member 8]
  BACKEND --> DASH[Dashboard / Member 7]
```

Member 8 owns the database interface. Member 3 owns MQTT routing and should call the `save_*` functions only after successful schema validation. Store actuator state only after the ESP32 publishes the confirmation topic.
