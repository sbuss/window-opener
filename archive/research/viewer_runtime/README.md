# Portable CAD review build

T12 and T13 review pages embed Three.js, motion code, metadata, every indexed
CAD mesh buffer, and an actual CAD screenshot in one HTML file. They no longer
require module imports or fetching scene files at runtime. Relative download
links still refer to the surrounding project files.

A dedicated model stage appears above controls on narrow screens, with a
320 px minimum height. The image remains visible until the first successful
WebGL frame. Controls start disabled and activate after rendering. Script-blocking
previews retain the image and an explanatory status; WebGL initialization and
context-loss failures also reveal the image.

Build from the repository root:

```sh
npm ci --prefix research/viewer_runtime
python3 revisions/rev-t12-clamp-limits/build_viewer.py
python3 revisions/rev-t13-rotating-limits/build_viewer.py
python3 research/viewer_runtime/verify_portable.py
```

The build pins esbuild 0.28.2; Three.js remains the existing vendored r180.
`mobile_poster.png` is a browser capture of the actual cutaway model using the
render page with its header hidden and a 390 × 420 viewport. Refresh it when
geometry changes. It is not a separate mechanical model. No CAD regeneration
is needed for preview-only changes.

`verify_portable.py` compares the embedded bytes against `scene.bin` and the
poster PNG, checks script syntax and initial control state, and creates temporary
script-free pages for browser fallback testing. These temporary pages should be
removed after testing; reports and review screenshots are retained in Git.

Browser evidence is in `mobile_browser_checks.json`. Dimensions are viewport
emulation in the desktop in-app browser, not tests on physical iPhone hardware.
The exact mobile app failure in the user's screenshot was not reproduced.
