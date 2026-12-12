# MQTT and Data Flow Handover

## Canonical topics from the team contract / integration guide

| Topic | Publisher → Subscriber | Data |
|---|---|---|
| `beehive/hive-01/telemetry` | ESP32 → M3 | temperatureC, humidityPct, weightKg, timestampUtc, sequence |
| `beehive/hive-01/sound/features` | M4/M3 bridge → M3 | synthetic sound scenario and FFT features |
| `beehive/hive-01/twin/predictions` | M3/M6 → M7/M8 | healthIndex, colonyStatus, swarmingRisk, riskFactors, summary |
| `beehive/hive-01/alerts` | M3/M6 → M7/M8 | severity, alertType, message, riskFactors |
| `beehive/hive-01/commands` | M3/M7 → ESP32 | commandId, fan, led |
| `beehive/hive-01/actuators/state` | ESP32 → M3/M7/M8 | confirmed fan, led, lastCommandId |

## Persistence points

1. M3 validates an incoming telemetry message, updates Twin State, then calls `save_telemetry`.
2. M3 validates incoming synthetic sound features, updates Twin State, then calls `save_sound_features`.
3. M3 validates incoming confirmed actuator state, updates Twin State, then calls `save_actuator_state`.
4. After M3 runs the M4/M5/M6 analysis pipeline, it persists the returned assessment once with `save_assessment`, and persists each generated alert once with `save_alert`.
5. M8's daily report reads the persisted records; it does not fabricate missing telemetry or infer that a command succeeded.

## Important semantics
- Persist confirmed actuator state, not the outbound command request.
- Sound features are synthetic Python-generated features, not microphone recordings.
- Health Index and Swarming Risk are experimental rule-based indicators, not validated biological diagnoses.
- Keep broker credentials and Wi-Fi secrets out of Git.
