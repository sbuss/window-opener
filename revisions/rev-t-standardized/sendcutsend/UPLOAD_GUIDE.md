# Rev T sheet-metal quote files

**Fabrication hold:** the new front bearing flange is not verified across bend tolerances. [Alignment audit](../BEND_ALIGNMENT_AUDIT.md). Do not order the T base as drawn.

Keep S2 unchanged. Upload these four individual parts together:

|File|Qty|Material|Operations|
|---|---:|---|---|
|S01_base.step|1|0.187-inch5052-H32|Laser cut,five90°bends,R6.35mm,K.43;two8.2mm90°countersinks on motor side of front flange|
|S02_rear_hanger.step|1|0.125-inch304 stainless|Laser cut,one93°bend from flat (87°included),R3.81mm,K.38|
|S03_front_plate.step|1|0.125-inch6061-T6|Flat laser cut|
|S04_keeper.step|1|0.125-inch6061-T6|Flat laser cut|

The S identifiers remain for continuity;these files are revision T. Do not
mix S2 base/hanger/prints with T. Matching DXFs are cut-only references,
without bend lines,dimensions or countersink majors to cut accidentally.
Use STEP plus the operation callouts for formed/countersunk ordering.

Countersinks are ordinary secondary hole operations,not a billet CNC
housing or bearing fit. Inspect chosen screw compatibility and supplier
bend/countersink preview before payment. Published process capability is
not acceptance of this particular five-bend part. Spring return first;
front/rear/side sequence and tool access need supplier confirmation.

[Assembly,hardware and measurements](../MANUFACTURING.md).
