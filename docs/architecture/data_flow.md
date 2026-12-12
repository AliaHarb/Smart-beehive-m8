# Data Flow

This document describes the flow of data through the Smart Beehive Digital Twin system.

```mermaid
flowchart TD
    A[ESP32 Sensors] --> B[ESP32 Firmware]
    B --> C[MQTT Broker]
    C --> D[Digital Twin Backend]
    D --> E[Data Storage]
    D --> F[Analysis Modules]
    F --> G[Dashboard]
    F --> H[Alerts and Reports]
    G --> I[User]
    I --> J[Control Commands]
    J --> C
    C --> B
    B --> K[Actuators]
