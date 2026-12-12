import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from twin_backend.storage.storage import (
    get_telemetry_history,
    get_sound_history,
    get_assessment_history,
    get_alert_history,
    get_actuator_history,
)
tests = {
    "Telemetry": get_telemetry_history(),
    "Sound": get_sound_history(),
    "Assessments": get_assessment_history(),
    "Alerts": get_alert_history(),
    "Actuators": get_actuator_history(),
}

for name, records in tests.items():
    print(f"\n{name}: {len(records)} record(s)")
    if records:
        print("Latest record:", records[0])

print("\nAll read tests completed.")
