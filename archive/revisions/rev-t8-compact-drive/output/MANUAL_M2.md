# Manual M2 — hold-to-run faster transom drive

Use with T8 and ServoCity638282. M1 power wiring/supply/switch selection is superseded. No ESP,firmware or smart-home dependency is required. A stock Pololu2991 driver switches the motor;the wall toggle and two endpoint limits carry only5 V signals. Releasing the toggle or reaching its active limit commands electrical braking. Removing mains power lets the motor coast;normal endpoint stopping must not depend on a power interruption.

[Wiring diagram](wiring.svg) · [Parts](bom.json) · [Whole-system buying list](../../procurement/2026-10-24/BUYING_LIST.md) · [Logic verification](verification.json) · [VE1 purchasing/fit audit](../../procurement/2026-10-24/value-engineering/README.md)

Procurement VE1 retains this circuit, driver and wire gauges. Buy the same Pololu2991 directly from Pololu. McMaster replaces the two costly cut-wire lines with one50ft16AWG spool plus100ft and25ft22AWG spools; these are spool quantities, not hundreds of spools. Short Qualtek heat-shrink refill packs share the DigiKey shipment. See the current buying list for exact variants and quoted freight.

## Power wiring

1. Use the supplied grounded C13 cord with the external MeanWellGST120A12-R7B brick. Keep mains entirely outside the custom wall box. Supply stays shaded and ventilated outside the opener.
2. KyconKPJX-PM-4S-S mates with the supply's KPPX-compatible R7B plug. **Pins1 and4 are +12 V;2 and3 are0 V.** Parallel both positive contacts and both negative contacts with16AWG pigtails. Use molded pin numbers and the manufacturer's view;verify polarity with a meter before connecting driver. Do not infer pin numbers from an unlabelled front/back photograph. Ground/shield terminal is not a substitute for either negative power contact.
3. Positive contacts -> inline10 A ATO fuse -> driver VIN/VM. Negative contacts -> driver GND. Use16AWG wire and included5 mm terminal blocks for motor power;the optional header power pairs are only6 A. The driver is rated above this project's current,but its advertised17 A rating assumes room temperature. No motor current through proto-board tracks.
4. Driver OUTA/OUTB -> two16AWG conductors in the20ft route -> motor terminals. LabelA/B;swap only these two leads if OPEN/CLOSE is reversed.100nF ceramic goes directly across motor terminals. No ordinary one-way flyback diode across a reversing motor.
5. Add470uF35 V low-ESR capacitor and bidirectional1.5KE18CA across VIN/GND at the driver. Keep leads short;capacitor stripe toGND. Included150uF remains. Use18kOhm from VREF to its adjacentGND;never leave the40 A default threshold for this motor. The graph suggests about8 A,but low settings are imprecise;measure the actual threshold during commissioning. CS is not a reliable current measurement during chopping/braking.

## Low-current control wiring

U1 L78L05ACZ supplies5 V from fused12 V. TO-92 pins1OUT,2GND,3IN are defined by ST's **bottom-view** drawing. Put100nF fromIN toGND and100nF fromOUT toGND close to its leads;the nearby470uF bulk also decouples input. ST does not require external capacitors for stability. Do not connect5 V to the driver's3V3 output. Driver SLP remains enabled as supplied;FLT andCS are unused,individually insulated.

-5 V -> common of goldSPDT momentary(ON)-OFF-(ON) wall toggle.
- OPEN throw -> open-limitCOM -> open-limitNC -> nodeOPEN. NodeOPEN connects directly toDIR,and to the **anode** ofD1.
- CLOSE throw -> close-limitCOM -> close-limitNC -> nodeCLOSE. NodeCLOSE connects toD2anode.
- Both diode **banded cathodes** join nodePWM -> driverPWM.
- Three3.9kOhm resistors:OPENtoGND,CLOSEtoGND,PWMtoGND. All circuit grounds common.

The selected microload limits are D2VW-01L2-1MS. Manufacturer wiring is blackCOM/redNC/blueNO;confirm continuity on receipt and insulate unusedNO separately. Do not use the old5 A silver-contact version in this small signal circuit. Selected branch current is approximately2 mA at5 V,above the5 V1 mA microload reference.22AWG wire carries only these control loops.

|Toggle|Relevant NC contact|DIR|PWM|Result|
|---|---|---|---|---|
|Released|Either state|Low|Low|Brake|
|OPEN held|Open limit closed|High|High|Open|
|OPEN held|Open limit tripped|Low|Low|Brake|
|CLOSE held|Close limit closed|Low|High|Close|
|CLOSE held|Close limit tripped|Low|Low|Brake|

The opposite direction remains available after a limit trips. A broken selected limit wire removes that command. This is not a fault-tolerant safety controller:shorted limit wires bypass protection,and a short to5 V can command movement. Current chopping limits force/current but **does not automatically shut down a jam**. Attend movement and release immediately if it stalls. Release to neutral and let motion stop before reversing. No firmware or automatic restart timer is included.

