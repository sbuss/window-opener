# T10 — existing-arm endpoint switches

[Interactive model](output/motion_review.html) · [Native FreeCAD assembly](cad/transom_endpoint_t10.FCStd) · [Assembly STEP](cad/transom_endpoint_t10.step) · [Mount BOM](mount_bom.csv) · [Export verification](output/export_verification.json)

Two existing-specification Omron D2VW-01L2-1MS roller-lever switches mount to the stationary pulley cover and are actuated by the existing swing arm. There is no new rotating tab or rod collar. The existing T9 drive, eight-magnet M5.2 pulley pickup, controller and base fit-print remain separate and unchanged.

The cover-to-arm axial gap is the user's measured **37 mm**: cover inner face X=-61 to arm outer face X=-24. The output rod is **21.5 mm diameter**, replacing the old 16 mm context assumption. Cover thickness is 5 mm; the reported 51 mm local flange height is represented as its local breadth in the switch plane. The nonlocal cover shape, rod position in that flange, 52 mm crank radius, 20 mm arm width, 5 mm arm-cheek thickness and angular travel are still photo-derived/context assumptions. The 37 mm dimension alone does not establish those other dimensions.

## Mount arrangement

- **Blue A:** two stock 35 mm M3 female/female spacers bolt straight to two 3.4 × 10 mm adjustment slots made in the existing cover.
- **Orange B:** a single **39.5 × 43 × 3.175 mm flat 6061-T6 extension plate** moves the support past the cover edge, with two stock 40 mm spacers. Its switch body stays outside the arm sweep. The extension bolts to the cover with two M3 through bolts; two slots provide switch adjustment.
- Both switches have their rollers in the same axial plane. Model roller overlap with the 5 mm arm cheek is 4.25 mm. The extension clears the corrected rod by 1.25 mm nominally.
- All new fasteners are M3; no new pivot, tapped housing, bent bracket or machined shaft is added. This plate uses the same 1/8-inch 6061 stock as the existing flat front attachment plates.

The long switch bodies did not clear the arm root in an initial direct-only layout. The small B extension is the result of checking that interference, not an extra shaft attachment. The supplied model includes both switches, spacers, washers, screws, extension and existing linkage together.

The switch drawings show a 33 × 15.9 × 10.3 mm body envelope; mounting holes are staggered by 22.2 mm longitudinally and 10.3 mm vertically. The roller is 4.8 mm diameter and 4.8 mm wide. Nominal endpoint contact is modeled with 4.8 mm depression: 4 mm maximum pretravel plus 0.8 mm nominal overtravel, against the listed 1.6 mm minimum overtravel. Roller/lever shapes are dimensional contact envelopes, not vendor internal-motion CAD. Actual switch trip tolerance and coast require adjustment on the mechanism.

## Mount parts and fabrication files

See [mount_bom.csv](mount_bom.csv) for exact quantities and buying links. The two switches are already included in the M5.2 shopping list. New spacer/fastener/extension costs are **not included** in the previous $418.08 stock-parts subtotal; this model update is not a repriced delivered quote.

Würth **970350366** and **970400366** are stock 35/40 mm aluminum, 6 mm hex, M3 female/female spacers. Their manufacturer drawings specify 7 mm end thread depth. Cover-side M3×10 screws engage 4.5 mm in A and 6.325 mm in B; switch-side M3×16 screws engage 5.2 mm after the 10.3 mm switch and 0.5 mm washer. Two more M3×16 bolts secure the extension through the cover with washers and M3 nuts. Existing four M3×20 switch bolts are superseded for this mount; the two PCB M3×20 bolts remain.

Only **one new flat part** is added:

- `cad/L01_extension_cut_mm.dxf`: 1:1 millimetres, one outer cut boundary, two round holes and two slots. No etching, bends, taps or countersinks.
- `cad/L01_extension_flat.step`: matching 3.175 mm flat reference, 6061-T6.
- `cad/LIMIT_A_mount_reference.step` and `LIMIT_B_mount_reference.step`: installed purchased-hardware reference sets, **not parts to fabricate**.

Field slots/holes are made in the existing cover. A fixed template cannot be treated as final until the actual arm endpoints have been set. The plate cut file is nominal design geometry, not a vendor-approved quote. Do not upload the whole assembly STEP for machining. Existing T9 SendCutSend and fit-print packages are unchanged.

## Motion and acceptance

The viewer retains the inherited **-68° to +48° illustrative linkage range**. A and B are not assigned OPEN/CLOSE because actual endpoint angles have not been measured. Use End A / End B to inspect roller contact, and Overview to see the whole assembly. During installation, place the limits before the known open-end metal contact and before forcing the closed window. Each switch must remain actuated at its endpoint and release on reverse travel. Establish stopping distance by testing; the nominal 0.8 mm overtravel is not a coast allowance guarantee.

Digital checks sample 59 linkage positions in 2° steps: fixed new switch hardware clears the modeled two arm cheeks, pin and lead screw; new hardware also clears inherited fixed structure and the corrected output rod. This is a sampled, nominal check, not a guarantee of physical clearance or every intermediate swept surface. The 51 mm flange orientation, actual arm profile/radius, cover outline and site mounting access should be compared to the model before drilling. No powered motor, spring-preload or hot-operation qualification is implied.

## Sources and rebuilding

- [Omron D2VW manufacturer drawing](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2vw.pdf), pages 5–6; archived as `research/Omron-D2VW.pdf`.
- Würth manufacturer drawings archived from distributor mirrors: [35 mm](https://www.micro-semiconductor.ru/datasheet/c6-970350366.pdf), [40 mm](https://www.ic-components.com/files/9f/970400366.pdf). Official download endpoints returned HTTP403 during this work.
- User measurements/photos are recorded in `research/limit-switch-mount-2026-10-27` at repository root.

Generator: `cad/build_limits.py`; viewer: `build_viewer.py`. The generator refuses to overwrite untransferred GUI edits and preserves source model/print hashes. After rebuilding, run `research/verify_exports.py --endpoint-mount revisions/rev-t10-endpoint-switches` with the FreeCAD Python runtime, then rebuild the viewer. Native, STEP, flat DXF and matching parameters are versioned together. Native CAD validity is not physical proof.
