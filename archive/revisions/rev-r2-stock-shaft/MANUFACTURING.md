# R2 external rear suspension

One purchased rear hinge outside the enclosure replaces two internal pivot
stations. A front compression draw-bolt loads the cover beside its sidewall.
The current model is a checked digital prototype,not a manufacturing release.
Q17 is retained unchanged in../rev-q-machined and its Git milestone.

|Item|Q17|R2|
|---|---:|---:|
|Custom pieces|6|5|
|CNC/precision-machined pieces|5|2|
|Sheet pieces|1|3|
|Internal machined pivot assemblies|2|0|
|Body length / width|192.5/71mm|194.5/71mm|
|Custom aluminum|721.0g|701.9g|
|All custom metal,including steel|733.9g|779.2g|

This removes one custom shaft from R1 and both machined drops from Q17.
It does not reduce ordinary-fastener count. The bent steel hanger adds mass. No machining-price
saving or complete project price has been quoted.

Only the body and cover are machined. The finished stock axle needs no
cutting or alterations. Two front jaw plates are simple0.125inch6061 flats. The rear bracket is one bent
0.125inch304sheet. Stock hinge knuckles are not custom machined.

## Assembly and service

1. Inspect the old vertical C-yoke,bottom leg and tube. User-confirmed tube
   circumference86mm gives27.375mm OD;the old strip is30mm wide. Accept
   strip thickness3–5mm and clear jaw insertion without forcing the casting.
   Other site positions and profile details remain photo-derived.
2. Install the rear U-bolt and bent plate loose. Its central front notch
   clears the swivel pad. Install the stock hinge with twoM6x16DIN7991screws
   and DIN439thin nuts. Full-height nuts and longer screws are not equivalent.
   The fixed leaf is tilted3deg so177deg nominal opening has release reserve.
3. Bolt the moving hinge leaf directly to the body with twoM6x25screws and
   ordinaryM6nuts. The top-open R3 pockets provide flat nut seats. Tighten
   these before installing the motor if socket access is obstructed.
4. Install the motor,stock2101-0006-0060shaft,bearing cartridge,spacers and
   wheel. The full-length flat aligns with the D-bore Nub. Tighten the Nub
   set screw on the supplied flat and the coupling's clamp/set screw as
   specified by their suppliers. The Nub/front2mm spacer and rear coupling/
   4mm spacer capture the shaft assembly with0.10-0.30mm cold axial freedom.
   Do not squeeze both inner races together. Check free hot/cold rotation.
   No bearing retaining compound or activator is used. Q17's custom journal
   tolerances,17-4strength and adhesive instructions are superseded here.
5. Capture only the lower C-yoke leg between R04 and R05 with twoM4x20screws
   and nuts. TheM5x70full-thread draw-bolt hangs from R04 atX=-25,Z=-56.
6. Before installing the cover,place the lower adjusting locknut,lower wide
   washer,20mmstop sleeve,coil and upper wide washer on the draw-bolt. Hold
   the enclosure. Fit the cover over the rod and fit all sixM4cover screws.
7. At nominal aligned tire contact,set the spring's actual installed length
   to22.5mm initially. The20mmsleeve leaves2.5mm of spring compression travel.
   Check actual preload,traction and free movement in both motor directions.
   Adjust/slide/clock the rear clamp to center the tire;its full-width axial
   allowance is only1.5875mm per side before float and manufacturing errors.
8. Use removable threadlocker on ordinary nuts as specified in the inherited
   BOM;keep it away from spring sliding surfaces and bearings. No guessed
   tightening torque is a demonstrated clamp-grip rating. Check tube ovality,
   coating damage and grip before powered use.

**Unload the spring while supporting the enclosure BEFORE removing the
cover.** The cover now carries the spring load. Its two local screws are
27mm apart. Do not treat it as a freely removable cosmetic lid. One flexible
conduit and the shaded wall controller fromcontrols/rev-c are unchanged.

## Fabrication

- R01/R02:6061-T6,ordinary±0.127mm unless the drawing says otherwise. Main
  pocket and local R3 nut reliefs are top-open. No matched pivot axes,pressed
  pivot bushes,transverse spring-seat undercuts or arc stops. Rear hinge holes
  are8mm clearance;the stock hinge supplies its own precision pin fit.
