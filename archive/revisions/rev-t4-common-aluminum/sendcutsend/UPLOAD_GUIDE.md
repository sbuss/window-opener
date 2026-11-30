# Rev T3 sheet-metal quote files

Use these four parts together;T2 is preserved. **T3 retains four underside base
countersinks. The stock floor bearing and five base bends include the additional rear cover return.**

|File|Qty|Material|Operations|
|---|---:|---|---|
|S01_base.step|1|0.187-inch5052-H32|Laser cut,five90°bends,R6.35mm,K.43;four underside M4 countersinks;two M4×0.7 taps|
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

T3 adds two M4×0.7 through-tapped return holes,X=-19,Z=-142/-73.5.
Use3.41mm sheet-metal tapping prep diameter per supplier chart. Configure
tapping on these two holes,not countersinking;threads are omitted in STEP.
Front return Z=-79..-36;rear return Z=-147..-117;gap clears motor clamp.
The rear return adds a fifth90°bend. Confirm short30mm rear bend length,
split-return tooling/access and combined tapping/bending with the supplier.
Tapping precedes forming;chase/check threads if the supplier requires it.
Do not mix T2 metal with T3 printed halves.

Supplier sheet tapping reference:
https://sendcutsend.com/services/tapping/

The supplier lists5052 and bending compatibility,and M4×0.7 with3.41mm prep.
This is not acceptance of this exact formed part or a fabrication price.
