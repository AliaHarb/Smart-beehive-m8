# Data Flow Diagram

```mermaid
flowchart TD
  A[Wokwi sensors: DHT22 + HX711] --> B[ESP32 reads sensors]
  B --> C[MQTT telemetry JSON]
  C --> D[M3 MQTT subscriber]
  D --> E[Pydantic schema validation]
  E --> F[Update in-memory Hive State]
  F --> G[Append telemetry to SQLite]
  F --> H[M5 temperature humidity weight analysis]
  I[M4 synthetic audio generator + FFT] --> J[Sound Features JSON]
  J --> D
  H --> K[M6 health and swarming rules]
  F --> K
  K --> L[Assessment + Alerts]
  L --> M[Publish predictions / alerts]
  L --> N[Append assessment / alerts to SQLite]
  O[M3 command service] --> P[MQTT command topic]
  P --> Q[ESP32 applies relay / LED command]
  Q --> R[Actuator state confirmation]
  R --> D
  D --> S[Append confirmed actuator state to SQLite]
  G --> T[M8 daily query]
  N --> T
  S --> T
  T --> U[Daily Colony Health Summary]
  U --> V[PDF export]
  U --> W[M7 Dashboard / report download]
```

Only validated inbound messages are persisted. A command request is not proof of actuation; the report uses the ESP32's confirmed actuator-state message.
