# Hardware Wiring

## Components

- ESP32 DevKit C V4
- DHT22 sensor
- HX711 module
- Load cell
- LED
- 220 ohm resistor
- Relay module

## Pin Connections

| Component | Signal | ESP32 |
|---|---|---|
| DHT22 | DATA | GPIO 4 |
| HX711 | DT | GPIO 19 |
| HX711 | SCK | GPIO 18 |
| LED | Control | GPIO 2 |
| Relay | IN | GPIO 17 |

Power and ground connections must follow the hardware diagram and the component specifications.

The LED uses a 220 ohm current-limiting resistor.

Note: Verify the final physical wiring before powering the circuit.
