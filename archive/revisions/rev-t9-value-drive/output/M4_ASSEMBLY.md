# M4.1 exact board assembly

Use stock Adafruit1609 half-size Perma-Proto. View from component side, row1 at left and row30 at right; A above B..J. Drawing orientation is defined by manufacturer coordinates, not a mirrored solder-side view. Print assembly_map.svg or open it alongside this list.

## Preparation

Cut the following copper links on the underside before mounting parts. Cut only between adjacent pads; inspect with magnification and verify every cut is open with a meter. These are trace cuts, not holes or board-outline cutting.

|Cut|Between pads|
|---|---|
|1|C4 — D4|
|2|C5 — D5|
|3|C6 — D6|
|4|C7 — D7|
|5|C8 — D8|
|6|C9 — D9|
|7|C10 — D10|
|8|C11 — D11|
|9|A19 — B19|
|10|B19 — C19|
|11|C19 — D19|
|12|T2.1 — T2.2|
|13|T2.2 — T2.3|

## Main parts

QT Py headers: E4..E10 and I4..I10, USB toward row1. Driver components face up: only its five middle logic pins get header pins in C6..C10. Leave VM and VREF unconnected; no power-side header. Driver VIN/GND/OUT1/OUT2 use direct insulated16AWG pigtails, IMODE gets a direct GND jumper, and FAULT/CS get signal pigtails. Insulate the underside of its power pads; prototype copper never carries motor current. See driver_pinout.jpg in the firmware ZIP, or research/vendor/driver_pinout.jpg in the project. Bulk capacitor positive is T2.2, negative A2; its isolated VIN stub is connected directly to driver VIN within20mm. HCT notch toward row1, pins1..7 F13..F19; pins14..8 E13..E19. MCP6002 notch toward row1, pins1..4 F22..F25; pins8..5 E22..E25. Regulator marked face toward row30, IN/GND/OUT at A19/B19/C19; tab grounded, keep clear of wiring. HCT and buffer supply bypass leads run directly to their supply/ground pins, with the C_BUF body beside BUF pin8; the table provides tie points, not permission to lengthen the local bypass leads.

Mount the board through its two existing3.2mm holes at3.81/77.47mm from its left edge, centered across its width. Use two existing M3×20 screws, four M3 nuts as4.8mm spacer stacks, two upper retaining nuts and four washers. Four M3 nuts and four M3 screws remain for the two field limits. Do not use the printed head cover for electronics mounting.

## Every component terminal

One component lead per listed hole, except the four bypass capacitors marked direct IC lead joint: solder their sleeved leads directly to the specified IC/regulator leads above the board. Their supply-side body sits within2mm of the supply pin; they do not occupy another hole. Extended termination spacing for other small parts uses sleeved leads or short insulated extensions, with the body fixed at the gold marker. Resistors/diodes may stand upright, body height<=10mm; sleeve exposed leads. Diode pin1 is anode, pin2 is banded cathode. Capacitors except CB1 are nonpolar. Power/ground bypass connections to IC pins are short component-side leads.

