# Rev T assembly and fabrication

**Assembly fitting required:** retain the integral bearing flange; the user accepts a small manual bend correction if needed. [Alignment and fitting procedure](BEND_ALIGNMENT_AUDIT.md). Supplier preflight remains required.

T preserves S2. Four custom sheet parts and two light-colored ASA prints
remain. Use the files in this revision together,not mixed S2/T parts.

## What changed

The stock dual-bearing cartridge now bolts directly to an integral front
flange. Its separate floor clamp,two3mm spacers and floor screws are removed.
The base floor ends behind the wheel instead of extending beneath it.
S01 gains one90°bend and two ordinary90°countersinks;there are no precision
bearing seats or tapped holes. The smaller stock30×30 GN237 hinge replaces
50×50;its axis is4mm lower and0.2mm rearward. Both matching hole patterns and
the bent hanger end changed. The ASA lid now uses two diagonal fasteners.

## Standard hardware

- Eight **M4×20 DIN912 socket screws**:two motor,two front jaw,two shell,two lid.
- Six **M4×20 DIN7991 countersunk screws**:four stock hinge,two bearing flange.
- One **M5×70 fully threaded hex bolt**:spring adjuster.
- Four **6-32×1¼ wheel screws**:retained OEM interface exception.
- Twelve identical **M4 DIN934 nuts**;two identical **M5 DIN980 all-metal
  locking nuts**. No separate thin-jam or M3 captive-nut purchases.
- Four identical **M4 4.3×12×1mm washers**;four identical **M5 5.3×15×1.2mm
  washers**. Shaft spacers are separate6mm-bore drivetrain parts.

Factory-included clamp/set screws and1/4-20 U-bolt nuts are retained. This is
two main metric thread/length sizes with a countersunk head variant and one
explicit wheel exception;it is not literally two screw SKUs.

## Base and drivetrain

S01 is0.187-inch5052-H32,4.7498mm,inside radius6.35mm,K.43,five90°bends.
Countersink the two diagonal bearing holes from the motor-facing side of
the front flange:8.2mm major diameter,90°,nominal1.7mm depth with4.8mm
clearance minor. Locations X=-8,Y=roller axis-8 and X=+8,Y=roller axis+8;
see STEP and manifest. The10mm central opening is shaft/spacer clearance,
not a bearing seat. Use the real DIN7991 screw heads to verify flush or
slightly recessed seating;do not substitute larger ISO10642 heads blindly.
No bearing screw head may stand proud into the coupling envelope.

SendCutSend offers countersinking in this5052 thickness and performs it
before bending. Check their countersink configuration and bend preview.
The front flange,side corners and spring return require supplier sequencing
approval;no quote or preflight acceptance has been obtained. Do not order
cut-only DXFs expecting them to include the countersinks or bending.

The cartridge stays on its existing axis/bearing stations. Its two opposite
factory M4 threaded face holes carry the flange screws. At nominal stacks,
DIN7991 screw heads sit0.1mm below the rear face and engage about15.35mm of
the16mm body. The approximately2mm gap to the wheel Nub provides additional
exit clearance. Inspect actual face threads,head seating,alignment and free
rotation;do not tighten a protruding screw into the wheel hub. Do not clamp
against the rotating inner races. The flange has no bearing press fit.

Motor and coupling move2mm toward the rear. Use the stock**6mm rear shaft
spacer** instead of4mm;front spacer remains2mm. Stock60mm D axle stays
unchanged. Motor insertion12.5mm,axle insertion9mm,shaft-end gap3.5mm.
The shaft reaches the coupling's clamping zone;actual torque grip remains a
bench check. Retain0.10–0.30mm cold shaft freedom and check free warm running.
Do not use bearing adhesive. Motor mounting uses10mm metal spacers,M4×20
and1mm washers,giving4.25mm nominal thread insertion. No M4×14 screws remain.

## Suspension and spring

Use the exact30×30 GN237-AL-30-30-A-EL stock hinge,18×18 mounting pattern,
3mm stainless pin and4mm leaf. CAD reconstructs its catalog envelope;casting
fillets/rivet details are simplified. Fixed leaf is tilted3°;normal hinge
opening177°. M4×20 countersunk screws and the same ordinary M4 nuts attach
both leaves. Check actual screw flushness,thread projection,tool access and
free movement before loading. The hinge's component radial/axial ratings
are not a published combined-wrench or hot-life rating for this installation.

The front jaws still capture only the old lower yoke leg. Put a15mm-OD M5
washer above and below the slotted front plate;one M5 all-metal nut locks
bolt position. The same nut type below the coil sets preload. Use the two
remaining15mm washers at the spring ends. Initial coil length22.5mm;retain
the20mm stock internal stop sleeve. Support/unload before adjustment.

S03/S04 retain the nominal S2 profiles,but their washer/nut stacks changed.
Real yoke thickness,gap,contact and load/grip checks are still required.

## ASA covers

Two diagonal M4×20 screws replace four M3 lid screws. Fit two ordinary M4
nuts into the enlarged inward-opening pockets before assembly. The lid
rests on the shell rim;use only light hand tightening. Captive bosses and
cover retention carry no motor,traction,spring or suspension loads.

The two shell attachments at Z=-120/-65 use M4 nuts as3.2mm metal limiters.
A second M4 nut retains each screw above the floor;the wide M4 washer
captures the2.5mm ASA web below the limiter. The9mm-wide slotted opening
clears the limiter nut. Tightening closes the metal stack,leaving nominal
0.7mm axial plastic allowance. Counterhold and use the selected low-strength
threadlocker on metal joints;keep it off ASA and the wheel. Verify no
plastic preload and no wire/drive contact with screw tips. No separate3mm
compression sleeve SKU is required.

Rear entry remains one metal-mounted16.5mm hole with27mm ASA clearance.
An obtainable compatible conduit/fitting/nut/seal system is still required
before freezing that hole. Retain a flexible service loop. The shell/lid
are dust/sun guards,not a certified sealed enclosure. Their lift-out/service
sequence and two-screw lid warping must be checked on the actual print.

## Checks before operation

Follow the [pre-order measurement worksheet](../rev-s2-rear-entry/PREORDER_MEASUREMENTS.md)
for existing tube/yoke/pulley/site measurements,substituting the new30mm
hinge,front bearing flange and revised rear axis. Do not reuse old
50mm-hinge hole coordinates. Dry-assemble actual purchased interfaces first.

The inherited150°F/65.6°C target remains a design target. ASA dimensions,
coil-stop length and metal screw stacks have analytical checks. Motor/tire,
bearing grease,hinge grip,thermal life and real moving mass/duty remain
physical qualifications. Use [attended manual M1 controls](../../controls/manual-m1/README.md);
there is no automatic jam/thermal cutoff in that stage. No physical test or
supplier manufacturing acceptance is asserted by this CAD revision.
