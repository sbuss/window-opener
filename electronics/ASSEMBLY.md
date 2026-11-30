# Assemble the M5 controller

Use the files in manufacturing/ for the custom carrier. Request two assembled top sides on a five-board, two-layer FR4 lot. Upload M5-gerbers.zip, BOM-JLCPCB.csv and CPL-JLCPCB.csv. Do not send these electronics files to SendCutSend. See the PCB specification in CALCULATIONS.md. The factory BOM contains 49 SMT placements; the user installs the following through-hole parts after inspection: XIAO C6, Pololu4035, RECOM R-78E5.0-0.5, seven 2-pole and one 3-pole screw-terminal modules. Two 2-pole modules interlock at each 4-pole connector J2/J6. Use the exact TB0011-350 series, not a 5.08 mm substitute.

Open hardware/M5.kicad_pro for the editable native design, drawings/schematic.pdf for the circuit, drawings/assembly-top.svg for reference positions, and review.html for the simplified assembly map. All coordinates below are top-view millimetres from the board's upper-left; pad 1 is square on the through-hole connectors. Read terminal labels in the assembly map; connector orientation changes around the perimeter.

## Before adding modules

Check the factory's placement preview against the native pad numbers. Especially inspect U2/U3 pin 1, U6/U7 SC70 pin 1, and U8's TI TL431B DBZ pinout: **1 cathode, 2 REF, 3 anode**. TL432, a different TL431 package, or a nominally similar reference may have a different pinout. D1/D2/D3 cathodes use native pad1; D3 cathode goes to STOP_OK. C1 is 1210/50 V, C2 1206/25 V, C3 0805/25 V. F1 is a 0603 500 mA fuse. Do not substitute an automatically matched package.

With no 12 V, USB or modules connected, inspect soldering and check for rail shorts. Board input J1 is only the low-current 12 V tap. Power the tap from a current-limited bench source or the protected supply with the motor disconnected. Measure 5 V and VREF (~3.468 V) before fitting modules; verify polarity and the input fuse. A meter's continuity beep is not a substitute for measuring rail resistance and checking polarity.

## Stock modules

Install the XIAO component side upward, USB pointing toward the board's right edge (+X). The native footprint puts GPIO0/pin1 at (24.62,28.38), GPIO16/pin7 at (9.38,28.38), GPIO17/pin8 at (9.38,43.62), and 5 V/pin14 at (24.62,43.62). Use 14 pins from the specified PBC07SAAN strips and a **6 mm removable gap gauge** under the module while soldering. These headers have 5.84 mm mating pins, 2.54 mm insulators and 3.05 mm posts (11.43 mm overall). Put the shorter posts toward the module and float the insulator in the gap: its upper face about 1 mm below the module underside. The long pins then reach through the carrier PCB, and the short pins through the module. Do not put the insulator against the main PCB and expect the 5.84 mm pin alone to bridge a 6 mm gap plus the module PCB. Both joints must protrude through their boards; check the actual module thickness before soldering. Fit the specified U.FL external antenna before radio operation. Firmware selects external RF: GPIO3 low and GPIO14 high. Do not operate this layout with the internal chip antenna over the carrier copper.

Install Pololu4035 component side upward, in the labelled orientation: left logic row bottom-to-top VM(unfitted), GND, EN, PH, PMODE, SLEEP, VREF. Right power row bottom-to-top VIN(unfitted), GND-power(unfitted), OUT1(unfitted), OUT2(unfitted), IMODE, FAULT, CS. Fit **only nine header pins**: six logic pins GND through VREF, plus IMODE/FAULT/CS on the opposite end. Use a **6 mm clear gap** below the carrier; the same floating-insulator arrangement above must pass fully through both boards and form good joints. Remove the gauge after soldering. The PCB has no holes below the high-current pads; this is intentional.

Solder insulated 16 AWG leads directly to carrier VIN, GND-power, OUT1 and OUT2. Insulate the underside of these joints and secure the cable to the enclosure so pulling it cannot lever the header joints. Connect supply positive through the retained 5 A main fuse to VIN; negative to GND-power. Connect OUT1/OUT2 to the two 20 ft motor conductors. Connect the retained 470 µF/35 V bulk capacitor and 1.5KE18CA TVS directly across VIN/GND close to the carrier; capacitor positive to VIN. Keep that loop short. Split a separate small 12 V/GND branch from the protected supply junction to PCB J1. Do not pass motor power through J1, the PCB fuse, or the signal headers.

## Field and panel connections

| Connector | Pin 1 onward | What connects |
|---|---|---|
| J1 | 12V_IN, GND | Fused supply tap, correct polarity |
| J2 | 5V, OPEN_RET, 5V, CLOSE_RET | Two separate NC endpoint loops |
| J3 | 3V3, CMD_OPEN, CMD_CLOSE | Momentary centre-off OPEN/CLOSE common and throws |
| J4 | 3V3, STOP_OK | STOP common and NC terminal; NO is unused |
| J5 | NTC_FILTER, GND | Retained 10 kΩ/B3977 NTC bonded to insulated driver package area |
| J6 | 5V, GND, ENC_A_RAW, ENC_B_RAW | Included5VHall pickup:5V/GND/OUT;pin4unused,≤25mA |

Route J2's first 5 V wire to OPEN switch COM; its NC returns to OPEN_RET. Repeat independently for CLOSE. Both loops are powered independently of the command buttons; do not copy M4's maintained-switch excitation wiring. Four22AWG conductors cover these two20ftloops;three more serve theHall head. Mount switches on the fixed/moving window structure so each opens before mechanical contact, including the metal-on-metal endpoint identified by the user. Mounting on the drive tire cannot detect tire slip or independently define sash travel. Use COM/NC, insulate unused NO terminals, label both ends.

OPEN/CLOSE uses the specified gold-contact SPDT mom-off-mom toggle. STOP uses the specified gold-contact SPDT pushbutton, wired COM/NC: released = continuity, pressed = open circuit. Fit its red cap and label it STOP. It is a stop control, not a certified emergency-stop system. Confirm the actual switch terminal diagram/continuity before wiring. Do not connect mains voltage to any panel control.

Bond the NTC adjacent to the driver IC with a thin electrically insulating thermal attachment. Its leads must not touch carrier pads or motor wiring. Keep the CS divider/buffer routing as fabricated; do not replace it with long high-impedance flying wires. The wall-box temperature sensor is for driver protection; it is not a sun-shielded interior-air sensor for future temperature automations.

## Wall-box layout

Retain Hammond1591DBK in a shaded indoor position. PCB lower-left at (10,2.5) in the conservative 130×60 mm interior, underside 4.8 mm above the floor. Use the two M3 board holes with the existing screws/nut spacers; there are no new counterbored precision metal parts. The stock modules' 6 mm gaps and component envelopes remain below z=25 mm. Place lid toggle centre at (25,20) and STOP centre at (65,20); two 6.35 mm panel holes, each body/lug envelope at or above z=25 mm. Insulate the lugs. Keep the right-hand volume x=115–128 mm for the jack and bulk capacitor. Keep the USB service path and antenna cable clear. Check real supplied switch nut/body tolerances before drilling the inexpensive plastic lid.

The retained barrel jack, fuse holder, main cable entries and service loop follow M4's installation. Rigid conduit stops on fixed building structure; a flexible section/service loop accommodates opener motion. Install the Hall pickup per ENCODER.md before enabling the motor. Three extra22AWG wires share the conduit with four limit wires and two motor wires. Two100ftspools provide200conductor-ft;seven23ftsignalruns use161ft,leaving39ft local/slack. Conduit nominal fill27.22%;retain service loop.
