# Hardware Wiring Documentation — Wokwi

**Evidence source:** Member 1's supplied Wokwi screenshot and `diagram.json`. The following pin map matches the ESP32 firmware constants supplied by Member 2.

| Component | Component pin | ESP32 connection | Purpose |
|---|---|---:|---|
| DHT22 | VCC | 3V3 | Sensor power |
| DHT22 | SDA / DATA | GPIO 4 | Temperature and humidity data |
| DHT22 | GND | GND | Ground |
| HX711 | VCC | 5V | Load-cell amplifier power |
| HX711 | GND | GND | Ground |
| HX711 | DT | GPIO 19 | Digital data |
| HX711 | SCK | GPIO 18 | Clock |
| LED | Anode through 220 Ω resistor | GPIO 2 | Status indicator |
| LED | Cathode | GND | Ground |
| Relay module | VCC | 5V | Relay module power |
| Relay module | GND | GND | Ground |
| Relay module | IN | GPIO 17 | Fan-control signal |

The HX711's four load-cell terminals are connected to the simulated load cell as shown in the supplied Wokwi diagram. The relay represents the fan-control actuator; the supplied diagram does not show a separate physical fan load wired to the relay contacts.

## Firmware pin constants
- `DHT_PIN = 4`
- `HX711_DT = 19`
- `HX711_SCK = 18`
- `LED_PIN = 2`
- `RELAY_PIN = 17`

## Verification still required
1. Run the Wokwi simulation and capture a screenshot of successful DHT22 and HX711 readings in Serial Monitor.
2. Verify whether the relay module is active-HIGH or active-LOW. The supplied firmware assumes active-HIGH (`HIGH` means fan ON); do not claim this is verified until tested.
3. Capture LED ON/OFF and relay ON/OFF evidence after MQTT commands.
4. Add the final Wokwi project URL and a full-resolution circuit screenshot to the report.

**Scope note:** This is a simulation-based prototype. It does not establish the accuracy of a physical load-cell installation or a real hive fan circuit.
