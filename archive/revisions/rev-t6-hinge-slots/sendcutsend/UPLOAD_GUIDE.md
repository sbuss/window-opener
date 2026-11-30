# Rev T6 SendCutSend files

Use the T6 base and rear hanger with the two unchanged front jaw pieces. Quantity1 each. T3 native and all older releases remain preserved;the common-aluminum T4 experiment is on hold.

|File|Material|Operations|
|---|---|---|
|S01_base.step|0.187-inch5052-H32|Five90°bends,R6.35mm,K.43;four underside M4 countersinks;two M4×0.7 taps|
|S02_rear_hanger.step|0.125-inch304 stainless|One93°bend from flat (87°included),R3.81mm,K.38|
|S03_front_plate.step|0.125-inch6061-T6|Flat laser cut;no countersinks|
|S04_keeper.step|0.125-inch6061-T6|Flat laser cut;no countersinks|

**Upload STEP files using Sheet Cutting,not CNC Machining.** DXFs are alternate flat profiles;do not order them as additional pieces. For an unambiguous cart name,the [S01_base_T6.step upload copy](../output/S01_base_T6.step) and [S02_rear_hanger_T6.step](../output/S02_rear_hanger_T6.step) are byte-identical to their packaged files. Replace both S01 and S02 in the cart;keep the two front jaw pieces. Do not duplicate cart items.

## Base countersinks

The quote STEP/DXF contain four straight4.1656mm minor holes in the floor. Choose the exact displayed preset **0.315 /0.164 /90°** for those four holes only:nominal major8.001mm,minor4.1656mm,depth1.9177mm. Those inch values govern;do not use inconsistent approximate metric equivalents on the public chart.

The two4.8x6.8mm transverse hinge slots remain plain;do not tap or countersink them. The rear hanger also has two identical plain hinge slots. The two3.41mm cover prep holes receive **M4×0.7 tapping**,not countersinks. This separates the floor seats into their own diameter group and prevents accidentally countersinking hinge holes.

Countersink entry is the **floor underside**,assembly Y=-121.1660025213,axis+Y. Centers:X=±16,Z=-85.85/-29.7. Verify four conical openings on the outside bottom face in the3D preview. The separate [finished reference](../machining/S01_base_finished_reference.step) and native assembly include these cones;upload the minor-only quote file instead.

Use DIN7991 M4 heads8mm nominal OD. They seat effectively flush with the new preset. Same M4×20 motor and M4×12 bearing screws remain,with updated thread-stack checks. No new screw sizes or purchased parts.

## Bends and reliefs

Two rounded corner reliefs now cross5.5mm into the floor and6mm into the rear flange beyond the tangent lines,with1.5mm root radii. Flat normal relief depth12.0914mm exceeds the11.6078mm published rule. The actual supplier upload must show five90°bends **without** the former relief waiver. Do not accept a cracking/deformation waiver to bypass a file issue.

Two M4×0.7 through-tapped cover holes are atX=-19,Z=-142/-73.5. Configure tapping before forming. Final brake sequence/tool access remains the supplier's manufacturing review;an online configuration is not physical inspection.

See [supplier review status](../SUPPLIER_REVIEW.md) and [assembly notes](../MANUFACTURING.md).
