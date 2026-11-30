# Supplier-interface audit — 14 October 2026

**The drivetrain is substantially documented, but the complete mechanism is not ready for a full fabrication order.** This audit found real design/procurement issues as well as measurements that can only be checked on the assembled window. A user-owned caliper would not resolve the missing supplier information or the electrical design gap.

The preferred housing attachment remains **an off-the-shelf pipe clamp**. The housing is approximately27.375mm OD from the user's86mm circumference measurement. There is no need for an exotic material or a custom precision bore. Select a readily purchasable clamp, adapt the bracket to its mounting connection and check grip on the actual painted tube. A pipe-hanger load rating alone does not establish resistance to twisting in this installation.

[Per-part CSV](parts_audit.csv) · [machine-readable ledger](parts_audit.json) · [updated BOM](../../revisions/rev-p-value/PARTS_LIST.md) · [current CAD](../../revisions/rev-p-value/cad/transom_value_rev_p.FCStd)

## What is now established

| Interface | Evidence and conclusion |
|---|---|
| Motor geometry | Downloaded and visually read the E-S manufacturer drawing linked by RobotShop.7mm shaft offset,26.5mm gearbox length,47mm rear body/encoder length,6mm shaft projecting21.5±0.5mm and12mm D-flat. The12mm-diameter front boss projects6mm. |
| Motor correction | Previous boss was2mm long and flat9.5mm. Corrected generator, FreeCAD, STEP and viewer mesh. New boss clears the coupling by3mm. Motor insertion is12–13mm with1–2mm separation from the driven shaft. [Saved-CAD checks](../../revisions/rev-p-value/output/motor_drawing_checks.json) include the added boss against every other modeled part. Rear connector/cable space remains outside the dimension drawing. |
| Wheel / hub / shaft | Correct black60A2in Stealth variant and6mm D HD Nub, stock6mm D shaft, coupling and bearing posts. Vendor STEP/drawings establish nominal bore/pilot/bolt-pattern interfaces. Wheel25.4mm versus pulley22.225mm leaves only1.5875mm overhang per side; tracking and contact on the rounded rims need physical checking. |
| Motor supports | Existing P1 correction seats both37mm-clamp feet on10mm spacers. Six drivetrain support contacts remain checked. Motor screws insert4.825mm nominally. Bearing screw depth has a separate issue below; contact checks did not establish blind-hole tolerance. |
| Cable gland | M12x1.5,15mm male thread and separate5mm nut span the3.175mm panel. Cable max4.42mm fits3.5–7mm grip. Supplemental inner-thread/nut envelopes have positive nominal clearance to nearby motor, rib and spring. External gland, cable bends and full motion routing remain unmodeled. |
| Controller enclosure | Hammond drawing gives193.41×113.41×61mm assembled;58.25mm describes body without lid. Maximum PCB185×89mm. This is an envelope check, not a complete component layout. |
| Purchase links | Repaired the25mm M4 screw and Loctite222 URLs. The supply and half-size prototyping board currently show out of stock. Generic size selectors are still labeled as selectors, not exact buy buttons. |

## Issues that need design or sourcing work

These are **our design tasks**, not a request for the user to measure purchased components before they exist.

1. **Housing clamp:** CADDY454005 is discontinued. Its modeled35mm mounting offset and usable boss thread depth were assumptions. Do not buy it solely because it is still drawn. A current standard clamp or U-bolt is a reasonable replacement; update the bracket and bolt to that part. Fischer79443 FRS Plus25–30 has published35mm offset,74mm width,56mm height andM8/M10 mounting thread, but usable thread depth and an economical US purchase source were not established. It is a candidate, not a completed substitution. A dimensioned SuncorU-bolt catalog was also saved; adopting it requires a saddle/bracket revision.
2. **Pivot retention:**90323A338 supplies6mm ofM5 thread. The1mm washer plus5mm nylon locknut consumes all6mm, leaving zero nominal protrusion. This does not prove the locknut fails, but it does not establish reliable nylon engagement with tolerance reserve either. Select a documented longer-thread pin or shorter suitable retention arrangement and update the model/BOM.
3. **Bearing bolts:** nominal5.825mm insertion is almost the5.9mm cylindrical threaded span in supplier STEP. The CAD span is not a guaranteed usable blind-hole depth. Confirm bottom/runout or shorten the bolt with adequate engagement. Do not infer seating solely from a collision test that excludes intended screw/hole contact.
4. **Motor protection:** motor stall current is1.6A; the stockDRV8871 breakout regulates at approximately2A. Its protection and the2A fuse do not implement a latched stalled-motor shutdown. The manual circuit has no jam detection or timeout. A current/time cutoff must be implemented and tested, independently of the optional home-temperature automation. The existing control document is a specification, not delivered working firmware.
5. **Controller installation:** the selected PCB standoff listing lacks spacer height. Terminal blocks accept26–20AWG while the fuse-holder leads are16AWG; a suitable insulated transition is required. Exact board locations, switch holes and wiring layout still need design.
6. **Endpoint hardware:** actual switch/flag positions were never established, and the BOM still has a generic bracket placeholder. The limit switches themselves do not complete this mechanical attachment.

