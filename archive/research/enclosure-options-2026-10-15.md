# Enclosure cost and printed-material review — 2026-10-15

Status: material/architecture recommendation, not a new released CAD model.
R2 and its native files, exports and milestone remain unchanged. The user
reports a SendCutSend housing machining quote of $760; no itemized quote or
replacement quote has been independently obtained. Do not treat the old
R2 review package as the economical enclosure design or as order approval.

The user questions suspending the motor from the lid and proposes a printed
housing. Evaluate a base-mounted drivetrain with a removable printed shell.
Do not carry the underside-of-lid suggestion forward as an accepted design.

## Heat assessment

150°F is 65.56°C. This is an elevated service temperature, not a printing
nozzle or bed temperature. Sun-heated surfaces and motor case temperature
can exceed air temperature; the actual shell temperature needs checking.

| Material example | Published thermal property | Assessment at 65.56°C |
|---|---|---|
| Bambu PLA Basic | HDT 57°C at 0.45 MPa | Reject for this hot enclosure |
| Bambu PETG HF | HDT 69°C at 0.45 MPa | Only 3.44°C below this test point; inadequate margin for this proposal |
| Prusament ASA | Prusa guide describes temperature resistance up to 93°C and UV resistance | Preferred candidate for an unloaded protective shell; this is not a continuous-load guarantee |
| PolyLite ASA | HDT 100.2°C at 1.8 MPa; 102.6°C at 0.45 MPa, per product data | Supports ASA candidacy; values are specific to the formulation and test |

HDT, glass transition, melting point and continuous service temperature
are different properties. HDT measures specified test deflection under a
specified load; it does not establish months of creep performance in a
printed spring seat, bearing mount, screw boss or clamp. Do not assign a
whole-mechanism 150°F operating rating from a filament table.

Recommended next architecture: a simple cut/bent metal base carrying the
stock motor mount, bearing cartridge/mount, suspension and spring reactions,
with a light-colored ASA cover providing sun/dust shielding. Keep a
removable lid free of drivetrain loads. Metal fasteners should seat on metal
spacers or other positive stops where clamp preload would otherwise compress
plastic. This is a design direction, not yet fitted/validated CAD. It can
remove the CNC enclosure operation; its actual price requires a new quote.

The existing milled housing cannot simply be printed unchanged and retain
its previous stiffness, tolerances, heat or load calculations. A full
structural printed housing remains possible to investigate, but requires a
print-specific design, layer orientation and sustained hot-load tests.

The friend's printer needs an appropriate build area, an enclosure for a
part of this size, ASA-capable hotend/bed temperatures, and suitable fume
ventilation. Prusa's ASA guide recommends a 260°C nozzle and a 105–110°C bed;
actual settings depend on the selected printer and filament. Printer model
and available ASA formulation have not yet been supplied.

## Existing SendCutSend files

Current reference folder: `../revisions/rev-r2-stock-shaft/machining/`.
The assembly STEP/native file includes purchased hardware; do not submit it
as one fabricated part. R2's custom parts are:

| File | Intended process | Status |
|---|---|---|
| R01_body.step | CNC 6061-T6 | Existing expensive housing quote reference; replacement under discussion |
| R02_cover.step | CNC 6061-T6 | Existing stepped lid; flat/printed alternative under discussion |
| R03_rear_hanger.step | Formed 0.125-inch 304 sheet, one bend | Formed reference; supplier must resolve bend development |
| R04_front_plate_0p125_6061.dxf | Flat-cut 0.125-inch 6061 | Existing individual profile |
| R05_keeper_0p125_6061.dxf | Flat-cut 0.125-inch 6061 | Existing individual profile |

`rev-r2-review.zip` is a review collection, not an approved order package.
`R03_hanger_REFERENCE_blank_0p125_304.dxf` is explicitly provisional and
must not be ordered cut-only as a finished developed blank. Stock axle,
motor mounts, bearing and hinge are purchased parts, not SendCutSend parts.

## Sources checked

- [Prusa ASA guide](https://help.prusa3d.com/article/asa_1809)
- [Bambu PETG HF product data, including PLA/PETG comparison](https://us.store.bambulab.com/collections/bambu-lab-3d-printer-filament/products/petg-hf?from=home_web)
- [Polymaker PolyLite ASA product data](https://polymaker.com/product/polylite-asa)
- [Formlabs explanation of thermal properties](https://formlabs.com/global/blog/how-to-choose-the-right-3D-printing-material/)
- [SendCutSend bending specifications](https://sendcutsend.com/bending-calculator/): 0.125-inch 5052 lists K=.44, effective 90° inside radius .125 inch; 0.125-inch 304 lists K=.38, radius .150 inch. These do not retrospectively approve R2's provisional 93° development.

No new CAD was generated, no supplier upload/order was made, and no new
complete price or physical heat validation is claimed by this review.
