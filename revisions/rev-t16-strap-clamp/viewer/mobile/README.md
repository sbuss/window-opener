# Phone CAD preview

Self-contained in-chat view of T16.1. This changes display meshes only; native
CAD, manufacturing exports and print files are protected by SHA-256 checks.
No hosting or network requests are required.

`build_scene.py` uses FreeCAD Mesh decimation for display hardware and preserves
the printed parts and three factory-hole plates. Coordinates are quantized to
at most 0.005 mm error per component. The scene contains 111,018 triangles.

Build with FreeCAD's bundled Python, then run `python3 build_mobile.py` and
`node verify_mobile.mjs`. Scripts resolve inputs relative to this revision.
Outputs and checks are in `output/mobile_private/`.

The 797,175-byte fragment embeds geometry, kinematics and a WebGL renderer.
One finger orbits, pinch zooms and two fingers pan. Orbit and resize preserve
scale; presets explicitly reframe. Lid and cutaway controls are independent.

Validation: the logic harness checks simulated touch input, camera invariants,
pose transforms and mesh indices. A browser initial render was observed at
390 × 844 CSS pixels. Actual phone gestures and every phone GPU/browser are
not certified. `browser_verification.json` records this distinction.

The standalone wrapper and screenshot used for browser inspection are local
temporary review aids. Deliver the canonical `interactive_cad_mobile.html`
through the in-chat visualization renderer, rather than a localhost URL.
