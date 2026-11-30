# Wiring: controller inside the opener

The controller, motor driver, main fuse, bulk capacitor and transient suppressor are inside the ASA opener housing. The wall box contains only the OPEN/CLOSE toggle and physical STOP button. The PCB circuit and firmware behavior are unchanged.

![Power and control wiring](drawings/installation-wiring.svg)

## Plug-in power

Use a **Mean Well GST160A12-R7B** factory-enclosed 12 V adapter, powered by an **Eaton P006-025** grounded NEMA 5-15P to IEC C13 cord. The 25 ft cord accommodates the approximately 20 ft route. Place the adapter horizontally on a fixed, ventilated support near the opener. Its stock 1 m DC lead plugs into the opener's **Kycon KPJX-PM-4S** receptacle. Leave a flexible service loop for housing movement. The power brick's weight must not hang from the opener, connector or cable.

Mains wiring stays entirely inside the manufactured cord and adapter. Do not cut their cables, put mains through the signal conduit, or place the adapter inside the printed opener. This design uses no bare mains terminals or custom AC power board.

Wire the numbered DC contacts, identifying them from the manufacturer's drawing and a continuity check:

| DC contact | Connect to |
|---|---|
| 1 and 4 | Join to +12 V, then the inline **5 A** fuse |
| 2 and 3 | Join to 0 V / driver power GND |

Use short 18 AWG insulated leads on each connector pin, joining each polarity pair to the local 16 AWG power harness. Insulate every solder lug. The 11.5 A adapter rating supplies thermal margin; it does not change the 5 A fuse or the existing approximately 3.87 A nominal driver regulation.

After the main fuse, split positive to driver VIN and the PCB's low-current J1 pin 1. Split negative to driver GND-power and J1 pin 2. **Motor current bypasses J1 and the PCB signal headers.** Solder OUT1/OUT2 directly to the short local motor leads. Place the 470 µF capacitor and 1.5KE18CA TVS across driver VIN/GND; capacitor stripe goes to GND. Keep the capacitor's direct connections within 20 mm of the power pads and insulate its exposed leads. Secure the capacitor and closed fuse holder to the floor with the provided tie slots; their leads must not carry pulling loads.

The GST160A was selected because the smaller GST60A loses startup-current capacity when derated for a hot room. The manufacturer GST160A curve still permits at least 50% of 11.5 A across its published horizontal low-line temperature range. That exceeds a conservative 5.3 A input budget. The selected AC cord is rated through 60°C; the jack through 75°C. These component ratings do not qualify the assembled opener's temperature. See [thermal guidance](THERMAL_GUIDANCE.md).

## Wall controls: five thin wires

Retain the selected momentary OPEN–OFF–CLOSE toggle and normally closed STOP pushbutton. Route five 22 AWG conductors approximately 20 ft, allowing installation slack and a loose movement loop. No PCB, motor driver or power jack is installed in the wall box.

| Wire | Wall terminal | Controller terminal |
|---|---|---|
| 1 | Toggle common | J3 pin 1, 3V3 |
| 2 | OPEN throw | J3 pin 2, CMD_OPEN |
| 3 | CLOSE throw | J3 pin 3, CMD_CLOSE |
| 4 | STOP common | J4 pin 1, 3V3 |
| 5 | STOP NC | J4 pin 2, STOP_OK |

Identify COM/NC and the toggle throws with a meter before wiring. A pressed STOP or broken STOP conductor removes hardware enable. Releasing STOP never resumes travel. OPEN/CLOSE and fault acknowledgement remain available at the wall without Wi-Fi. No wireless wall switch is required or implemented.

## Local sensors

The Hall pickup connects locally to J6: pin 1 = 5 V, pin 2 = GND, pin 3 = digital OUT, pin 4 unused. The two endpoint switches retain independent COM/NC loops to J2: pins 1/2 = OPEN excitation/return; pins 3/4 = CLOSE excitation/return. Give the rotating switch collar a flexible loop. Put the NTC beside the driver IC, electrically insulated, on J5; it reports driver-area temperature and electrical sensor faults, not interior-air temperature for automation.

Use the existing rear conduit entry for the low-voltage control and sensor leads. Keep them separated from the high-current motor pigtails inside the box. Clamp/strain-relieve cables before they reach their PCB terminals, protect them at every metal edge, and keep them out of the linkage and lid seat. No Hall, limit or motor wires run the full distance to the wall station.

Before normal use, complete [commissioning](COMMISSIONING.md). Disconnect AC and unplug the DC connector before service; unplug 12 V before attaching USB.
