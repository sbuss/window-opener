# Rev T1 assembly and fabrication

T1 preserves T and S2. Use all T1 metal/printed files together. The stock
bearing now bolts to the base floor;the new front bend/countersinks are gone.
There are four custom sheet parts and two light-colored ASA covers.

## Hardware

- Eight M4×20 DIN912 socket screws:two motor,two front jaw,two shell,two lid.
- Two M4×14 DIN912 socket screws:stock bearing floor clamp only.
- Four M4×20 DIN7991 countersunk screws:stock rear hinge only.
- One M5×70 full-thread spring draw-bolt and four OEM6-32×1¼ wheel screws.
- Twelve identical M4 DIN934 nuts;two identical M5 all-metal locking nuts.
- Six identical M4 DIN9021 washers,4.3ID×12OD×1mm:two motor,two bearing,
  two shell. Four identical M5 DIN9021 washers,5.3ID×15OD×1.2mm.

M4 remains the common assembly thread;the two14mm screws avoid bottoming in
the stock bearing clamp. Factory hub/coupling/clamp screws and U-bolt nuts
remain included hardware. No additional support spacers are placed under
bearing screw heads to force use of20mm screws.

## Base and drivetrain

S01 is0.187-inch5052-H32,4.7498mm,inside radius6.35mm,K.43,four90°bends.
It has no bearing flange,countersinks,precision seats or tapped holes.
The floor and side rails end atZ=-18 behind the tire. Supplier bend sequencing
and tool access still require acceptance before ordering.

Fit the goBILDA1614-0016-0006 dual-bearing cartridge in the purchased
1400-0032-0032 clamp. Use two purchased3mm spacers under its feet at
X=±16,Z=-29.7. Two M4×14 screws and1mm washers enter from under the metal
floor. Nominal thread insertion5.2502mm;receipt budget4.7232–5.7772mm.
Require at least6.5mm usable thread with no bottoming;inspect actual parts.

The motor clamp uses its two10mm spacers atX=±16,Z=-85.85,M4×20 screws and
1mm washers. Nominal insertion4.2502mm;receipt budget3.7232–4.7772mm,with
at least7.1mm usable thread. Neither mount attaches to the plastic cover.
Both seat on the same flat floor. Bearing center24+3mm and motor center17+10mm
both place the nominal shaft axis27mm above that floor. Verify real mounting
feet seat flat and both shafts enter the loose coupling without lateral force.
Cut-hole clearance permits modest in-plane positioning. Any purchased height
variation needs a metal shim and renewed screw/cover clearance check;do not
force alignment through the shafts. No bearing alignment depends on bending
the front wall because there is no front wall in T1.

Motor/coupling return2mm forward from T. Use the stock4mm rear axle spacer,
not T's6mm version. Stock60mm D axle remains. Nominal coupling insertions:
12.5mm motor,11mm axle;shaft-end gap1.5mm. Rear spacer ends0.15mm before the
rear inner race;retain0.10–0.30mm cold axle freedom and check warm running.
Clamp cartridge housing only;do not preload both rotating inner races.
No bearing adhesive. Factory clamp/screw grip and torque transmission need
bench checks before tire contact. Test the uncoupled axle,then briefly power
both directions with tire disengaged before testing traction under load.
The floor clamp transfers wheel radial load and rocking moment to the metal
base;the motor's output bearing is not used as the wheel support.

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
hinge,stock floor bearing clamp and revised rear axis. Do not reuse old
50mm-hinge hole coordinates. Dry-assemble actual purchased interfaces first.

The inherited150°F/65.6°C target remains a design target. ASA dimensions,
coil-stop length and metal screw stacks have analytical checks. Motor/tire,
bearing grease,hinge grip,thermal life and real moving mass/duty remain
physical qualifications. Use [attended manual M1 controls](../../controls/manual-m1/README.md);
there is no automatic jam/thermal cutoff in that stage. No physical test or
supplier manufacturing acceptance is asserted by this CAD revision.
