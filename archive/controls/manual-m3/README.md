# M3 — lower-current manual controls

M3 is the current control plan for the T9 Pololu 4742 motor. It replaces M2's 2991 driver, 102 W supply, 4-pin connector, 10 A fuse and 18 kΩ current-limit resistor. Use the M3 buying list and wiring together. Do not mix M2's 18 kΩ resistor into this driver.

The wall switch is momentary OPEN–OFF–CLOSE: hold to move; release or the selected endpoint switch brakes the motor. Electronics and supply stay at the shaded wall. The opener contains the motor and suppression capacitor; no ESP board is needed for manual operation.

## Power connections

1. Plug the existing specified grounded C13 cord into MeanWell GST60A12-P1J, 12 V / 5 A. Mains stays entirely inside purchased, closed equipment. Keep the supply outside both custom enclosures and ventilated in shade, with ambient below 40 °C for full-output startup allowance. Its -30..70 °C range includes derating; it does not promise full output at 70 °C.
2. The supply's 5.5 × 2.1 mm P1J plug mates with the Switchcraft 721A panel jack. Center pin is+12 V; the sleeve is 0 V. The third jack terminal is the switched sleeve: leave it unconnected and insulated. Identify the solder terminals by the manufacturer's diagram and a continuity meter with the plug inserted. Do not reuse the old four-pin DIN pinout. Mount in an 8.00 mm panel hole with supplied nut/washer; the ordinary P1J plug is friction retained, not a locking plug. No tension on the DC cord.
3. Jack center -> FHAC0001ZXJ inline holder with **5 A 0287005.U fuse** -> driver **VIN**. Jack sleeve -> driver GND. Put the fuse close to the inlet. The 5 A fuse protects wiring; the source may current-limit/hiccup without blowing it. It is not a reliable motor-jam trip.
4. Driver OUT1/OUT2 -> two 16 AWG conductors along the approximately 20 ft route -> motor terminals. Label both ends A/B. Swap only these two leads if direction is reversed. Put one 100 nF ceramic directly across motor terminals. Do not install an ordinary one-way diode across a reversing motor.
5. Put 470 uF 35 V low-ESR bulk capacitor across **VIN/GND** within 20 mm of the driver: stripe to GND. Put 1.5KE18CA bidirectional TVS across the same bus. Use short leads. Pololu 4035 has a different onboard capacitor arrangement from 2991; there is no inherited 150 uF guarantee. Do not connect VIN and VM together: VIN is the reverse-protected supply input; VM is its downstream access point.
6. Solder the motor-power connections directly to the carrier's power pads with strain-relieved leads. Do not route motor current through quarter-proto breadboard buses or optional 0.1 inch power headers. If 16 AWG will not pass a pad hole, make a properly wetted surface attachment to the pad without cutting strands or forcing the hole; anchor the cable mechanically at the wall-box entry and secure pigtails so the pad carries no cable pull. Inspect for bridges, especially VIN/VM/GND. This is a soldered hobby assembly, not a manufactured PCB assembly.

## Driver configuration and signal wiring

Use **Pololu 4035 / DRV8874**. Hard-wire **PMODE to GND** before power-up. Connect **SLEEP to 5 V**. Leave **VREF and CS unconnected externally**; their factory 10 kΩ / 2.49 kΩ network sets approximately 4.4 A current limiting with 5 V on SLEEP. Leave IMODE at its factory pulled-down setting. Insulate unused FAULT, CS and VM connections separately. Never short CS to ground or bypass the factory current limit.

U1 L78L05ACZ supplies 5 V from the fused 12 V bus. ST's TO-92 **bottom view** identifies pin 1 OUT, pin 2 GND, pin 3 IN; follow that drawing rather than assuming a front-view pin order. Put 100 nF at IN/GND and 100 nF at OUT/GND. All logic grounds join driver GND.

|Connection|Destination|
|---|---|
|5 V|Common of gold SPDT momentary toggle; driver SLEEP|
|OPEN throw|OPEN endpoint COM; its NC returns to node OPEN|
|CLOSE throw|CLOSE endpoint COM; its NC returns to node CLOSE|
|node OPEN|Driver PH/IN2 and anode of D1|
|node CLOSE|Anode of D2|
|D1 and D2 banded cathodes joined|Driver EN/IN1|
|3.9 k resistor 1|node OPEN to GND|
|3.9 k resistor 2|node CLOSE to GND|
|3.9 k resistor 3|EN/IN1 to GND|
|Driver PMODE|Hard ground; do not leave floating|
|Driver SLEEP|5 V continuously while powered|

The two 1N4148 diodes form an enable OR, not motor flyback protection. With 5 V logic, the conservative diode-high screen is 4 V, above 1.8 V driver requirement. Each selected dry-contact loop carries approximately 2 mA. Use the specified sealed gold-contact Omron D2VW-01L2-1MS switches; ordinary 5 A silver contacts are not a qualified substitute for this signal load.

|Switch and loop state|EN|PH|Result|
|---|---:|---:|---|
|Released|0|0|Brake: both outputs low|
|OPEN held, OPEN NC closed|1|1|Open|
|CLOSE held, CLOSE NC closed|1|0|Close|
|Selected NC opens or its wire breaks|0|Either|Brake; opposite direction remains available|
|Power or 5 V lost|Disabled|Either|Coast; do not call this a mechanical brake|

