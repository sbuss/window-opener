# R1 external rear hanger and compression draw-bolt

Implement the user's approved simplification without another approval stop.
Q17 and the Q18 feasibility assessment remain unchanged in their original
paths and Git milestones. This revision is a dimensional prototype, not a
physically proven or supplier-approved installation.

The rear suspension uses one purchased GN237-AL-50-50-A-EL hinge with6mm
aluminum leaves and a stainless pin. The thinner GN136 study is rejected.
Its fixed leaf bolts to a single bent0.125inch304 stainless plate clamped to
the bare tube with a purchased N222-422 U-bolt. Its moving leaf bolts directly
to the enclosure's rear wall. It is the retained broad hook in practical
stock hardware: no machined internal pivot ears, drops, shoulder pins, shims
or arc stops. The external axis lies above/behind the cover edge.

The front attachment captures only the bottom leg of the existing vertical
C-yoke between two0.125inch6061 flat plates. An M5x70 fully threaded screw
hangs from the lower plate. One purchased compression spring pushes up on a
cover beside its left rim;two local rim screws carry that load. The screw's
lower washer/nut compresses it. There is no internal spring ledge or undercut.
A20mm stock sleeve inside the coil limits release before excessive spring
compression. This needs no bent spring hook,contoured seat or internal clevis.

Keep the drivetrain and stock floor-mounted motor/bearing mounts. Keep the
single conduit and shaded wall controller. Model existing C-yoke,bolts,
swivel pad,carrier,crank and glazing. Check all new solids and motion using
the new transverse axis,not Q17's old longitudinal release animation.

Implementation and evidence:

- [x] New native FreeCAD,assemblySTEP,meshes,three machined and three sheet
  parts,flatDXFs and bending specification with matching manifest.
- [x] Purchased-product interfaces and linked BOM,assembly/access sequence.
- [x] Static reaction/section/tolerance/heat sensitivity calculations and
  sampled exact-solid motion/site checks;separate demands from capacities.
- [x] Updated required export checker,roundtrip verification,old/new
  interactive comparison and inspected render.
- [x] Version history and coherent local commit;no order,upload or push.

Final rear sheet width is66mm. The first56mm strip failed the stipulated
200MPa K2 gross torsion comparison;the same sheet widened to66mm gives
194.49MPa. This is a static screening comparison,not a certified material
allowable or fatigue qualification. See output/load_checks.json.

Unknown physical inputs remain explicit:photo-derived structure stations,
C-yoke strip thickness/condition,actual clamp grip,actual tire compression,
hot spring force,motor/bearing thermal data,travel and endpoint mounting.
No digitization of those values will be called a physical measurement.
