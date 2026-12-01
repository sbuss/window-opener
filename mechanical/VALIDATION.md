# T21 validation record

The current native revision is identified by output/build_report.json. The
compact chassis is 98 × 158 × 75.85 mm, with a matching 92 × 142 × 3 mm lid.
Three stock electronics boards occupy the side bay. Mounts follow the supplier
hole layouts, with one floating mount per board. The separate bulk capacitor
and custom PCB are absent. The two switch-collar prints, drivetrain and stock
load-bearing parts are retained.

Native/STEP/STL, contact, motion, wiring, USB, antenna, expansion-clearance and
complete lid-removal checks bind to the current CAD hash. The compact housing
audit also checks the retained floor net section and washer edge ligament.
Received parts, print shrinkage, wiring, radio and hot operation still need
physical testing.

The final independent review identified and closed calculation gaps:full stall traction rather than startup traction;vertical-axis yaw and floor-screw shear/bending;shorter heel/eccentric washer pressure;metal-eye deflection;actual upper/lower bore endpoints;actual cylindrical bracket holes. Regression tests in verify_load_inputs.py first failed on missing stall data,then passed after the expanded calculations. Geometry changes found through checks were corrected:upper spring/yoke interference,wiring clashes/crossings and the supplier-clamp STEP topology defect. Intentional tire compression and retained stock screw/thread contacts are reported separately.

Decisions made:

- Use both independent2.5mm stock steel plates. A single perforated plate had insufficient conservative margin. The calculation assumes70/30 load sharing and credits no bonded5mm composite action. Wrong sharing/material assumptions could produce more eye deflection or permanent set;measure both during the140N prototype check.
- Use actual cylindrical axes/radii plus engagement for nominally tangent6mm catalog mates. Supplier coordinates differ by only10–60nanometers and destabilize exact Boolean intersections. A real bore/shaft size or runout error remains a physical trial-assembly concern.
- Retain the stock60mm shaft and purchased bearing cartridge. Demand is calculated through full motor stall,but supplier proof strength,load ratings and clamp grip are unpublished. This is a prototype selection,not a certified capacity approval;physical failure/slip remains possible until tested.
- Report eccentric hot-ASA contact and usable full tap depth as unverified. Do not claim a passed local-pressure capacity. Actual modeled core reserve exceeds3.3mm,while full-depth thread engagement still needs hand checking. Creep or insufficient thread engagement may require hardware or local support changes.

The ASA floor remains structural. The new metal anchor removes the tall printed spring posts;it does not bypass every enclosure load. The rocking sweep is a clearance envelope that includes tire disengagement,not proof that each sampled angle is a loaded equilibrium. Roof/linkage endpoint angles and switch installation remain inherited physical commissioning items.