The stock spring has documented48–80mm length range and8kg maximum load, but no published force/extension curve. Its required roughly19.47N per spring may or may not occur within our48–60mm adjustment. Calibration is a selection test: if the target is outside that interval, change the spring. Do not call its force qualified merely because its length fits.

## Ordinary physical checks after design correction

- Clamp grip on the painted housing, housing condition and actual swivel clearance.
- Tire traction, tracking/runout and deformation on the two pulley lips. The measured395mm circumference1–2mm below the lip implies roughly127.73–129.73mm outer diameter, not an exact128.732mm measurement.
- Actual operating force, stroke/endpoints, startup current and motor temperature. The user's5lbf estimate is the load-screen assumption.
- Spring calibration, pivot freedom, sheet/tab/nut-pocket fit, cable loop and tool access.

These are prototype checks, not reasons to custom-machine every part. The housing measurement is sufficient to seek a standard clamp in the right range; a caliper is useful later but is not the remedy for undocumented mounting details.

## SendCutSend CNC option

SendCutSend currently offers3-,3+2- and5-axis milling in6061-T6 aluminum, in addition to sheet cutting. A small adapter is therefore a possible fallback if it simplifies the connection. None is selected, uploaded or quoted here. Their published±0.005in general tolerance does **not** by itself meet the current8H7 bushing-seat requirement; that fit needs an explicitly suitable machining/finishing process. [CNC service](https://sendcutsend.com/services/cnc-machining/).

## Evidence, validation and limits

The75-row ledger distinguishes nominal drawing checks, catalog selections, missing dimensions, blocked refreshes, unavailable stock and unresolved design. Automated retrieval returned403 for several distributor pages; McMaster sometimes returned a JavaScript shell. Neither is treated as dimensional proof. The motor PDF was subsequently recovered through the browser; both failed fetch and successful download provenance are retained. No seller was contacted, no order/upload was made and no remote repository was created.

`cad_interface_measurements.json` records the **P2 baseline before correction**, including the old2mm motor boss. It must not be confused with the current P3 motor check. Its hash identifies that baseline. The correction's new native hash is recorded in the current motor and delivery reports.

Full Rev P verification after the correction:159 valid native shapes and817 STEP solids;8,967 nominal changed-part pair checks; nine release poses and45 combined site/release poses; nine closed DXF/flat-STEP round trips. The targeted motor test additionally checks the corrected boss against every modeled part. Flat cutting contours are unchanged from the prior Rev P milestone; the ZIP now prominently records the fabrication hold. Old revisions remain preserved in Git. This confirms file consistency and the stated nominal checks, not manufacturing release or a proven installation.

Primary sources: [RobotShop motor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm), [archived manufacturer drawing](motor_drawing.pdf), [nVent CADDY454005](https://www.nvent.com/en-us/caddy/products/efs454005), [Fischer79443](https://www.fischer.hk/en-hk/products/installation-systems/pipe-clamps/two-screw-pipe-clamps/pipe-clamp-frs-plus/79443-frs-plus-25-30), [Suncor U-bolts](https://suncorstainless.com/steel-product/standard-u-bolt/), [TI DRV8871 datasheet](drv8871_datasheet.pdf), [Adafruit driver overview](https://learn.adafruit.com/adafruit-drv8871-brushed-dc-motor-driver-breakout/overview), [Hammond drawing](hammond_drawing.pdf), and per-row archived supplier pages.
