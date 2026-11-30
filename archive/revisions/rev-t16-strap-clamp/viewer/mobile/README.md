# Phone CAD preview

Self-contained browser view of T16.1, hosted privately at the link in
PHONE_LINK.md. Native CAD, manufacturing exports and print files are protected
by SHA-256 checks. The page needs no external scripts or geometry requests.

`build_scene.py` retains all 583,956 displayed source triangles without
decimation. Coordinates are Float32, as in the desktop viewer. A mesh too large
for 16-bit indices is split into chunks; triangle order, winding and shape are
preserved. `verify_fidelity.py` checks every displayed face against source CAD.

Run `python3 build_scene.py`, `python3 verify_fidelity.py`,
`python3 build_mobile.py` and `node verify_mobile.mjs` from this directory.
Only standard Python and Node are needed. Scripts resolve inputs relative to
this revision. Outputs and checks are in `output/mobile_private/`.

The 5,377,339-byte model fragment embeds geometry, kinematics and a WebGL renderer.
`phone_page.html` supplies the standalone page styles and accessibility labels.
`build_mobile.py` writes the complete page into `../phone-site/dist/index.html`.
One finger orbits, pinch zooms and two fingers pan. Orbit and resize preserve
scale; presets explicitly reframe. Lid and cutaway controls are independent.

Validation: the logic harness checks simulated touch input, camera invariants,
pose transforms and mesh indices. Full-detail browser render, pointer orbit,
zoom, reset and lid/cutaway toggles were checked at 390 × 844 CSS pixels, with
no console errors. Actual phone gestures and every phone GPU/browser are not
certified. `browser_verification.json` records this distinction.

The earlier chat directive was unsupported on the user's phone. The earlier
97% reduction target also damaged hardware shapes. Neither is used for delivery
now. Publication uses the existing owner-private Sites identity; do not create
another Site or change its audience.
