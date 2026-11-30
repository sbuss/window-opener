# T15 print and mount cleanup

Replace the bulky printed front jaw with a 50.8 x 53.975 x 3.175 mm steel
plate, with its top at the existing yoke contact datum. Retain both stock
eyes and the shoulder pin. Use stock 8 mm metal spacers under the plate;
no printed bosses or printed pin supports. Stock bar is cut to length and
drilled, not a finished bolt-on part. The drawbolt slot preserves adjustment.

Replace the printed rear saddle/gussets with stock 38.1 x 38.1 x 3.175 mm
steel angle, 50.8 mm long, carrying the existing U-bolt and purchased hinge.
The fixed hinge leaf becomes square to the angle; the hinge axis and moving
leaf remain at their previous positions. Drill four ordinary clearance holes
and trim 4.47 mm from the free vertical edge to clear the hinge knuckle.
Provide full-scale drilling templates. No precision machining or bending.

User's later correction supersedes the separate holder: remove pickup 06 and
its fasteners entirely. Mount the Hall sensor on an integral front edge pad
at X0,Y-50.7 on the structural housing roof, directly alongside the magnet path.
The existing eight magnets are bare and bond directly to the pulley, with no
printed capsules. Their modeled axial bond gap is0.2 mm; the sensor's nominal
case gap is3.3 mm. Check release-induced misalignment and physical pulse pickup.

Audit every remaining print for bed contact, unsupported islands, overhangs,
bridge spans, support escape and hardware access. Correct print orientation
or geometry where needed; do not merely prescribe supports inside cavities.
Preserve 200 x 200 mm bed allowance and the user-requested minimal handoff.
Keep the T14 native model and manufacturing exports unchanged. A geometric
audit is not a slicer or hot-load qualification; state those limits explicitly.

Alternatives considered: keep thick ASA clamps (continues bulk and support
problems); buy exact predrilled hardware (current hinge/yoke spacings do not
match generic hole grids); ordinary drilled stock sections (selected as the
compact route consistent with the user's request). User subsequently authorized a separate stock steel spring crossbar and3mm
cosmetic lid. The latest correction removes all lid screws,metal cover sleeves
and rear nubs. Front/rear grooves retain a panel that slides along X. Its
trailing-edge spring slot opens fully,allowing sideways removal with the spring
installed. The Hall sensor moves to the fixed front channel so wires cannot
tether the lid. Two internal M4x20 screws retain only the steel bridge;their
heads stay below the panel and captive nuts sit lower in thicker post ceilings.

Thermal fit is checked using an explicit120µm/m/K CTE design assumption and a
50K differential between lid and frame,plus0.4mm combined print error. The
147.5mm panel has1.6mm total end clearance. A3.5mm groove fits its3mm thickness.
The opposite side is open,so across-width growth is unconstrained. Clearances
screen dimensional fit,not warping or creep life. The filament is unspecified;
the [Bambu ASA TDS](https://store.bblcdn.com/s6/default/475e2664ff4d428fad1ffd93677c3b20/Bambu_ASA_Technical_Data_Sheet.pdf)
lists heat-deflection properties and print-dependent limitations but no CLTE;
the expansion coefficient here is an assumption,not a supplier guarantee.

CAD verification checks installed collisions,channel lip/air geometry,heated
panel clearance and every1mm of90mm withdrawal travel. It includes the fixed
sensor,wiring,drawbolt and retained hardware. Existing motion/load/export/support
checks also run on the final native model. Actual slicer preview,trial-fit,
physical side access and warm loaded commissioning remain required.
