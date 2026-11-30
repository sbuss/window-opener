# T14 ASA box variant — builder brief

The user requests a separate working printed-ASA variant, including covers and
custom attachment pieces. Preserve the T9 metal design, fit-print package and
T13 limit-switch design. Stock motor, tire, axle, coupler, bearings, bought motor
and bearing clamps, hinge, spring, U-bolt, conduit fitting and metal fasteners
remain stock. “Entirely ASA” applies to custom fabricated parts, not these
purchased working components or ordinary load-spreading washers.

Use the latest T13 native assembly as the inherited component reference. Keep
motor/bearing axes, tire contact, hinge axis, spring length/preload, drawbolt axis,
Hall sensing position and switch positions unchanged. Existing measurements
apply:126mm pulley OD,23.62mm overall width,9.93mm groove;21.5mm cross-rod;
27mm rear mounting tube; C-yoke16.51mm wide,4.48mm thick,5.34mm insertion gap,
28mm flat length;front station25mm behind tube-side lip. Do not treat inherited
roof clearance or endpoint angles as newly measured.

Construction chosen by the designer:
- Main ASA tray:10mm floor,7mm walls,rounded outside corners,90mm width,
  rear datumZ=-180.5,frontZ=-16,inside floorY=-115.05. A thick back wall and
  reinforced hinge pad replace the bent rear mounting flange.
- Screw-on structural roof:12mm nominal plate,Y=-58..-46,with a full-width downward
  spring-bearing bridge to retain the existing spring length21mm;the18OD top washer raises the seat0.4mm toY=-62.2338. The roof carries the
  spring across the whole box to both side walls, using six M4 fasteners into
  accessible captive nuts. No snap joint carries spring load.
- Wheel left exposed,as requested November4. No separate nose guard,lower wheel
  floor,guard attachment tabs or guard hardware. The tray ends atZ=-16,behind
  the wheel. Its two former guard-mounting holes are filled.
- Rear ASA hanger:12mm saddle plate with27.4mm concave seat and thick gusseted hinge web,using the
  existing stock U-bolt. Longer/relocated stock fasteners as necessary.
- Front ASA jaw:12mm load plate with two stock WDS611-2005 steel swing bolts
 atX=±14. Their5mm closed eyes carry a stock5mm×35mm shoulder pin atY=-24.35,
 Z=-45.31,across the measured5.34mm gap. M5stems,plain nuts and15ODwashers
 transfer load into the plate;M4plain nut retains the pin. No printed pin eyes.
 Neck and stem holes have running clearance. Blind roof pockets clear the nuts
 and tips. An8mm front underside rib restores roof strength;9.6Rrelief clears
 the spring washer. Exact part dimensions and assembly are in CROSSPIN_CLAMP.md.
- The Hall bracket has a separate M4x30/captive-nut boss atX=-30,Z=-32;keep the
 sensor pocket and magnets fixed. Details and load path are in CROSSPIN_CLAMP.md.
- Retain T13's two ASA switch collar halves and eight magnetic capsule prints.

All print masters fit a200x200mm bed including5mm brim. Prefer flat primary
load planes,continuous walls and captive steel nuts;avoid printed structural
threads. Determine specific orientations from layer direction and support access.
All screws and purchased-part lengths/engagements must be modeled,not schematic.
No electronics relocation; controller remains at the shaded wall station.

Validate native/STEP/STL identity,closed meshes,bed dimensions,assembly contacts,
fastener lengths and paths,motor/bearing datum alignment,nominal joint gaps,
clearances against inherited mechanism at sampled linkage/release poses and the
full pulley-magnet rotation envelope. Distinguish intended contact from clashes.
Perform an explicit conservative load/stiffness screen using spring155N nominal,
209N maximum and load sensitivities. Hot ASA strength/creep values cannot be
inferred from HDT:label assumed design reductions and require bench/hot-cycle
commissioning. The result is a working-prototype design,not a physically proven
or lifetime-qualified appliance.

Deliver native CAD,assembly STEP,individual oriented STL/STEP,one printer ZIP,
print/assembly instructions,hardware delta,BOM,load calculations,verification
reports,single-model interactive cutaway/assembled viewer and static image.
Update VERSION_HISTORY and locally commit source plus matching outputs on a
codex branch. No supplier upload,purchase or remote push.

Routine dimensions,fastener selection,local ribs,fillets,joint clearances and
print orientations are explicitly left to the builder. Resolve them by fit checks
without a further user approval loop. Real site measurements remain identified.

Implementation refinements: roof fasteners use M4x25 with captive nuts and
12OD steel spreaders; front roof row is atX=+-35,Z=-82; minimum checked motor/roof gap1.08mm.
Bearing M4x20 screws use three1mm washers to retain4mm thread insertion.
These are designer choices made through the interface/load checks.

The final18OD spring washer is1.6mm thick;the spring seat is raised0.4mm.
The current roof/plate load screen integrates actual CAD net sections,including
slot,stem/neck holes,washer/nut recesses and roof reinforcement. At209N,the roof
central-load bound is5.02MPa;actual eccentric-load stress3.80MPa and deflection
0.143mm. The jaw combined scalar screen is3.73MPa. The stock pin uses a33mm
outside-face support bound and4.928mm minimum shoulder diameter. Independent
review resolved the weaker initial roof pocket and wider-eye pin alternatives.
