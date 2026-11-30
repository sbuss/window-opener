# Rev T2 sheet-metal quote files

Use these four parts together;T1 is preserved. **T2 adds four underside base
countersinks. The stock floor bearing and four base bends remain.**

|File|Qty|Material|Operations|
|---|---:|---|---|
|S01_base.step|1|0.187-inch5052-H32|Laser cut,four90°bends,R6.35mm,K.43;four underside M4 countersinks|
|S02_rear_hanger.step|1|0.125-inch304 stainless|Laser cut,one93°bend from flat (87°included),R3.81mm,K.38|
|S03_front_plate.step|1|0.125-inch6061-T6|Flat laser cut;no countersinks|
|S04_keeper.step|1|0.125-inch6061-T6|Flat laser cut;no countersinks|

Supplier instructions request minor holes only in upload geometry. The base
quote STEP and DXF therefore have straight4.8mm minor holes;configure the
four countersinks as secondary operations in the supplier app. The separate
[finished reference](../machining/S01_base_finished_reference.step) and native
assembly show the intended countersinks;do not upload that reference as the
cut-only profile. Other DXFs have no dimensions/bend lines to cut accidentally.

Base countersink centers: X=±16 at Z=-85.85 and-29.7mm in assembly coordinates.
Entry from the floor underside Y=-121.1660025213,axis toward+Y. Target90°,8.2mm
major,4.8mm minor,1.7mm deep;intended DIN7991 M4 head8mm OD sits0.1mm recessed.
Verify direction and actual supplier configuration in the checkout preview.
Their M4 default may resize the minor hole;retain the specified4.8mm clearance
or get a revised fit check before accepting a changed hole. Do not silently
substitute a larger ISO10642 head or different minor/major/depth.

Countersinking precedes bending. Major diameters clear the modeled half-die
zone;spring-return/rear/side sequencing and press-brake access still require
supplier preflight. These are quote/configuration files,not supplier acceptance.
No countersinks are needed in the small front jaws or printed covers:stock
metal finishing washers provide those head seats.

[Assembly and hardware](../MANUFACTURING.md).
