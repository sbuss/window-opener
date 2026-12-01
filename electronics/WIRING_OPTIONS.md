# Wiring: one entry, wireless control

Use the [checked photo wiring diagram](drawings/output/pdf/T21-photo-wiring.pdf), [complete image](drawings/T21-photo-wiring-overview.png), and [wire-by-wire list](drawings/photo_wiring/wire_list.csv) for assembly. All four sheets show the same boards.
[Printable wiring manual](drawings/output/pdf/T21-wiring-manual.pdf) - [power sheet](drawings/T21-wiring-1.png) - [signals sheet](drawings/T21-wiring-2.png).

The controller stays in the opener. Google Home uses Matter over Wi-Fi; no control cable returns to the wall. Unplug the reachable wall plug to remove motor power.

## Power

Use the unmodified Mean Well GST160A12-R7B plug-in12V adapter and Eaton P006-025 grounded AC cord. The25ft AC cord covers the roughly20ft route; put the adapter on a fixed, ventilated horizontal support near the opener. Its weight must not hang from the moving housing. No mains wiring enters the print.

Mate the factory plug to the Kycon KPJX-CM-4S inline socket on1m of Tensility30-03393 cable. Assemble the connector boot before soldering. Insulate every solder cup; clamp the intact6.0+/-0.25mm jacket in the connector's6.3mm opening. Confirm contact numbers by continuity, not color or viewing direction:

| Socket contacts | Destination |
|---|---|
|1 and4|Separate16AWG leads to the5A fuse input|
|2 and3|Separate16AWG leads to the common power-ground junction|

After the fuse, split positive to SMCVIN and regulatorVIN. Connect their grounds to the common ground. Use insulated multiwire splices rated for the actual combined copper area. The SMC includes its own local power capacitors;the separate470uF capacitor is removed. Retain the1.5KE18CA across SMCVIN/GND with short insulated leads at the power terminals. The fuse and diode are restrained by their bodies/loom,not their leads.

| Stock module connection | Connect to |
|---|---|
|RegulatorVOUT|1N5819 anode;banded cathode through the locking5V service plug to FeatherUSB/5V|
|RegulatorGND|Common ground and FeatherGND|
|SMCOUTA/OUTB|Motor's two16AWG pigtails;confirm OPEN polarity on the bench|
|FeatherTX(GPIO39)|SMCRX|
|FeatherRX(GPIO38)|SMCTX|
|SMCGND|FeatherGND|
|SMCA1|OPEN switchNC;itsCOM to SMCGND|
|SMCA2|CLOSE switchNC;itsCOM to SMCGND|
|Feather3V|HallVCC|
|FeatherGND|HallGND|
|FeatherD9(GPIO9)|HallDOUT|

Use the stock2.54mm female signal pigtails in the BOM for SMC/Hall headers. Cut the far end for terminal/splice connections;use the retained signal wire for longer local runs. Label each end and anchor the bundle so vibration or cable pull cannot unplug an individual housing. These26AWG jumpers are for signals only.

The5V service plug uses one matched contact only;the unused pair is cut short and insulated. Ground stays continuously wired to the common junction. Confirm continuity instead of relying on striped-wire colors. Leave a slack loop so the plug lifts into the open bay for unlatching.

Leave HallAOUT, unused SMC inputs and regulatorEN/PG disconnected. Do not use the SMC's150mA auxiliary rail to power the Feather. Do not fit the oldNTC,IO-expander,reference,buffers orJ4jumper. The manufacturer's[Hall example](https://www.waveshare.com/wiki/Hall_Sensor) explicitly uses3.3V;no level shifter is needed. Adjust its threshold again after changing supply voltage.

The SMC's internal3.3V pullups make either opened NC loop inhibit its corresponding direction independently of the Feather. Firmware reads the same inputs digitally through the SMC protocol. Loss of communications stops the SMC within its configured250ms timeout;fault recovery never automatically restarts the motor.

## Entry and strain relief

Keep the existingM16 flexible-conduit fitting as the single entry. Power's four insulated16AWG cores, three Hall wires and four limit wires share one short flexible loom. Strip only the power cable's outer jacket inside the protected breakout, preserving each conductor's insulation. Do not force the full6mm jacket plus seven extra wires into the9.906mm conduit bore.

Fix the mated power connector and jacketed cable to stationary structure. Leave a broad motion loop before the housing;rigid conduit cannot bridge the rocking joint. Separate internal ties restrain the leads before their terminals. Keep wires away from the spring, pulley, motor and lid seat. Use loose coax restraint and a gentle loop;no sharp bend at a boot, tight tie on RF cable or load on a board connector.

Solder the six Feather leads outside the enclosure:USB/5V,GND,3V,TX,RX,D9. Join ground branches at the insulated common-ground junction. Keep these joints clear of the mounting pads;leave at least2.5mm solder/insulation clearance behind the board. Restrain the Feather loom through its two floor slots before it reaches those joints. Unplug power before lifting the lid. **Disconnect and insulate the regulator’s5V feed before connecting computerUSB, even with12V off. For this direct-solder version, unplug the locking5V service connector; no desoldering is needed.** For USB service with12V disconnected, power the SMC through its own USB too, or disconnect its UART harness;this avoids powering an unpowered board through signal pins. The series diode prevents USB backfeed into the regulator. There is no carrier enable switch. Unplugging the wall adapter is the motor’s physical disconnect.

Pull-check strain relief and repeat the unpowered full-motion/lid-removal check after the first hot test.
