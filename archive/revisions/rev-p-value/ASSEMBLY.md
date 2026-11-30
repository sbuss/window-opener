# Rev P3 — retained prototype assembly instructions

**HOLD:** the supplier audit found unresolved stock-clamp selection, pivot retention and bearing screw depth. Instructions below describe the existing prototype, not an approved installation. Correct those interfaces first; do not purchase the discontinued CADDY clamp solely to resolve missing design documentation.

Use the native model or interactive cutaway alongside these instructions. Dimensions are millimeters unless stated. Keep motor power disconnected while fitting the mechanism or springs. The release stop protects spring travel; it is not a window end limit.

## First purchase / fit gate

The housing-clamp CAD is a schematic envelope. P2 closes an erroneous gap between the band and the mounting-nut envelope; it does not establish the real nut dimensions or require you to weld anything. Use the factory-assembled stock part and verify the dimensions below.

1. Fit the two CADDY454005 lined clamps around the measured27.375mm housing. Verify they clear the existing swivel hardware throughout the real stroke. Their closure screws are supplied with the clamps. The catalog pipe-suspension rating is not a torsional-grip rating.
2. Measure from housing center to the threaded-boss seating face. Both must match the CAD35mm nominal offset for this package; also verify clamp axial width and side-screw envelope. Verify the female thread is3/8-16 and measure usable depth. With3.175mm plate, a5/8in mounting bolt projects12.7mm beyond the plate. It must engage adequately without bottoming. If these do not match, revise the model and regenerate the plates before ordering them.
3. Use P09 to test the bolt clearance, actual sheet/tab and plain-nut fits. Finish the7.8mm coupon pilot to8H7 and press the QFM-0608-03 bushing. Verify a6mm shoulder screw runs freely. The bushing3mm length includes its1mm flange, leaving2mm cylindrical engagement.
4. Calibrate the purchased extension springs before ordering the whole plate set; see below. This revision eliminates the telescoping spring mandrels.

## Flat structure and drivetrain

Deburr all cut edges and finish the four pivot pilots. Match P02/P04 pairs; keep axes square and aligned. Assemble loosely before final tightening. Plain M4 hex nuts slide into cross-pockets in the open T slots. The bolt enters from the adjacent panel; tighten only after the tabs are fully seated. Metal threads with appropriate removable threadlocker retain the joints; no adhesive holds the structure.

- Fixed backbone P01: two clamps at z−145 and−40. Fixed ears P02 at z−166 and−54. Four M4x20 screws with9mm OD washers and plain M4 nuts.
- Moving cradle P03: moving ribs P04 at z−160 and−48. Four M4x25 screws with12mm OD washers and plain M4 nuts.
- Motor clamp at z−88: mounting feet point DOWN and seat on two10mm stock spacers; use two M4x18 screws (nominal4.825mm engagement). The clamp bore is24mm above its feet. Do not invert the clamp: the earlier model incorrectly put the feet on top. Bearing posts at z−24,+24: four3mm stock spacers and four M4x12 screws. Receiving threaded holes are stock parts; check screws do not bottom before clamping.
- Retain the100mm6mm D-shaft,6-to-6 coupling, two6mm shaft collars, HD Nub,2in black60A Stealth tire and wheel's6-32x1-1/4 screws. One2mm6-ID spacer separates the wheel hub from the bearing inner race as modeled. Align the motor and bearing axes before tightening the coupling.

## Pivots and springs

The20mm shoulder screws replace the40mm screws. At each pivot, from head toward thread: fixed bushing flange; fixed ear;2.825mm nominal gap; moving rib; moving bushing flange; one8mm spacer; one0.5mm shim; M5 end washer and M5 nyloc. The nominal axial freedom is0.325mm. Align both pivots and adjust purchased shims for real tolerances; tightening the nut must not clamp the moving ribs. P3 audit:6mm thread minus1mm washer minus5mm nut leaves no nominal protrusion; this retention stack must be revised or documented before release. Four8H7 bushing seats are retained: removing their controlled fit was not a worthwhile saving.

Two ServoCity2915-0001-0002 extension springs run along the LEFT side of the carriage, clear of the shaft. The fixed eye is at local(x,y)=(-26,-47); the moving eye has a vertical slot atx=-26,y=-107…-95. Model nominaly=-102 gives55mm eye separation. The rear spring is behind the rear ear atz=-171.5; the front spring is ahead of its ear atz=-34.325. Different pin spacer lengths put them in available space. These are stock8mm-OD,48–80mm eye-center springs with M4-compatible eyes; do not cut or bend them.

**Eye-pin stack, rear:** heads face forward. Rear fixed pin is M4x20: plate, plain M4 clamp nut, inner washer, free spring eye, outer washer and threadlocked plain M4 retainer. Rear moving pin is M4x25: plate, plain clamp nut,6mm stock spacer, inner washer, eye, outer washer and retainer. The6mm spacer aligns the eye planes. Keep the eye clear of the nut/spacer faces.

