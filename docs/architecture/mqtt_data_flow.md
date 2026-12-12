# MQTT Data Flow

The system uses MQTT for communication between the ESP32 device and the backend.

```mermaid
sequenceDiagram
    participant ESP as ESP32
    participant MQTT as MQTT Broker
    participant BE as Backend
    participant UI as Dashboard

    ESP->>MQTT: Publish telemetry
    MQTT->>BE: Deliver telemetry
    BE->>BE: Store and analyze data
    BE->>UI: Update system information
    UI->>BE: User control request
    BE->>MQTT: Publish command
    MQTT->>ESP: Deliver command
    ESP->>MQTT: Publish actuator state
