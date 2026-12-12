# Firmware Handover

## Hardware Platform

The firmware is designed for an ESP32 development board.

## Connected Components

- DHT22 temperature and humidity sensor
- HX711 load cell amplifier
- Load cell
- LED indicator
- Relay module

## Pin Configuration

| Component | ESP32 Pin |
|---|---|
| DHT22 Data | GPIO 4 |
| HX711 DT | GPIO 19 |
| HX711 SCK | GPIO 18 |
| LED | GPIO 2 |
| Relay IN | GPIO 17 |

## Communication

The firmware uses Wi-Fi and MQTT over a secure TLS connection.

## MQTT Topics

- `beehive/hive-01/telemetry`
- `beehive/hive-01/commands`
- `beehive/hive-01/actuators/state`

## Dependencies

- DHT sensor library
- HX711 Arduino Library
- PubSubClient
- ArduinoJson

The firmware publishes sensor telemetry and receives actuator commands through MQTT.

Note: Broker credentials must be stored securely and must not be committed to the repository.