The driver must remain in **PH/EN mode**. In the alternative IN/IN mode, both commands low would coast. Thermal/overcurrent protection can automatically retry while the switch remains held; there is no latched jam shutdown. Release immediately if movement stalls. This version is attended only.

## Installation and wall-box layout

Use the stock Hammond 1591DBK flame-retardant ABS box, 150 × 80 × 50 mm, with its supplied lid screws. The conservative layout reserves a 130 × 60 × 40 mm central interior working volume, away from corner posts. Place the 55 × 44 mm quarter-proto board in the left half; the 15.24 × 17.78 mm driver, regulator, diodes and resistors fit on that board. Keep 470 uF capacitor height within the 28 mm board/component budget. Support the board on two M3 screws with insulating box floor and extra nuts/flat washers; no metal fastener may contact a live pad. Keep copper/pigtails clear of mounting holes. The drawing is a component-placement/keepout plan, not an etched-PCB layout.

The toggle occupies the right side of the lid. Put the 8 mm jack hole in the left end wall. Put the existing 16.5 mm M16 conduit entry in the right end wall. Reserve the fuse-holder pocket and wiring space shown in [wall-box layout](wall_box_layout.svg). Field-drill the plastic after laying the actual parts into these keepouts. A drilled box has no independently established IP54 rating. Mount with wall anchors appropriate to the existing wall; building-specific anchors and tools are not part of the device BOM.

One flexible conduit carries two 16 AWG motor wires and four 22 AWG endpoint-loop wires. Buy ONE 50 ft 16 AWG spool, ONE 100 ft 22 AWG spool and ONE 25 ft 22 AWG reserve spool. Cut two 20 ft power runs and four 20 ft signal runs; label both ends. The remaining 10 ft power and 45 ft signal material covers pigtails/branches and slack. Verify the actual endpoint branch routes fit before cutting; 20 ft was a rough user route length. Nominal conduit fill 20.1%. The wire is 104.4 °C rated, not continuous-flex cable. Leave a broad loose movement loop, restrain the stationary end and keep it clear through the actual linkage's full sweep.

Mount both endpoint switches on the **fixed existing frame**, actuated by the moving linkage. OPEN must stop before the known metal-on-metal contact; CLOSE stops before loading the closed window. Drive-wheel rotations cannot determine position because traction can slip. Use factory M3 mounting holes and noncountersunk heads in plastic. Adjust the trip points with the motor disconnected, then test at low preload, then normal preload. Provide overtravel margin for the switch's own travel and the measured motor stopping distance; the photo-derived kinematic endpoints are not surveyed installation coordinates.

## Commissioning and heat acceptance

First confirm jack polarity, PMODE ground, SLEEP 5 V, approximately 4.4 A current chopping, and correct direction at the bench. Do not hold a stalled motor to test a fuse. The source/connector are 5 A and the nominal current limit 4.4 A; the arithmetic screen also considers 4.84 A at+10%, but that is a sensitivity rather than a certified production tolerance.

Start with attended strokes only: breakaway should finish within 0.5 second; after breakaway, motor current must stay at or below **1.375 A** (Pololu's general 25%-of-stall-current recommendation). A persistent current above this means stop and reassess friction/load/ratio; do not increase the limit to force travel. Allow at least 60 seconds rest after a full stroke, and release if travel exceeds 40 seconds or binds. Expected reference travel is 28.6 seconds; low-voltage/hot-winding sensitivity 36.5 seconds. 30–35 seconds is an accepted target, not a promised stopwatch result.

Keep motor-case and opener internal air below 55 °C for initial trials, wall-box air below 40 °C, and driver board below 70 °C. These are conservative commissioning criteria, not manufacturer motor temperature ratings. Pololu does not publish a 60 °C ambient rating for this motor. Log temperatures during realistic sunroom hot soak and repeated representative strokes; cool down before approaching a limit. Do not infer that a 140°F room or sun-heated enclosure is qualified from ASA material data or a bulk heat calculation. The driver 2.1 A continuous figure was measured at room temperature in open air; its enclosed behavior must pass these measured trials. Current chopping and thermal retry are not unattended safety control.

Measure actual stopping distance in both directions and place endpoint trips far enough before binding/contact. Confirm selected-loop disconnection stops, and reverse remains possible. Prove grip with the minimum useful spring preload, never beyond its 20 mm stop. Check mount slip and coupling engagement cold and after hot soak. The numerical, clearance and logic audits are complete; installed friction, stopping distance and temperature require the real assembly. Tools for current/temperature measurement, solder and wall-specific anchors are installation supplies, not hidden device electronics.

Future smart-home control can retain the driver and endpoints, but needs a separate interlocked controller, latched jam/timeout/thermal handling and restart behavior before unattended operation.

Sources: [Pololu motor](https://www.pololu.com/product/4742), [driver pinout and thermal conditions](https://www.pololu.com/product/4035), [MeanWell supply](https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF), [Switchcraft jack](https://www.switchcraft.com/dc-power-jack-0-084-2-1mm-pin-solder-lugs-termination/721a/), [Hammond box](https://www.hammfg.com/part/1591DBK).
