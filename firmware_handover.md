# ESP32 Firmware Handover — Member 2

This note is based on the firmware source pasted by the team and the supplied Wokwi `diagram.json` / screenshot. It is a source review, not proof that a live simulation has passed.

## Hardware constants

| Function | GPIO / setting |
|---|---:|
| DHT22 data | GPIO 4 |
| HX711 DT | GPIO 19 |
| HX711 SCK | GPIO 18 |
| Status LED | GPIO 2 |
| Relay input | GPIO 17 |
| Telemetry period | 5,000 ms |
| MQTT TLS port | 8883 |

## MQTT topics used by the pasted firmware

| Topic | Direction | Payload purpose |
|---|---|---|
| `beehive/hive-01/telemetry` | ESP32 → Backend | Device ID, UTC timestamp, temperature, humidity, weight, sequence |
| `beehive/hive-01/commands` | Backend → ESP32 | `commandId`, `fan` (`ON`/`OFF`), `led` (`ON`/`OFF`) |
| `beehive/hive-01/actuators/state` | ESP32 → Backend | Device ID, UTC timestamp, confirmed fan/LED state, `lastCommandId` |

## Telemetry JSON shape

```json
{
  "deviceId": "hive-01",
  "timestampUtc": "2026-12-13T08:00:00Z",
  "temperatureC": 34.2,
  "humidityPct": 61.5,
  "weightKg": 22.8,
  "sequence": 0
}
```

## Firmware behavior visible in source

1. Connects to Wokwi guest Wi-Fi.
2. Synchronizes time using NTP before establishing TLS MQTT.
3. Configures the broker CA certificate and connects using credentials from `secrets.h`.
4. Subscribes to the commands topic.
5. Reads DHT22 and HX711 and publishes telemetry every five seconds when connected.
6. Validates the command ID and ON/OFF strings, changes GPIO outputs, and publishes an actuator-state confirmation.
7. Attempts MQTT reconnection every five seconds after disconnection.

## Issues / evidence still required

- Rotate the MQTT password because the pasted `secrets.h` contained a credential. Keep local secrets out of Git; this repository's `.gitignore` now ignores `secrets.h`.
- Verify whether the Wokwi relay is active-HIGH or active-LOW. The current firmware assumes active-HIGH (`HIGH` means fan ON).
- Capture Serial Monitor and MQTTX evidence for telemetry, command ON/OFF, and confirmed actuator state.
- Confirm the final broker host/port, topic list, and payload with Member 3. Do not copy credentials into the report.
- Pin the exact versions of Arduino libraries in the Wokwi project. Some DHT library versions also require `Adafruit Unified Sensor`.
- Check that the firmware's `sound/features` stream is not expected from ESP32: in the agreed architecture, sound features are generated synthetically in Python by Member 4.
