# T15 hardware and assembly changes

Retain the motor,shaft,bearing mounts,tire,stock spring,hinge and front steel
eyes/pin from T14. Use [hardware_bom.csv](hardware_bom.csv) for modeled quantities.

1. Front plate: stock1018 steel flat bar,1/8 x2 inches,cut2-1/8 inches long
   (3.175 x50.8 x53.975 mm). Drill two6.5 mm eye clearance holes and the5.5 mm
   drawbolt adjustment slot. The slot is made from two drilled holes joined
   with a file; retain its6 mm center travel. Deburr all edges and coat bare
   steel. The upper plate surface must seat flat against the yoke's lower leg.
2. Fit an8 mm long6IDx8OD steel spacer below each eye hole,then the retained
   M5 washer and plain nut. Both eyes and the35 mm shoulder pin remain stock.
   The remaining eye thread tail is1.645 mm. Use metal-only threadlocker as
   before. Do not replace the smooth shoulder with threads in the yoke gap.
3. Rear mount: stock1-1/2 x1-1/2 x1/8 inch steel angle,cut2 inches long.
   Trim4.47 mm from the vertical free edge so it clears the hinge barrel.
   Drill two7.3 mm U-bolt holes at34.925 mm centers and two4.8 mm hinge holes
   at18 mm centers. An8IDx10ODx8 mm steel spacer under each U-bolt leg retains
   the old short-tail stack. These differ from the front6ID spacers because
   the U-bolt is6.35 mm diameter. Use the stock U-bolt and its nuts/washers.
4. Fixed hinge leaf: M4x16 flat-head screws replace M4x25. Moving leaf stays
   M4x25. The fixed leaf is now square to the L-angle; hinge pin and moving
   leaf remain at the previous datums. Confirm free barrel rotation before
   tightening. The shortened fixed screws leave2.825 mm thread beyond nuts.
5. Bond the Hall sensor to the exposed housing-edge pad,flat sensing face
   toward the pulley. Nominal sensor body center X0,Y-50.7 mm. Use about0.2 mm
   adhesive behind its flat back and a small external strain-relief fillet.
   Leave the front sensing face unobstructed. The small capacitor is inside
   the housing; sleeve the soldered leads,then pot/strain-relieve them clear
   of the tire. No separate pickup mount or hardware.
6. Bond eight bare4x3 mm magnets evenly at50.7 mm radius on the pulley face.
   The model allows0.2 mm bond thickness and3.3 mm magnet-to-sensor-case gap.
   Real rust/paint,flare geometry,runout and field strength must be checked:
   hand-turn a full revolution and count exactly eight clean pulses,then
   repeat across release travel and warm operation. Keep the mechanical
   limit switches as the travel stops; do not infer endpoints from pulse count.

The bracket outline/holes are dimensioned in `templates/drilling_templates.svg`.
Print at100% and verify the50 mm scale bar before using it as a paper template.
No taps or countersinks are required in the two new stock sections. Countersinks
are in the retained purchased hinge. No new SendCutSend or CNC order is needed.

Stock sources checked29 November2026:

- [Front1018 flat bar,OnlineMetals4808](https://www.onlinemetals.com/en/buy/carbon-steel/0-125-x-2-carbon-steel-rectangle-bar-1018-cold-finish/pid/4808).
- [RearA36 angle,OnlineMetals9911](https://www.onlinemetals.com/en/buy/carbon-steel/1-5-x-1-5-x-0-125-carbon-steel-angle-a36-hot-rolled/pid/9911).
- [Front6ID8 mm spacers,goBILDA1521-0008-0080](https://www.gobilda.com/1521-series-6mm-id-spacer-8mm-od-8mm-length-4-pack/).
- [Rear8ID8 mm spacers,goBILDA1522-0010-0080](https://www.gobilda.com/1522-series-8mm-id-spacer-10mm-od-8mm-length-4-pack/).

Local hardware-store steel sections to the same dimensions are interchangeable.
The exact predrilled hole layout is not stock; drilling/filing is required.
Cut lengths,coating,delivery and tax are not quoted here.


## Thin lid and two-fastener bridge

The3mm ASA lid carries no global spring bending load. Buy1018 steel flat bar,
1/8 x1-1/2 inches,cut3-1/2 inches long (3.175x38.1x88.9mm). Drill two4.6mm
holes at72mm centers and the11.5x17.5mm spring adjustment slot shown in
`templates/spring_crossbar_template.svg`. Deburr and coat it. Its underside
stays at the original spring seat,so spring length and preload are retained.

Put the two captive M4 nuts and12OD washers into the two chassis post pockets.
Install the steel crossbar into its seats,then put a stock4IDx6ODx10mm metal
sleeve over each hole. Slide the lid's rear tongues into the rear sockets and
lower its two6.6mm holes over the sleeves. Retain everything with two M4x25
socket screws and12OD washers. Their2mm tails are checked in CAD. The sleeves
stand0.141mm above the nominal cover surface;the washer/head loads pass through
metal instead of bending or tightly compressing the thin lid. Use the locknuts
and snug the assembly without crushing the ASA posts.

Spring force goes into steel crossbar -> metal sleeves/head washers -> screws
-> captive nuts/post washers -> chassis wall posts. The lid is captured by
those same two screws,located laterally by the sleeves,and held down at the
rear by its tongues. Six old roof screws and their hardware are removed;there
are two top fasteners total. Switch collars and motor/bearing mounts remain.

[Crossbar stock,OnlineMetals4807](https://www.onlinemetals.com/en/buy/carbon-steel/0-125-x-1-5-carbon-steel-rectangle-bar-1018-cold-finish/pid/4807)
· [10mm sleeves,goBILDA1502-0006-0100](https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/)