## Physical assembly and limits

Solder the driver control header and small signal circuit onto the stock55x44 mm quarter Perma-Proto board;use the supplied power terminal block for VIN,GND,OUTA,OUTB. Verify header row nets against the driver silkscreen before soldering;do not bridge adjacent proto strips. Low-current components occupy the remaining board area. Mount board with twoM3 screws through its mounting holes,plain washers and nuts as short stand-offs;leave copper clear of metal hardware. The90x90x60 mm box leaves room for this board;dry-fit toggle,jack and conduit at different edges before field-drilling so their backs cannot hit the driver or capacitor. DINcutout:13 mm center bore,two3.2 mm mounting holes at19 mm centers. No custom PCB fabrication.

One flexible conduit enters each box. Route two16AWG motor leads and four22AWG limit-loop leads. VE1 buys one50ft BLACK16AWG spool (8054T16, choose50ft), one100ft BLACK22AWG spool (8054T13, choose100ft) and one25ft WHITE22AWG spool (8054T13, choose25ft), quantity ONE of each. This preserves50ft16AWG and125ft22AWG total single conductor;these are not finished-cable lengths. Main20ft route uses40ft motor wire and80ft signal wire. Label all six at both ends;leave a loose protected loop for housing motion. Protect factory limit leads and extra local branches from rubbing. Both replacement gauges are stranded tinned copper with220F/104.4C rated PVC insulation. Nominal six-wire fill is20.1% of the existing9.906mm-ID conduit; retain the current M16 fittings. This is ordinary flexible lead wire, not a continuously flexing cable-chain product.

Heat-shrink packs HS1/HS2 retain1/8in and1/4in nominal sizes. Select by the actual finished splice:1/8in tubing supplies at3.2mm ID and recovers to at most1.6mm;1/4in supplies at6.4mm and recovers to at most3.2mm. Use the smaller size for single16AWG joints when it can slide over the joint; do not leave oversized tubing loose on insulation. Slide tubing on before soldering, and fully cover the joint and adjacent insulation. Q2-F operating range is-55to135C with125C approvals; use these ratings for the tubing, not as a whole-unit temperature rating.

Mount limits to the **existing stationary frame**,not the spinning pulley or motor shaft. Their roller levers must be actuated by the moving opener arm/linkage at the actual closed and open positions. Exact installation coordinates cannot be taken from the photo-derived linkage CAD. Position OPEN before metal contact and CLOSED before forcing the seal/mechanism. Start several pulley revolutions short,then approach in short taps and establish stopping margin. Do not bottom the lever;D2VW's published overtravel is1.6 mm. A rotating-wheel flag repeats49times and cannot identify the endpoint.

## Commissioning

First bench-test with motor uncoupled:both directions,release brake,and each limit open in turn. Check5 V rail and connector polarity before driver insertion. Observe startup current and actual chopping threshold;18k is a starting selection,not a calibrated8 A limit. Never stall the motor for a sustained current test.

Install dry with loose coupling,align both stock clamps without forcing shaft sideways,then tighten. Begin with low spring preload and short commands;increase only enough for repeatable clear-travel starting. Check jaw/hinge/U-bolt for movement and tire tracking on both pulley lips. Set limits conservatively before full-speed tests;observe overrun at both ends. Electrical braking has no calculated zero-overrun guarantee.

Short-stroke thermal trial:log motor-case and enclosure-air temperatures during hot soak and representative cycles. Initial manual operating envelope:both below55 C,at least60seconds rest after a full stroke,no direct solar heating of controller/supply. Stop if temperature exceeds55 C,preload or grip changes,or case/gearbox becomes abnormally hot.60 C is the motor's published **ambient** maximum,not a whole-device rating. A140 F room may already reach that limit before solar/self-heating;this design is not qualified to operate in that condition. Corrected total-motor heat sensitivities include brush/gear/no-load losses as well as winding heat; the former winding-only estimate does not qualify hot duty. See [drive/heat audit](../../revisions/rev-t8-compact-drive/DRIVE_AUDIT.md).

Future automation can replace the manual command stage with an interlocked controller while retaining endpoint inputs and power hardware. Unattended use additionally needs timed/current jam shutoff,thermal sensing,manual override and reboot behavior;none is silently included inM2.

## Manufacturer sources

- https://www.pololu.com/product/2991
- https://www.st.com/resource/en/datasheet/l78l.pdf
- https://www.meanwell.com/Upload/PDF/GST120A/GST120A-SPEC.PDF
- https://components.omron.com/us-en/products/switches/D2VW
- https://www.te.com/en/product-3-1825137-8.html
- https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/316/KPJX-PM_Panel_Cutout.pdf