**Eye-pin stack, front:** heads face rearward. Fixed pin is M4x30: plate,11mm spacer, plain clamp nut, inner washer, free eye, outer washer and threadlocked retainer. Moving pin is M4x20: plate,5mm spacer, plain clamp nut, inner washer, free eye, outer washer and retainer. Both front eyes align19.675mm forward of the fixed-ear rear face. All spring pins are steel class10.9 or12.9, not an unspecified soft stainless substitute. The conservative pin stress calculation ignores spacer support.

The inner nuts lock each pin rigidly to its plate/spacer. Outer nuts retain the eye without pinching it. CAD gives2.6mm between washer faces for1.2mm wire; real0.8mm washers increase the gap. Set roughly0.5–1mm total axial eye freedom, verify rotation throughout release and use removable threadlocker on the OUTER nut. Do not torque the outer nut onto the eye. Keep lubricant/threadlocker away from rubber and polymer bearings. Inspect exposed spring steel for corrosion or damaged hooks.

**Set preload by force, not the picture.** Target19.47N per spring at engagement, giving1.7136Nm combined about the pivots. The catalog does not publish initial tension or a rate. Off the mechanism, safely suspend about2L of water from one spring over a low tray; water alone is19.61N, plus the container. Measure eye-center distance. This is an approximate setup method suitable to the user's estimated5lbf operating load, not a force certification. Alternatively use a calibrated test weight. Repeat for the second spring. The target length must lie inside48–60mm; if either spring cannot produce roughly19.5N there, do not stretch or cut it to fit—its actual curve fails this selection and requires revision. No scale is needed for the water method.

With the roller engaged and power disconnected, set each moving eye so its installed length matches its own calibration, then lock its inner nut. The slots permit independent adjustment. At nominal55mm engagement, modeled release to8.83° grows length to about61.7mm, below the80mm catalog limit. Full adjustment/release extrema are in the validation report. Verify actual stop contact, eye freedom, traction and no cable snag before power. This sets a starting preload; the5lbf load, friction and old housing/clamp condition still need commissioning.

The release stops each use an M4x16 button-head screw through P02,8mm-long4-ID/6-OD sleeve and plain M4 nut. The sleeve runs in the P04 arcuate slot. Nominal slot center travel is8deg; diametral clearance permits roughly0.8deg additional movement at each end before actual contact. Stop nuts must clear the moving ribs. Do not use spring coil bind as a stop. No hold-open latch is provided: with power off, support the carriage while manually releasing the roller.

## Enclosure

Fit P06 rear and P07 front tabs into the two P05 skins. Install four M4x20 end screws and four M4x16 side screws into captured nuts in the cradle. Fit P08 nose roof with two M4x16 screws into captured nuts in the front panel. All cover fasteners use plain M4 nuts. The remaining gap around the fixed backbone permits relative cradle motion; do not seal it with anything that obstructs movement.

The rear has a12.5mm cable entry for the selected M12x1.5 LAPP gland. Use the15mm-thread gland with its separate5mm-thick locknut;3.175mm sheet leaves6.825mm of thread beyond nut. Its3.5–7mm grip range covers the selected cable's4.42mm maximum OD. Detailed gland body and cable sweep are not modeled. Route a service loop for both housing swivel and release, clear of the screw, tire and springs. Keep motor encoder leads insulated if unused. Controller PCB mounts and switch holes are drilled in the separate stock box after a dry component layout.

## Commissioning and limits

Remove the rope if desired. Clean only the pulley contact rims; keep grease on the drive mechanism away from the rubber tire. Center the25.4mm tire over the22.225mm overall pulley width and check rim runout. It rides on two narrow rim contacts; the friction coefficient and wear have not been measured. Turn the mechanism manually through its full actual travel and check structural/cable clearance before motor testing.

Bench-test reversing and the two COM/NC limit loops using the [control specification](../../controls/CONTROL_SPEC.md). Each limit must disable only its approach direction and allow retreat. Final limit brackets/flags (E20) cannot be located from an assumed turn count: set them from actual output/window travel, before mechanical hard stops. Do not use roller turn count as the only endpoint detector because the friction drive can slip.

The described manual circuit has no latched jam cutoff or timeout. A stock2A driver limit and2A fuse do not protect the1.6A-stall motor. Resolve protection before powered installation; any controlled bench test needs deliberate current limiting and immediate power isolation. Record current in both directions, traction/slip, mounting movement and temperature. Stop if the clamps rotate or the old mechanism binds. At the assumed5lbf pull, the attachment must react roughly1.4Nm of torque about the housing. The shell and motor bearing ratings do not prove the old housing or clamp grip.

Automatic temperature control requires the separate specified current monitor, timeout/fault firmware and calibrated end limits. The existing Home Assistant template uses75F open /70F close, but firmware is not implemented and this package is not ready for unattended operation.
