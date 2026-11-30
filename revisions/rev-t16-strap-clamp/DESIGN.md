# T16 geometry and load path

The existing yoke remains vertical. Its measured lower leg has a 16.51 mm
transverse width, 4.48 mm thickness and 28 mm straight land; the gap above it is
5.34 mm. A 40 × 18 × 4 mm upper strip leaves 1.34 mm nominal vertical clearance.
The clamp row is Z = −36.81 mm, with M4 axes X = ±10.6 mm. These coordinates use
the tube axis at X/Y = 0 and the pulley center at Z = 0. The plate position
stays within the measured flat land, avoiding the inherited yoke-step proxy.

The lower T extends toward the pulley to Z = −12.81 mm. The centered spring/bolt
axis is Z = −16.31 mm, ahead of the bearing and coupler. A 7.55 OD short spring
is above the T. Compression pushes the bolt head upward and the T downward;
the bolt pulls the steel anchor upward into the ASA posts. Tire contact and
rear hinge reactions close that load path. The lid carries no spring load.

With the rear hinge at Z = −180.2 mm, the previous 154.798 N force at Z = −61.81
produced 18,326 N·mm. The new spring at Z = −16.31 needs 111.822 N for that moment.
Zero X offset removes the old spring's lateral roll moment. The T still bends
and twists locally: its fore/aft moment is not zero. The screen includes a
rectangular-strip torsion bound and worst-sign biaxial bending using actual net
CAD sections, including factory/new holes. This is not a contact/fastener FEA.

At the catalog's approximate 140.36 N solid-load bound, the combined T stress
screen is about 95.2 MPa, upper strip bending 50.8 MPa and anchor-bar bending
46.4 MPa. The aluminum 125 MPa screen, steel 150 MPa screen and ASA hot-post
allowables are explicit design assumptions, not published assembly ratings.
The brief 1.5× case is only a static arithmetic screen, not a proof test.
The spring rate/free length are nominal; actual force and coil-bind margin
must be set/check-measured during commissioning.

The lid is an 84 × 142 × 3 mm panel, with R3 plan corners. Its open pocket is
85.6 × 143.6 mm. There is no plastic above the lid silhouette, no captured
channel and no spring hole. A 303-pose digital path lifts it 5 mm then moves it
90 mm sideways, with the spring installed. Expansion uses an assumed
120 µm/m/K, 50 K lid/frame differential and 0.4 mm combined print error:
remaining width clearance 0.696 mm and length clearance 0.348 mm. This budget
does not predict a particular printer's distortion.

Motor, shaft, bearing, tire, rear hinge and limit collars retain their source
geometry. The Hall pickup moves 6 mm across the front face while retaining
its 50.7 mm radius and 4.3 mm nominal case-to-magnet gap. Magnet phase rotates
accordingly; eight pulses/revolution remain. Magnet sweeps use an annulus,
not a filled disk. Spring clearance uses its full OD envelope with flexible
end seating planes. Finite samples do not prove every possible site motion.

The final tie bolt is M3 × 45 with 7 OD washers. Eight stock Eclipse N801 4 × 2 mm
magnets replace the old 3 mm N802 discs. This is necessary for the full rotating
magnet sweep to clear the centered tie bolt. The sensor stays in the housing;
its case gap becomes 4.3 mm. The same eight pulses/revolution and controller
remain. A conservative free-air centerline field screen gives 14.7 mT at 60°C,
using 1 mm die recess and 0.2 mm added gap, against the AJ sensor's 12 mT maximum
operate threshold. This excludes the steel/bolt magnetic circuit and must be
confirmed by an installed pulse test. See [encoder screen](output/encoder_screen.json).

A stock AMPG 4.5 OD × 3.2 ID × 7 mm steel guide sleeve floats on the M3 tie bolt
inside the short coil. It limits lateral coil displacement in the narrow gap.
Motion models axial sliding of the sleeve along the bolt, and a +0.13 mm guide
length allowance clears the upper spring seat at the shortest sampled stroke.
