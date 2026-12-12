
import sqlite3
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from twin_backend.storage.storage import (
    save_sound_features,
    save_assessment,
    save_alert,
    save_actuator_state,
)

timestamp = "2026-12-12T22:00:00Z"

# 1. Save synthetic sound analysis
sound_data = {
    "deviceId": "hive-01",
    "timestampUtc": timestamp,
    "scenario": "normal",
    "dominantFrequencyHz": 250.0,
    "spectralEnergy": 12.5,
    "soundLevel": 0.8,
    "soundStatus": "NORMAL",
}

# 2. Save colony health assessment
assessment_data = {
    "deviceId": "hive-01",
    "timestampUtc": timestamp,
    "healthIndex": 85.0,
    "colonyStatus": "HEALTHY",
    "swarmingRisk": "LOW",
    "riskFactors": [],
    "summary": "Normal simulated colony condition.",
}

# 3. Save an alert
alert_data = {
    "deviceId": "hive-01",
    "timestampUtc": timestamp,
    "severity": "WARNING",
    "alertType": "HIGH_TEMPERATURE",
    "message": "Temperature is above the demo threshold.",
    "acknowledged": False,
}

# 4. Save confirmed actuator state
actuator_data = {
    "deviceId": "hive-01",
    "timestampUtc": timestamp,
    "fan": "ON",
    "led": "OFF",
    "lastCommandId": "cmd-001",
}

print("Sound ID:", save_sound_features(sound_data))
print("Assessment ID:", save_assessment(assessment_data))
print("Alert ID:", save_alert(alert_data))
print("Actuator ID:", save_actuator_state(actuator_data))

# Verify saved records
conn = sqlite3.connect("smart_beehive.db")

tables = [
    "sound_features",
    "health_assessments",
    "alerts",
    "actuator_states",
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} record(s)")

conn.close()

print("All storage tests completed.")
