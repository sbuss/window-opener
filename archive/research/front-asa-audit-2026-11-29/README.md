# Front printed structure review

Read-only audit of T16.1, native SHA
`884704d9b84e6eb477c2745fc57533b7cbee32d91fb1f55e39d2f980e873660f`.
No model, manufacturing export, print ZIP or hosted viewer was changed.

The bearing clamp is attached through the 10 mm floor. Its mounting-hole
centres are 11.2 mm behind the floor's front edge, leaving 8.9 mm from the
4.6 mm clearance-hole edge. These dimensions alone are not a strength proof.
The front cover wall carries the Hall sensor; the lid carries no spring load.
The cutaway renderer removes one sidewall for inspection.

The spring crossbar is supported by two separate printed posts, each 53.82 mm
high. Their nut pockets leave 3 mm ceilings. The nominal total upward load is
111.82 N, about 25.1 lbf; equal sharing gives 55.91 N per post. Exact-solid
slab sections give a minimum net area of 45.76 mm² and nominal axial stress of
1.22 MPa. This does not demonstrate imminent axial failure.

The post bases behave as long unbraced stems for transverse loading. The
straight-cantilever sensitivity is approximately 0.35–0.37 MPa per newton of
side load applied at one post top, before stress concentrations or layer
effects. A hypothetical 10 N transverse force would add roughly 3.5–3.7 MPa
of bending at the root. This is a sensitivity example, not a measured load.
Operating misalignment loads and tightening preload are not established.

The earlier local washer/punch and assumed ASA-strength screens therefore do
not establish a hot service-life margin for these posts. Recommendation:
brace the front posts into the adjacent chassis walls/floor with broad ribs
and rounded roots, and reconsider the thin nut-pocket ceilings. Retain stock
bearing hardware and the nonstructural removable lid. Any redesign must be
checked against the tire, bearing, spring, fasteners and lid-removal envelope
and issued with matching exports before printing. This audit is not that
redesign and does not certify the current chassis for service.

Material context checked against the manufacturer's
[Polymaker ASA datasheet](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/abs-asa/polymaker-tm-asa).
Its specimen values are reference data and explicitly depend on print and
service conditions; they are not used here as a 60°C sustained design allowable.

Run `check_sections.py` with FreeCAD's bundled Python. A rectangular section
fixture checks the area and section-modulus calculation before sectioning
the real posts. Manufacturing hashes are checked before and after the audit.
