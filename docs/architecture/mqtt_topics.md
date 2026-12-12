# MQTT Topics

The following MQTT topics are used in the ESP32 firmware handover:

| Topic | Direction | Purpose |
|---|---|---|
| `beehive/hive-01/telemetry` | ESP32 → Backend | Sensor telemetry |
| `beehive/hive-01/commands` | Backend → ESP32 | Control commands |
| `beehive/hive-01/actuators/state` | ESP32 → Backend | Actuator state confirmation |

## Telemetry

Telemetry messages contain environmental and weight readings collected by the ESP32.

## Commands

The commands topic is used to send control instructions to the ESP32.

## Actuator State

The actuator state topic is used by the ESP32 to report the state of its actuators after processing a command.

Note: The final message schemas should be confirmed against the integrated firmware and backend.