|Part|Pin|Net|Hole|
|---|---|---|---|
|MCU|RX|RX|E4|
|MCU|FAULT|FAULT|E5|
|MCU|UNUSED_MISO|UNUSED_MISO|E6|
|MCU|UNUSED_MOSI|UNUSED_MOSI|E7|
|MCU|3V3|3V3|E8|
|MCU|GND|GND|E9|
|MCU|MCU5|MCU5|E10|
|MCU|RUN|RUN|I4|
|MCU|CLOSE_NC_3|CLOSE_NC_3|I5|
|MCU|OPEN_NC_3|OPEN_NC_3|I6|
|MCU|NTC_ADC|NTC_ADC|I7|
|MCU|CLOSE_3|CLOSE_3|I8|
|MCU|OPEN_3|OPEN_3|I9|
|MCU|CS_ADC|CS_ADC|I10|
|DRV|GND|GND|C6|
|DRV|EN|EN|C7|
|DRV|PH|PH|C8|
|DRV|GND|GND|C9|
|DRV|5V|5V|C10|
|HCT|1|PERMIT|F13|
|HCT|2|RUN|F14|
|HCT|3|EN|F15|
|HCT|4|GND|F16|
|HCT|5|GND|F17|
|HCT|6|UNUSED_H6|F18|
|HCT|7|GND|F19|
|HCT|14|5V|E13|
|HCT|13|GND|E14|
|HCT|12|GND|E15|
|HCT|11|UNUSED_H11|E16|
|HCT|10|GND|E17|
|HCT|9|GND|E18|
|HCT|8|UNUSED_H8|E19|
|BUF|1|CS_BUF|F22|
|BUF|2|CS_BUF|F23|
|BUF|3|CS_FILTER|F24|
|BUF|4|GND|F25|
|BUF|8|3V3|E22|
|BUF|7|NTC_BUF|E23|
|BUF|6|NTC_BUF|E24|
|BUF|5|NTC_FILTER|E25|
|U1|1|VIN|A19|
|U1|2|GND|B19|
|U1|3|5V|C19|
|CB1|+|VIN|T2.2|
|CB1|-|GND|A2|
|R4|1|OPEN_CMD|A26|
|R4|2|OPEN_3|A27|
|R5|1|CLOSE_CMD|A29|
|R5|2|CLOSE_3|A30|
|R6|1|OPEN_NC|F26|
|R6|2|OPEN_NC_3|F27|
|R7|1|CLOSE_NC|G29|
|R7|2|CLOSE_NC_3|G30|
|R8|1|OPEN_3|C1|
|R8|2|GND|C2|
|R9|1|CLOSE_3|G20|
|R9|2|GND|G19|
|R10|1|OPEN_NC_3|D3|
|R10|2|GND|D2|
|R11|1|CLOSE_NC_3|A20|
|R11|2|GND|A21|
|R1|1|PERMIT|G13|
|R1|2|GND|G12|
|R2|1|RUN|J11|
|R2|2|GND|J12|
|R3|1|PH|B1.1|
|R3|2|GND|B2.1|
|R12|1|CS|F21|
|R12|2|CS_FILTER|G24|
|R13|1|CS_FILTER|H24|
|R13|2|GND|H25|
|R14|1|3V3|C4|
|R14|2|FAULT|D5|
|R15|1|3V3|D11|
|R15|2|NTC_FILTER|D12|
|R16|1|5V|A13|
|R16|2|GND|A14|
|R17|1|5V|C13|
|R17|2|GND|C14|
|R18|1|CS_BUF|G1|
|R18|2|CS_ADC|G2|
|R19|1|NTC_BUF|T1.12|
|R19|2|NTC_ADC|T2.12|
|D1|1|OPEN_NC|H26|
|D1|2|PERMIT|H28|
|D2|1|CLOSE_NC|I29|
|D2|2|PERMIT|I28|
|D3|1|5V|J3|
|D3|2|MCU5|D10|
|C_IN|1|VIN|A19 (direct IC lead joint)|
|C_IN|2|GND|B19 (direct IC lead joint)|
|C_U1|1|5V|C19 (direct IC lead joint)|
|C_U1|2|GND|B19 (direct IC lead joint)|
|C_HCT|1|5V|E13 (direct IC lead joint)|
|C_HCT|2|GND|F19 (direct IC lead joint)|
|C_CS|1|CS_FILTER|J24|
|C_CS|2|GND|J25|
|C_NTC|1|NTC_FILTER|B12|
|C_NTC|2|GND|B14|
|C_BUF|1|3V3|E22 (direct IC lead joint)|
|C_BUF|2|GND|F25 (direct IC lead joint)|

## Insulated underside jumpers

Add all listed jumpers; crossing insulated wires do not connect. Cut to route with slack, not to a straight-line drawing length. Keep solder/lead protrusion below1mm and jumper layering below3mm, leaving the4.8mm board standoff clear. Each jumper endpoint has its own free pad except the isolated regulator leads and bulk ground: those use one insulated component-side piggyback lead, explicitly marked in assembly_map.json. Do not force two leads into their holes. The digital connectivity audit verifies these connections and trace cuts, not the quality of solder joints.

|Net|From|To|
|---|---|---|
|3V3|A22|A4|
|3V3|B4|D8|
|3V3|B22|E11|
|GND|B2.2|G16|
|GND|H16|G17|
|GND|H17|B21|
|GND|C21|A18|
|GND|B18|A17|
|GND|B17|A15|
|GND|I17|H19|
|GND|I16|F12|
|GND|B15|A9|
|GND|B9|A6|
|GND|B6|B2|
|GND|I19|G25|
|GND|C15|D14|
|GND|C18|B19|
|GND|D15|D9|
|RUN|F4|F11|
|RUN|G11|G14|
|CLOSE_NC_3|F5|B20|
|CLOSE_NC_3|C20|F30|
|OPEN_NC_3|F6|A3|
|OPEN_NC_3|G6|G27|
|NTC_ADC|T2.3|F7|
|CLOSE_3|F8|F20|
|CLOSE_3|H20|B30|
|OPEN_3|F9|A1|
|OPEN_3|G9|B27|
|CS_ADC|F2|F10|
|EN|G15|A7|
|PH|B1.2|A8|
|5V|F3|A10|
|5V|B10|B13|
|5V|D13|C19|
|PERMIT|F28|H13|
|CS_BUF|G23|G22|
|CS_BUF|H22|F1|
|NTC_BUF|T1.1|A23|
|NTC_BUF|B23|A24|
|NTC_FILTER|A25|A12|
|VIN|A19|T2.2|

## Field and pigtail connections

|Connection|Board net/tie point|
|---|---|
|VIN|A19|
|GND|E9|
|5V|C10|
|OPEN_CMD|A26|
|CLOSE_CMD|A29|
|OPEN_NC|F26|
|CLOSE_NC|G29|
|CS|F21|
|FAULT|E5|
|NTC_FILTER|E25|

Join grounds at the driver supply return, with a separate logic return. Connect loop wires exactly as NETLIST.md. Connect NTC bead from NTC_FILTER to GND at the driver PCB. Use component-side piggyback joints with sleeving at the listed tie points; do not add another lead into occupied1.2mm holes. VIN and motor power are direct heavy-wire branches; soldering them to the proto rails would invalidate the plan. Label both ends of every field wire.

After assembly, verify continuity against the table with boards unpowered, then follow COMMISSIONING.md. No power or motion test has been performed by the software audit.
