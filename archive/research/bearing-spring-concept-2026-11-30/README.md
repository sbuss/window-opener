# Bearing-mounted spring-anchor illustration

An assembly sketch responding to the user's request to see how the concept
could connect. This is not a released revision, manufacturing drawing, stock
shopping selection, strength approval or printer package.

The silver outer clamp is the actual unmodified supplier CAD for goBILDA
1401-0043-0032. It is reoriented to put two threaded holes upward and two
downward. The existing 1614 dual-bearing cartridge, 6 mm shaft, friction wheel,
upper yoke clamp and compression spring retain their saved mesh geometry.
The existing yoke itself, motor, housing walls and floor fasteners are omitted
for clarity. The blue slab illustrates the floor attachment, rather than
replacing the current chassis. Lower spacers are 5.5 mm to retain axle height.

Gold is a proposed 44 × 22.7 × 3 mm metal adapter plate. Two M4 mounting screws
line up with stock clamp holes at X=±16 mm, Z=-29.7 mm. Its offset third hole
takes the centered M3 spring tie at X=0, Z=-16.31 mm; washer and nut go below.
The tie extension illustrates the extra length needed for the lower seat.
No off-the-shelf plate has yet been matched to this hole pattern. Final
fastener lengths, preload, anti-slip/strength, tire clearance, tolerance,
lid service and full motion checks are outstanding. The low front plate edge
and washer are deliberately listed as clearance concerns, not signed off.

The assembled view shows the resulting connection. In the exploded view the
plate and its two mounting screws are raised solely to show the holes; the
upper spring/yoke assembly is omitted. These offsets are not operating motion.

`build_concept.py` runs with FreeCAD's Python, reads supplier CAD and saved
meshes, and checks mounting-core alignment and the nominal plate/clamp seat.
It guards native/STEP/model-data/print hashes. `render_concept.py` uses the
project's depth-tested rasterizer with the standard NumPy/Pillow runtime.
Source and final review images are versioned separately from the released
T16.1 assembly. The current hosted model and printer ZIP were not changed.
