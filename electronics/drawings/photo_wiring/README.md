# Photo wiring diagram

Use [the four-sheet assembly PDF](../output/pdf/T21-photo-wiring.pdf), or zoom [the complete image](../T21-photo-wiring-overview.png). This is the current photo wiring diagram. The earlier AI-generated colored-wire illustration is rejected and must not be used.

1. Motor power, input harness, fuse and TVS.
2. Feather power, service disconnect, diode and antenna.
3. UART and the two factory-wired NC limit switches.
4. Hall pickup.

The same boards appear on multiple sheets. Complete all four sheets. G0 symbols identify **one common insulated ground splice**. JP is the fused positive splice; JR joins the two incoming positive cores; JS joins the two black switch leads to the SMC ground pigtail. These are wire splices, not additional boards or purchased terminal blocks. Wire colors in the drawing identify functions; label actual wires with their IDs. Factory switch colors are fixed: red NC, black COM.

Every connection has a matching row in [wire_list.csv](wire_list.csv). Source images, cropped only by the PDF viewport, are in [photos](../photos/SOURCES.md). The regulator reference is the D24V22Fx family's manufacturer pad-layout photo; verify the purchased module is the specified **5 V D24V22F5 / Pololu 2858**.

## Connection review

| Connection | Photo/terminal check |
|---|---|
| Input 12 V | Mean Well R7B contacts 1 and 4 positive; 2 and 3 negative. The list on sheet 1 is not a connector-face drawing. Verify the socket's contact numbers and actual voltage polarity. |
| U1 power | Top-to-bottom at the four large power holes: GND, OUTA, OUTB, VIN. Connect the corresponding positions in the supplied blue screw terminals. |
| U1 serial | TX above RX/SDA; VM below RX/SDA is unused. Return is the bottom square GND pad on the serial edge. The two boards cross TX to RX. |
| U1 limits | A1 and A2 are the two center analog-header pins. Neither adjacent 3.3 V power pin is used. Factory red switch wires go to A1/A2; black wires return to GND. |
| U2 regulator | VIN above the square GND pad; VOUT below it. EN and the offset PG pad are unused. |
| U3 power | USB/5V is the top-row pad after BAT and EN in the photo. GND is the bottom-row pad after the two 3V pads. No battery is fitted. |
| U3 UART | RX and TX are the two pads before DB at the lower right; DB is unused. Firmware uses GPIO38 RX and GPIO39 TX. |
| U3 Hall | 3V is the first 3V pad after RST; it goes only to H1 VCC. Top-row 9 is GPIO9 and connects to H1 DOUT. Neither 3V pad connects to ground. |
| H1 Hall | Pin order in the photograph: DOUT, AOUT, GND, VCC. AOUT is unused. |
| D1 TVS | Bidirectional 1.5KE18CA across fused VIN and ground, not in series. |
| D2 diode | 1N5819 anode toward regulator; banded cathode toward Feather. |
| J2 service | One matched contact interrupts only the positive 5 V feed; the second contact is unused and insulated. Ground remains connected. |
| Antenna | Factory MHF3/w.FL coax snaps onto Feather's matching RF socket. No soldering. |

## Checks performed

`verify_connections.py` compares 29 labeled connections (28 electrical lead segments and one antenna coax) with 15 independently specified electrical nets. It rejects six injected errors: 3V shorted to ground, USB power on BAT, wrong UART destination, missing Hall ground, wrong switch contact, and diode reversal.

`verify_drawing.py` checks that every connection appears exactly once, the source photos match their hashes, and **every rendered wire endpoint** matches either a locked photo-pad coordinate or the correct component symbol endpoint. Twenty-three photo-pad anchors are locked to the reviewed manufacturer references. Different nets cannot overlap or share endpoints. The only crossing is the two UART wires on sheet 3, drawn with a white separation gap and no junction dot. All four rendered sheets and the combined image were visually reviewed.

These are digital diagram checks. During assembly, leave power disconnected, check continuity against the wire list and check for supply-to-ground shorts. Verify regulator output and connector polarity before attaching the Feather. Complete the existing [commissioning procedure](../../COMMISSIONING.md), including both endpoint trips and actual motor direction.

## Manufacturer references

- [Adafruit Feather pinouts](https://learn.adafruit.com/adafruit-esp32-s3-feather/pinouts).
- [Pololu SMC terminal map](https://www.pololu.com/docs/0J77/4) and [serial interface](https://www.pololu.com/docs/0J77/4.2).
- [Pololu 2858 regulator](https://www.pololu.com/product/2858).
- [Waveshare Hall sensor](https://www.waveshare.com/wiki/Hall_Sensor).
- [Omron D2HW contact forms and lead colors](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2hw.pdf).
- [Mean Well GST160A R7B pin assignments](https://www.meanwell.com/Upload/PDF/GST160A/GST160A-SPEC.PDF).
- [Vishay 1N5819 polarity](https://www.vishay.com/docs/88525/1n5817.pdf).

To regenerate, run `make_diagram.py` with ReportLab, Pillow and Poppler available, then run both verification scripts. The renderer never asks an image model to place wires.
