# T11 — compact cover-mounted limits

[Interactive model](output/motion_review.html) · [FreeCAD assembly](cad/transom_endpoint_t11.FCStd) · [Assembly STEP](cad/transom_endpoint_t11.step) · [Saddle STL](print/Compact_switch_saddle.stl) · [Mount BOM](mount_bom.csv)

The same two Omron switches are turned **90°**, with their 33 mm bodies running along the rod inside the measured **37 mm cover-to-arm gap**. Their existing roller levers reach the existing swing arm. The switch bodies end 4 mm short of the arm's outer face.

**Removed:** all four long metal standoffs and the custom metal extension plate. **Added:** two identical, small ASA saddles with rounded roots, each **17.85 × 33 × 18 mm**, plus ordinary M3 mounting hardware. There is no new shaft collar, rotating tab or custom metal part. The motor housing is unchanged; installation only adds holes to the existing fixed cover. The previous T10 model is preserved in Git and its own revision folder.

The saddles bolt directly to the fixed cover. Each has two short adjustment slots in its foot and two holes for the stock switch. Nylon-insert M3 locknuts retain the fasteners without needing crushing preload on the plastic. Both brackets are the same print, installed at different orientations.

## Wiring and installation

The stock switch's lead exit now faces the cover. The model explicitly includes one **8 mm wire pass-through for A**. B’s lead bundle exits beyond the existing cover edge and needs no additional cutout in the nominal model. Deburr and round these openings, protect the lead bundle with suitable sleeving/edge protection, and secure it to the fixed structure. Do not pull wires across a bare metal edge. The modeled protected bundles turn up the back of the fixed cover with a 6 mm centerline bend radius, then continue into the existing field wiring; the complete wall route is not modeled. No wire attaches to the rotating arm.

The existing cover needs four M3 clearance holes, plus the one lead opening. Set actual trip positions before drilling; the CAD angles remain the inherited **-68° / +48° illustrative endpoints**, not measured OPEN/CLOSE assignments. A/B labels avoid implying an unverified direction. Each switch must remain actuated at its endpoint and release when reversing. Set OPEN before the known metal contact and CLOSE before forcing the window shut. The physical stopping allowance still needs commissioning.

The switch/roller dimensions come from the [Omron D2VW drawing](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2vw.pdf). The model uses a rigid hinge-lever envelope and the roller's actual radial-axis orientation. Nominal endpoint depression is 4.8 mm: 4 mm maximum pretravel plus 0.8 mm nominal overtravel, below the listed 1.6 mm minimum overtravel. This is not a proof of actual switching tolerance or motor coast.

## Printing

Print **two copies** of [Compact_switch_saddle.stl](print/Compact_switch_saddle.stl), millimetres, **100% scale**, in the supplied orientation. Footprint is only 17.85 × 33 mm; height 18 mm. It fits the selected 200 × 200 mm bed. The broad L-shaped outline starts on the bed and the 3.4 mm cross holes are small bridges.

Use **ASA for the installed brackets**, matching the planned guard material. Starting settings: 0.4 mm nozzle, 0.2 mm layers, four walls, five top/bottom layers and 30–40% infill. Inspect the slice for small-hole support/bridging and clean the holes to a free M3 clearance fit; do not globally scale the part. These are starting settings, not a slicer-tested machine profile. PLA is only for a cool static fit check. The existing printed metal-base mockup must still never carry the motor/spring loads.

The saddles carry only the switch reaction and small switch mass; the motor, traction and spring load paths remain in the existing metal structure. Keep washers against the plastic and switch case, hold the locknut while snugging the screw, and do not crush the print. Inspect for shift, creep and loosening during hot commissioning before relying on powered endpoint stops. ASA material selection alone does not qualify an installed bracket at 140°F.

## Parts and current cost scope

[Mount BOM](mount_bom.csv) lists the complete installed mounting set. The two switches and four M3×20 switch bolts already appear in the M5.2 buying list. Additional mounting purchases are four M3×16 bolts, eight M3 nylon-insert locknuts and twelve extra M3 washers beyond the four previously allocated to the limits. The four old plain limit nuts become spares. BelMetric remains the fastener vendor; no new vendor or metal fabrication order is introduced.

The previous T10 spacer and extension BOM is superseded for this candidate. The published $418.08 M5.2 subtotal has **not** been recalculated to include the new mounting fasteners or printing. No new delivered quote or purchase is claimed. The T9 SendCutSend files and metal-base fit-print ZIP remain unchanged.

## Verification and model scope

The generator checks new mounts against the two crank cheeks, pin, lead screw and inherited moving operator components at **117 poses, 1° apart**. It also checks corrected 21.5 mm rod and fixed-frame clearance, plus pairwise clearance among all new static switch, saddle, fastener and wire-envelope solids. The actual roller/lever solids are checked against the arm after applying their contact motion. Independent verification compares native/STEP exchange geometry, both installed saddle placements, the closed printable mesh and every inherited component's volume, position and bounds.

The user-measured rod diameter, 37 mm axial gap and 5 mm cover thickness are included. The 51 mm reported flange dimension is represented in the local cover plane. Its orientation/rod station, nonlocal cover outline, arm radius/profile/thickness and endpoint angles remain context assumptions. Sampled nominal CAD checks are not physical fit, a continuous swept-volume proof or thermal validation. Motor load paths and original manufacturing geometry are independently checked as preserved.

Build with `cad/build_limits.py`, verify with `research/verify_exports.py --endpoint-mount revisions/rev-t11-compact-limits`, then run `build_viewer.py`. Use FreeCAD's Python runtime for CAD scripts. The generator refuses to overwrite untransferred native GUI edits. Sources, native CAD, STEP, STL, BOM and final review are versioned together.
