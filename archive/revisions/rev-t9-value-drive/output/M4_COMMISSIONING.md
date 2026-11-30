# M4.1 bench and installation acceptance

This procedure is supplied with the completed design; its result sheet is intentionally blank until the physical device exists. Software checks do not substitute for these measurements.

## Assemble and check without power

Use ASSEMBLY.md and NETLIST.md. Confirm every one of the13 copper cuts is electrically open before fitting parts. After fitting parts/jumpers, check each named net end-to-end and check for shorts to adjacent nets. Check diode bands, capacitor polarity, marked IC ends, regulator IN/GND/OUT and all power-ground connections. Keep driver VM and VREF unused and insulated. Confirm PMODE/IMODE hard-grounded. Keep the USB-host jumper open. No motor current goes through solder-board traces.

Mount the stock1609 at x=2,y=4mm inside the130×60mm working rectangle, on4.8mm nut-stack spacers. The jack is raised: its reserved body is x=0..25,y=22..38,z=26..40mm above the internal floor. Under it, only the low QT Py region is allowed; no tall resistor lead or wire loop may enter that upper volume. Mark the actual box before drilling. Mount the two board screws73.66mm apart on the board centerline. The fuse/toggle/conduit pockets are shown in wall_box_layout.svg. Keep all solder/wires below the board inside the4.8mm standoff allowance.

## Power checks with the motor unplugged

1. Set OFF. Connect the12V adapter. Measure the regulator output4.75–5.25V and controller3.3V rail. Check each divided5V input at the MCU stays below3.2V when selected. Measure total5V load: acceptance<=60mA. Confirm no hot part or unexpected supply current.
2. For each direction selected, disconnect that NC loop. Driver EN must remain low, including with a temporary RUN-high test at HCT pin2. OFF must also force EN low. Remove the test connection. Record these three hardware-stop results.
3. Install the supplied runtime and application. Leave OFF60seconds after every reset. A selected switch at power-up must never start a run. An early command during cooling must remain rejected until OFF/reselection.
4. To inspect analog values without motion, temporarily copy diagnostic.py as code.py and leave the original controller code backed up. Diagnostic mode always holds RUN/PH low and prints raw voltage/current/temperature through USB serial. Disconnect12V while connecting/disconnecting USB; restore12V only after the cable is in place and the motor remains unplugged. Confirm FAULT is high when healthy.
5. Check CS conversion against a meter with a running unloaded motor only after restoring normal code and completing direction/stop checks. Correct CS_VOLTS_PER_AMP in io_adapter.py from a measured reference: multiply the old gain by displayed_current / meter_current. Do not alter the driver's VREF or CS setting. The gain remains provisional until measured; do not call a printed nominal value a calibration.

For simulated analog fault tests, keep the motor unplugged. Drive CS_FILTER from a measured isolated0–3.3V source, referenced to board GND, while observing the serial state log. Nominal0.55V simulates1A,0.88V simulates1.6A,2.20V simulates4A. Never inject12V or force voltage directly onto carrier CS. An injected1.2A-equivalent reading supports a40second timeout test with no motor attached; a2A-equivalent reading tests the running-jam stop and a4.2A-equivalent reading tests the hard-current stop. Remove all test connections afterward and restore normal code. This optional bench source is a test tool, not installed hardware.

## First motion and physical limits

Use the existing momentary rope/manual action to position the transom away from either end before coupling the motor. Verify OPEN moves the intended way with a short command and stop at OFF. If reversed, unplug12V and exchange the two motor wires. Test both electrical limits manually while clear of the moving linkage. Never let a40second timeout serve as the normal endpoint.

Mount both sealed roller limits on the fixed frame using the four retained M3 screws/nuts/washers and slotted stock-body mounting holes. OPEN senses the linkage before the known metal interference, CLOSE before the closed window is forced. The available photos do not determine an exact safe switch trigger coordinate through the whole stroke; set it on the actual mechanism. Start with generous early stopping, measure motion after switch trip, then move the switch only while unpowered to preserve more margin than the measured worst stopping travel plus switch overtravel/runout. Keep the switch continuously actuated at the stopped position. Verify movement away from each limit works after OFF; verify contact bounce cannot restart the held command.

## Loaded and hot acceptance

Record travel time, breakaway/current, running current, motor case/head air, wall-box air and driver-board bead temperature. Acceptance: normal stroke<40s; running current<=1.375A after brief breakaway; no tire or clamp slip; no binding contact; head/case<55°C; shaded wall-box air<40°C. Driver-board trip is65°C, reset below50°C. Allow60s fully idle after15s accumulated operation and after faults. Reset/power cycling must not bypass this wait. Stop and fix any failed item before normal maintained operation.

Repeat under representative sunshine/heat with the cover in place and the planned duty cycle. The current motor has no published ambient rating, so operation in140°F room air cannot be signed off on calculations alone. If measured head temperature exceeds the acceptance criterion, operation at that condition is not qualified; firmware at the cooler wall cannot measure motor temperature. This is a specific physical qualification boundary, not an unfinished calculation.

## Result record

|Check|Measured value / result|Date|
|---|---|---|
|5V rail /3.3V rail / total5V current|||
|All13 cuts and net continuity|||
|OFF hard gate / OPEN limit hard gate / CLOSE limit hard gate|||
|No restart: reset-selected / early-cooling command / limit bounce|||
|CS reference meter / calibrated gain|||
|Hard-current / running-jam /40s timeout|||
|OPEN/CLOSE physical trigger points and stopping travel|||
|Normal stroke time / peak / running current|||
|Hot case / head air / wall air / board bead|||
|Tire traction / clamp security / cable movement loop|||
