# Rev T front bearing mount: fit during assembly

Reviewed 2026-10-16. User accepts a small manual bend correction if needed.
**Retain the integral front flange; fit and align during assembly.** Standard
bending tolerances do not guarantee alignment without fitting. Native CAD and
geometry exports remain unchanged. The earlier alignment-only fabrication hold
is superseded by this assembly requirement; supplier preflight and the other
documented site/part checks remain required.

The stock goBILDA 1614 cartridge contains the precision bearing seats. The
10 mm sheet opening only clears the shaft/spacer. Sheet cutting is not being
asked to produce a bearing press fit. However, the cartridge face follows the
front flange angle while the motor clamp sits on the base floor. That makes
bend angle part of drivetrain alignment.

[SendCutSend](https://sendcutsend.com/services/cnc-bending/) publishes ±1° for
these short sheet-metal bends and ±0.015 inch (±0.381 mm) bend-to-edge tolerance.
The latter is a process allowance, not a complete hole-to-floor tolerance
allocation for this part. Do not sum every unrelated base bend into this datum
path, or substitute laser-cut tolerance for formed alignment.

The reproducible [angle-only calculation](check_bend_alignment.py) rotates the
bearing face/axis about the modeled bend center, keeping the motor nominal.
At ±1°, the bearing shaft line differs in height by up to 0.353 mm at the rear
of the 25 mm coupling, and slopes 0.436 mm over its length. These are geometric
line offsets, not a coupling stress calculation or a full tolerance envelope.
Bend location, stock mount heights, sheet flatness/thickness and hole/countersink
errors would also need allocation. See [numeric results](output/bend_alignment_audit.json).

The [exact goBILDA 4002 coupling page](https://www.gobilda.com/4002-series-flexible-clamping-shaft-coupler-6mm-round-bore-to-6mm-round-bore/)
does not state numerical angular/parallel misalignment limits. Its description
as flexible does not establish acceptance of the unadjusted installation. The countersunk
cartridge screws self-center; the round floor holes allow no controlled motor
height or pitch adjustment. Slots in the floor alone would not solve that.

Nominal clearance, static load, export and bend-tool checks remain valid within
their documented scope. They did not include this alignment stack. A perfect
CAD assembly is not evidence that production parts will align within a coupling's
allowable error. This audit also does not prove the coupling must fail.

## Assembly alignment

The user accepts fitting this one-off assembly rather than restoring the
separate floor clamp. Keep Rev T geometry and its smaller parts list. The
4.7498 mm 5052 flange will require suitable support and leverage; this is a
small bench correction, not a promise of easy bare-hand bending. Do not use
the motor, bearing cartridge, shaft or coupling as the bending lever.

1. Dry-fit the purchased bearing and motor mounts. Leave coupling clamps
   loose and keep the tire disengaged. Check the uncoupled wheel shaft turns
   freely and that both shafts enter the loose coupling without being forced
   sideways or pulled together by its screws.
2. If the face angle needs correction, mark the required direction, remove
   the cartridge and other hardware exposed to bending loads, and support the
   base in a vise with suitable jaw protection. Apply a small controlled cold
   correction at the existing bend, preserving its radius. Avoid repeated
   back-and-forth corrections. Refit and check; reject a cracked/distorted part.
3. Bending corrects angle; it does not independently correct every possible
   height/position error. Use the available mount clearance for lateral
   alignment. A remaining height error may need metal shimming and a renewed
   screw-engagement/clearance check. Do not force the shafts to compensate.
4. Retain the specified shaft insertions, end gap and 0.10–0.30 mm cold axle
   endplay. Tighten the mounting screws, recheck alignment, then clamp the
   coupling. Motor gearbox resistance is not bearing binding; establish the
   uncoupled baseline rather than expecting the coupled drive to freewheel.
5. With tire disengaged, briefly power both directions and check for new
   binding, wobble or periodic tight spots. Then check under contact load and
   warm operation as already required by the assembly/commissioning guide.

This is an accepted manual-fit approach, not newly proven production tolerance,
coupling capability or physical validation. No geometry/BOM change is necessary
for accepting this approach. Supplier bend sequencing/countersink acceptance,
physical fit and the existing thermal/traction qualifications remain open.
