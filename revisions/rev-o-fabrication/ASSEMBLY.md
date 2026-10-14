# Rev O — prototype assembly and fit checks

Use the native model or interactive cutaway alongside these instructions. Dimensions are millimeters unless stated. Keep motor power disconnected while fitting the mechanism or springs. The release stop protects spring travel; it is not a window end limit.

## First purchase / fit gate

1. Fit the two CADDY454005 lined clamps around the measured27.375mm housing. Verify they clear the existing swivel hardware throughout the real stroke. Their closure screws are supplied with the clamps. The catalog pipe-suspension rating is not a torsional-grip rating.
2. Measure from housing center to the threaded-boss seating face. Both must match the CAD35mm nominal offset for this package; also verify clamp axial width and side-screw envelope. Verify the female thread is3/8-16 and measure usable depth. With3.175mm plate, a5/8in mounting bolt projects12.7mm beyond the plate. It must engage adequately without bottoming. If these do not match, revise the model and regenerate the plates before ordering them.
3. Use O09 to test the bolt clearance, actual sheet/tab and plain-nut fits. Finish the7.8mm coupon pilot to8H7 and press the QFM-0608-03 bushing. Verify a6mm shoulder screw runs freely. The bushing3mm length includes its1mm flange, leaving2mm cylindrical engagement.
4. Dry-fit purchased spacer pairs:8mm-ID outer sleeves over8mm-OD inner spacers. Verify slip fit, actual length stack and no interference with the spring bore. Do not rely on nominal dimensions for a press or sliding fit.

## Flat structure and drivetrain

Deburr all cut edges and finish the four pivot pilots. Match O02/O04 pairs; keep axes square and aligned. Assemble loosely before final tightening. Plain M4 hex nuts slide into cross-pockets in the open T slots. The bolt enters from the adjacent panel; tighten only after the tabs are fully seated. Metal threads with appropriate removable threadlocker retain the joints; no adhesive holds the structure.

- Fixed backbone O01: two clamps at z−145 and−40. Fixed ears O02 at z−166 and−54. Four M4x20 screws with9mm OD washers and plain M4 nuts.
- Moving cradle O03: moving ribs O04 at z−160 and−48. Four M4x25 screws with12mm OD washers and plain M4 nuts.
- Motor clamp at z−88: two10mm stock spacers and two M4x18 screws. Bearing posts at z−24,+24: four3mm stock spacers and four M4x12 screws. Receiving threaded holes are stock parts; check screws do not bottom before clamping.
- Retain the100mm6mm D-shaft,6-to-6 coupling, two6mm shaft collars, HD Nub,2in black60A Stealth tire and wheel's6-32x1-1/4 screws. One2mm6-ID spacer separates the wheel hub from the bearing inner race as modeled. Align the motor and bearing axes before tightening the coupling.

## Pivots and springs

Two identical stations use the same right-hand Lee LTR078N01S spring orientation. The40mm shoulder runs along+Z; head is to the rear. Do not mirror one spring or buy a left-hand substitute.

At each station, proceeding from shoulder head toward its M5 thread:

1. Rear18mm inner spacer stack:8+8+2mm, all6mm ID /8mm OD. Outside it are three6mm-long8-ID /10-OD sleeves forming an18mm spring mandrel.
2. Fixed bushing flange at the rear face of O02; its2mm body enters the reamed ear. The spring surrounds the rear mandrel.
3. O02 thickness3.175mm; nominal clear space2.825mm to O04; O04 thickness3.175mm. The moving bushing flange faces forward.
4. Forward spacer stack8+2+0.5mm; the0.5 shim is9mm OD. Nominal stack leaves0.325mm axial freedom relative to the40mm shoulder. Verify this with real tolerances. Both hinges must turn freely without perceptible rocking; adjust purchased shims as needed without preloading the moving rib.
5. M5 washer1mm and standard5mm-high M5 nyloc on the6mm threaded end. The shoulder, not the moving assembly, sets the tightened length. Check positive nylon engagement. If stock tolerances prevent this, change the stack/retainer specification before operating.

Each spring's fixed and moving legs bear on separate6mm OD x18mm stock sleeves. Each sleeve is retained by one M4x25 button-head screw and plain nut. Screw head is on the forward face of its plate; sleeve and nut are behind the plate. Verify full nut engagement. The fixed pin can move in the O02 adjustment arc; the moving pin sits in its O04 round hole.

**Preload:** measure the free leg angle of each purchased spring. Wind in the direction that tightens/reduces coil diameter, to70deg from its actual free position. Use the fixed-pin arc to accommodate the catalog90±10deg free-angle variation. Hold the carriage in an assembly fixture while engaging the legs; then tighten the fixed pin. Do not force the legs into nominal drawing positions if that would exceed intended winding. Do not cut or bend the stock legs. The rated spring limit is90deg; intended release adds8deg. Verify both legs stay supported and the coil remains free of its mandrel throughout movement.

The release stops each use an M4x16 button-head screw through O02,8mm-long4-ID/6-OD sleeve and plain M4 nut. The sleeve runs in the O04 arcuate slot. Nominal slot center travel is8deg; diametral clearance permits roughly0.8deg additional movement at each end before actual contact. Stop nuts must clear the moving ribs. Do not use spring coil bind as a stop. No hold-open latch is provided: with power off, support the carriage while manually releasing the roller.

## Enclosure

Fit O06 rear and O07 front tabs into the two O05 skins. Install four M4x20 end screws and four M4x16 side screws into captured nuts in the cradle. Fit O08 nose roof with two M4x16 screws into captured nuts in the front panel. All cover fasteners use plain M4 nuts. The remaining gap around the fixed backbone permits relative cradle motion; do not seal it with anything that obstructs movement.

The rear has a12.5mm cable entry for the selected M12x1.5 LAPP gland. Use the15mm-thread gland with its separate5mm-thick locknut;3.175mm sheet leaves6.825mm of thread beyond nut. Its3.5–7mm grip range covers the selected cable's4.42mm maximum OD. Detailed gland body and cable sweep are not modeled. Route a service loop for both housing swivel and release, clear of the screw, tire and spring legs. Keep motor encoder leads insulated if unused. Controller PCB mounts and switch holes are drilled in the separate stock box after a dry component layout.

## Commissioning and limits

Remove the rope if desired. Clean only the pulley contact rims; keep grease on the drive mechanism away from the rubber tire. Center the25.4mm tire over the22.225mm overall pulley width and check rim runout. It rides on two narrow rim contacts; the friction coefficient and wear have not been measured. Turn the mechanism manually through its full actual travel and check structural/cable clearance before motor testing.

Bench-test reversing and the two COM/NC limit loops using the [control specification](../../controls/CONTROL_SPEC.md). Each limit must disable only its approach direction and allow retreat. Final limit brackets/flags (E20) cannot be located from an assumed turn count: set them from actual output/window travel, before mechanical hard stops. Do not use roller turn count as the only endpoint detector because the friction drive can slip.

For supervised hold-to-run testing, use the fused12V supply and accessible master disconnect. Record current in both directions, traction/slip, mounting movement and temperature. Stop if the clamps rotate or the old mechanism binds. At the assumed5lbf pull, the attachment must react roughly1.4Nm of torque about the housing. The shell and motor bearing ratings do not prove the old housing or clamp grip.

Automatic temperature control requires the separate specified current monitor, timeout/fault firmware and calibrated end limits. The existing Home Assistant template uses75F open /70F close, but firmware is not implemented and this package is not ready for unattended operation.