- R01:5mm walls/floor,8mm end wall,9.5mm usableM4cover taps. Existing motor and
  stock bearing-clamp floor interfaces retain Q17 datums. Front axle access
  plug and one16.5mmconduit entry with stockM16nut are preserved.
- R02:3mm stepped cover. Wheel mouth plus one8.5mm draw-bolt hole;all old
  pivot/spring channels are removed. SixM4x10ISO10642 screws,9.1mmcounter-
  sinks;two local rim bosses take the spring reaction.
- R03:laser-cut0.125inch304 plus ONE bend. Finished insideR3.175;93deg rotation
  from flat (87deg included). FormedSTEP governs. The REFERENCE flatDXF uses
  K=.42;the supplier MUST redevelop it for actual tooling/springback before
  fabrication. Its cut-only DXF contains no bend lines to cut accidentally.
  Bend center in the reference blank is27.293mm from the
  front edge. No machining of hinge knuckles or clamp-boss threads.
- R04/R05:laser-cut0.125inch6061;flatSTEP andDXF agree. Deburr all edges and
  holes;do not use the old4mmkeeper or6mmfront-drop drawings for this model.
- D11:goBILDA2101-0006-0060,finished6x60mm stainless D-shaft. Purchase as-is;
  it is absent from the custom machining package. SupplierSTEP is archived
  in research/vendor. Factory shaft/bearing compatibility is published;the
  supplier does not state alloy,yield,fatigue or a numerical shaft tolerance.
  The previous17-4capacity and±.002mm journal claim do not apply. See
  STOCK_SHAFT.md for nominal interfaces,load demands and proof limits.

## Load and heat evidence

The1,920 correlated static cases solve all six equilibrium equations.
Nominal spring length22.5mm gives135.45N reference;calculated operating normal
force65.01–87.88N includes a15percent spring-rate reduction. The5lbf pull
estimate needs a worst coefficient0.342 in this sensitivity. That is a
requirement,not a measured tire/paint traction coefficient.

The sleeve stops spring compression at20mm:167.70N reference,below209.07N
catalog maximum. Receipt bands for free length32.5–33.5mm,rate±10percent and
stop19.9–20.1mm are design acceptance requirements,not manufacturer-promised
tolerances. The20/50/70C dimensional screen stays below196N at the stop and
keeps more than3.3mm above the catalog compressed-length limit. This does
not rate the motor,bearing grease,whole hinge or installed system for70C.

The cover's conservative15mmstrip/27mmspan calculation at209.1N gives
0.037mm linear deflection and125.5MPa K2 gross bending comparison. Rear pin,
6mmhinge leaves and front plate gross comparisons are recorded separately.
The rear sheet is66mm wide. A13-section combined bending/torsion screen
rejected the initial56mm width against the stated200MPa K2 comparison;
widening the same sheet gives194.5MPa in the extreme sensitivity case.
This checks the complete hinge wrench through the bend,not just vertical
weight. The bend remains inside the body's nominal transverse width.
No FEA,fillet peak stress,fatigue,ground-end contact or supplier hot allowables
are implied. Positive sideways/axial retention comes from the stock hinge,
not friction against a freely swivelling point hook.

The [manufacturer's room-temperature tests](https://www.jwwinco.com/fileadmin/user_upload_jwwinco/downloads/technical_section/scharniere_metall.pdf)
publish GN237-AL-50-50 force values of3000/4300N radial
and2300N axial. They are separate test directions/configurations,not an
installed combined10.2Nm moment or hot-service rating. Rear U-bolt grip and
old tube wall capacity remain physical acceptance items;catalog dimensions
alone cannot establish their installed torque resistance.

Existing operator envelopes remain estimates. Incoming part dimensions,
real spring force,tire compression/runout,clamp grip,pinch protection,actual
travel/endpoints,conduit restoring force and whole-system hot commissioning
must be checked before unattended operation. Stock-shaft material/load capacity is not certified by nominal fit.
Electronics retain Q17's wall
location and protection design;this revision does not claim a fabricated PCB.

## Evidence files

[Native](cad/transom_hanger_rev_r2.FCStd),[STEP](cad/transom_hanger_rev_r2.step),
[parts](PARTS_LIST.md),[geometry](output/geometry_checks.json),
[loads/heat](output/load_checks.json),[exports](output/export_verification.json).
NativeSHA256:4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3.
