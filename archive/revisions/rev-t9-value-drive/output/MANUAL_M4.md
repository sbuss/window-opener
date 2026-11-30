# M4.1 — select OPEN or CLOSE and let go

M4 replaces the hold-to-run M3 controls. Select **OPEN** or **CLOSE** and release the toggle: the motor continues to the selected endpoint. **OFF stops midway.** Return to OFF for at least one second before another selection; this also acknowledges a cleared fault. The switch carries only low-voltage control signals.

Normal travel remains approximately 30 seconds. A 40-second timeout, excessive-current stop, driver fault and wall-board temperature check stop and latch the run. A completed endpoint trip stays stopped until OFF, including captured contact bounce. Power restoration or a controller reset imposes a 60-second cooling inhibit and requires OFF before movement. This is a local manual controller; Wi-Fi and Google Home are not included.

The T9 motor, bearings, wheel, base, attachment plates, printed cover and six-wire route remain unchanged. All added purchased parts share DigiKey's existing shipment. The current buying page lists exact parts and the price delta; previous M3 carts are not automatically changed.

## What to assemble

Use the existing Hammond 1591DBK wall box and stock 1609 half-size Perma-Proto board (81.28×50.8mm). Add a stock Adafruit QT Py RP2040, one SN74HCT08N DIP logic chip and one MCP6002 dual analog buffer. Replace the momentary toggle with **TE 1-1825137-9 / A103SYZB04**, a maintained gold ON–OFF–ON version with the same 6.35 mm mounting hole. Replace the small TO-92 regulator with **L7805CV in TO-220** for the added controller load. The buffer isolates the current/temperature dividers from ADC loading. Additional resistors, capacitors, an isolation diode and temperature bead complete the circuit. Two resistors provide the regulator’s required minimum load even with the controller unplugged. Loose QT Py headers are included; no custom PCB is required.

The [wiring overview](wiring.svg), [netlist](NETLIST.md), [exact board assembly](ASSEMBLY.md), [wall-box layout](wall_box_layout.svg), [commissioning procedure](COMMISSIONING.md) and [firmware files](firmware/) belong together. The assembly package gives all 13 copper cuts, 102 component terminals and 42 insulated jumpers on the manufacturer's actual hole grid. Four local bypass capacitors attach directly to IC/regulator leads; isolated regulator/bulk nodes use explicitly marked sleeved lead joints. No custom circuit board is needed. Continuity checks verify the completed solder joints before power-up.

## Power and hardware stopping

The MeanWell 12 V / 5 A supply, Switchcraft 721A jack, grounded C13 cord, 5 A fuse, 470 µF / 35 V bulk capacitor, 1.5KE18CA TVS and 16 AWG power pair remain. Center of the jack is positive; sleeve is ground; switched sleeve is unused. Power goes through the fuse to driver **VIN**. Do not use VM as a second supply input or short VIN to VM. Put the bulk capacitor and TVS across VIN/GND within 20 mm of the driver. Solder motor power directly to the carrier's power pads with strain relief; do not carry motor current through proto-board buses. Keep one 100 nF ceramic across the motor terminals.

**Driver settings are mandatory:** PMODE → GND, **IMODE → GND**, SLEEP → regulated 5 V. Ground IMODE directly, overriding its factory 20 kΩ pull-down. This selects fixed-off-time current limiting, which supports continuous full-duty operation. The old default cycle-by-cycle mode can stop at a chopping event until another command edge, and reports ordinary chopping on FAULT. Leave VREF untouched. Do not short CS to ground. The high-impedance sensing divider adds only approximately 0.125% to the nominal 4.4 A chopping setting.

The toggle common gets 5 V. Its OPEN and CLOSE throws feed their respective remote normally closed endpoint loops. Two 1N4148 anodes receive the returned loop nodes; their banded cathodes join at HARD_PERMIT. One HCT AND gate combines HARD_PERMIT with the controller's RUN output, and drives EN/IN1. A pulldown holds each of HARD_PERMIT, RUN and PH low when undriven. **OFF or an opened selected NC loop therefore removes enable electrically even if the software RUN output is stuck high.** PH comes from the controller and is set during a 500 ms disabled dwell before starting. A wrong PH output is not independently diagnosed by this circuit; verify motor polarity and both endpoint functions during commissioning.

With power present, EN low brakes through the driver. Complete loss of power coasts; there is no mechanical brake or certified anti-entrapment control. The existing worm mechanism holds the window as before.

## Firmware behavior

|Event|Result|
|---|---|
|Boot/reset|Motor inhibited for 60 seconds, and until OFF is observed; an early command is rejected|
|After cooling, OFF for 200 ms, then a stable direction selection|500 ms disabled dwell, then run|
|OFF during travel|Electrical stop immediately; software also lowers RUN|
|Selected endpoint opens|Electrical stop; captured falling edge latches completion|
|Endpoint contact closes again while direction stays selected|No new run|
|Direction switched without a sufficient OFF interval|Stop; return to OFF to acknowledge|
|40 seconds motor-on, or 40 seconds accumulated without a full rest|Latched timeout/thermal-budget stop|
|At least 4.0 A for 80 ms|Latched hard-current stop, including startup|
|At least 1.6 A for 150 ms after the first 500 ms|Latched running-jam stop|
|Below 0.08 A for 150 ms after the first 150 ms|Stop for open motor path or failed current sense|
|Driver FAULT, invalid sensor, conflicting commands, scheduler gap over 100 ms|Latched stop|
|Wall driver-board bead at least 65°C|Latched temperature stop; reset requires below 50°C|
|Program freezes|1-second hardware watchdog resets; RUN pulldown stops the output; 60-second inhibit and OFF required again|

