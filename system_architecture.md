# System Architecture Diagram

```mermaid
flowchart LR
  subgraph Edge[Wokwi / Edge]
    ESP[ESP32 Firmware]
    DHT[DHT22]
    HX[HX711 + Load Cell]
    ACT[LED + Relay / Fan Simulation]
    DHT --> ESP
    HX --> ESP
    ESP --> ACT
  end
  MQTT[(MQTT Broker / TLS)]
  subgraph Twin[Python Digital Twin]
    ING[MQTT Client + Pydantic Validation]
    STATE[Hive State Service]
    ENV[M5 Environment + Weight]
    SOUND[M4 Synthetic Sound + FFT]
    HEALTH[M6 Health Index + Swarming Rules]
    DB[(SQLite / M8)]
    REPORT[Daily Summary + PDF / M8]
    ING --> STATE
    STATE --> ENV
    STATE --> SOUND
    ENV --> HEALTH
    SOUND --> HEALTH
    ING --> DB
    HEALTH --> DB
    DB --> REPORT
  end
  DASH[Streamlit Dashboard / M7]
  ESP <-->|Telemetry / Commands / Confirmed State| MQTT
  MQTT <-->|Validated messages| ING
  HEALTH -->|Predictions + Alerts| MQTT
  MQTT --> DASH
  DB --> DASH
  DASH -->|Control request via backend| ING
  REPORT --> DASH
```

The sound-analysis path is synthetic Python-generated data, not an ESP32 microphone stream. Health and swarming values are experimental rule-based indicators.