Inputs are scanned in the background every 1 ms and contact events queued; the main loop runs every 20 ms. Contact pulses shorter than the scan period are not guaranteed captured. Mount endpoints so they remain actuated with adequate real overtravel. A queue overflow blocks operation until the controller is reset with the switch OFF.

A mismatched unselected loop return must persist for 40 ms before a crosswire fault; no incoherent input state can enable RUN. Sampling that takes over 100 ms is rejected before applying outputs.

The current divider/filter has a roughly 50 ms time constant. Jam timing is measured after that filtered reading crosses its threshold, so it is not an instantaneous force sensor. At a modeled 4.4 A step the hard-current stop is about 0.22 seconds; a 2 A sustained load is caught shortly after the startup allowance. Verify real sensor gain and stopping time on the bench. The 1.6 A threshold is a jam detector, not permission to exceed the motor's 1.375 A initial continuous-current acceptance criterion.

Motor-on time accumulates across short jogs. After 15 seconds accumulated use, another start requires 60 seconds fully idle; accumulated time is reset only by that rest. A fault also requires 60 seconds rest. Boot/reset imposes 60 seconds of inhibition because the previous runtime is not retained across power loss. A command made during cooling is rejected and must be reselected after OFF; it is never queued for a later automatic start. A single normal full stroke is allowed up to 40 seconds. This preserves the provisional short-stroke heat assumptions.

## Install the supplied firmware

1. Disconnect the 12 V adapter and motor while programming. Keep the QT Py USB-host solder jumper open.
2. Hold the QT Py BOOT button while connecting a USB-C **data** cable. The RPI-RP2 drive appears. Copy the supplied `circuitpython-qtpy-rp2040-10.3.1.uf2` to that drive. It restarts as CIRCUITPY.
3. Copy **code.py, controller.py and io_adapter.py** from the extracted firmware ZIP (or source `firmware/` directory) to the root of CIRCUITPY. No library bundle or account is needed. The firmware package includes the exact upstream runtime URL and hashes.
4. Eject CIRCUITPY, remove USB, set the wall switch OFF, and only then restore 12 V. Leave OFF for 60 seconds after power-up/reset before selecting a direction. If selected too soon, return OFF and reselect after cooling; it will not start later by itself. Do not edit or reload code while connected to a powered motor.

The USB connection is for installation/service. External 5 V feeds the QT Py through a series 1N5817 diode as required by its manufacturer; the diode's **band faces the QT Py 5V pin**. Do not connect 12 V to the QT Py. L7805CV pin order, marked face toward you with leads downward, is **IN, GND, OUT**. This differs from M3's small regulator. Keep its grounded tab clear of live wiring; no separate heat sink is needed within the checked 60 mA logic-load budget, subject to the temperature test.

## Commission before normal operation

Bench-check with the motor disconnected: polarity, regulated 5 V, QT Py 3.3 V, PMODE/IMODE hard ground, and all four divided inputs below 3.2 V. Verify OFF and either selected-limit disconnect pulls EN low even with a temporary RUN-high test. Remove that test jumper afterward. Never defeat the limits for normal use.

With the motor unloaded, verify both directions and release/endpoint stopping. Check current sense against a meter; nominal buffered ADC gain is 0.5493 V/A. Confirm simulated high current, timeout, driver fault, unplugged NTC, power cycling with a selected switch and limit bounce all stay stopped until OFF. Perform current-injection tests at the **CS_FILTER input of the buffer** with an isolated 0–3.3 V source; do not force voltage onto driver CS or short a running motor to test a fuse. The CS conversion gain can be calibrated in `io_adapter.py`; the trip thresholds are in `controller.py`. Retain the documented acceptance limits.

Secure the temperature bead in insulated contact with the driver PCB near its IC, using a small nonconductive tape/retainer. Keep bead leads from touching exposed copper. It measures the wall driver board, not motor temperature. Use the existing heat-shrink and spare signal wire for local wiring; solder, tape and measurement tools are installation consumables.

Mount the two limit switches on the existing fixed frame, sensing the actual moving linkage. OPEN must trip before the known metal contact and CLOSE before the window is loaded against its stop. Leave allowance for switch travel, runout and measured stopping distance; tire revolutions cannot establish position because traction can slip. If the tire slips without raising motor current, only the travel timeout catches that failure; the controller does not claim to detect every obstruction from current.

At the assembled head, verify running current at or below 1.375 A after brief breakaway, normal travel below 40 seconds, minimum useful tire preload, no mount slip and proper coupling endplay. Log motor-case/head-air below 55°C, shaded wall-box air below 40°C and driver temperature during representative hot operation. The firmware temperature threshold does not establish that the motor can operate in a 140°F room. The motor still has no published ambient rating. Do not enable future scheduled/smart operation until these physical tests and its additional control requirements are completed.

## Sources and status

[Driver carrier](https://www.pololu.com/product/4035), [TI fixed-off-time mode](https://www.ti.com/lit/ds/symlink/drv8874.pdf), [QT Py power/pins](https://learn.adafruit.com/adafruit-qt-py-2040/pinouts), [CircuitPython runtime](https://circuitpython.org/board/adafruit_qtpy_rp2040/), [watchdog](https://docs.circuitpython.org/en/latest/shared-bindings/watchdog/index.html), [background input scanning](https://docs.circuitpython.org/en/latest/shared-bindings/keypad/index.html), [L7805 data](https://www.st.com/resource/en/datasheet/l78.pdf).

This release includes firmware, software fault-injection tests and electrical/layout checks. No physical board has been assembled, flashed or thermally tested by these tools. No order has been placed. M3 remains archived; use the M4 current buying list and netlist together.
