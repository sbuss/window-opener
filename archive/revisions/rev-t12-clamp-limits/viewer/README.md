# Retained GPU viewer

Three.js **r180**, vendored from the official repository with its MIT license.
The preview uses WebGL2, indexed `BufferGeometry`, mesh matrices, orthographic
projection and demand rendering. There are no CDN or runtime network dependencies.

The previous viewer did vertex transforms, normal shading, transparent triangle
sorting, array allocation and GPU uploads on every frame. The new path uploads
each mesh once; camera orbit changes the root matrix with fixed projection scale
and a fixed world-space target. Fitting happens only on initial load, a view
preset or an explicit focus-mode change. Scroll controls zoom; resize updates
aspect without refitting. Mechanical
motion changes part matrices, including an affine spring stretch. Only the two
dynamic rods use stock Three.js geometry; the 142 CAD components retain every
triangle from `output/model_data.json`. No CAD simplification or fabrication
change is involved. GPU positions use float32, with a verified maximum rounding
error below 0.000008 mm in this scene.

First install the pinned build tool with `npm ci --prefix research/viewer_runtime`.
Regenerate with `python3 revisions/rev-t12-clamp-limits/build_viewer.py` from the
repository root. The builder keeps the legacy motion equations and control markup
as inputs, then packages binary mesh data and replaces the rendering path.
`render.html` also uses the new renderer. The HTML now embeds its runtime and scene buffers. A portrait CAD image remains
visible if scripts or WebGL are blocked. See the shared
[portable build notes](../../../research/viewer_runtime/README.md).

Validation:

```
python3 revisions/rev-t12-clamp-limits/viewer/verify_viewer.py
node revisions/rev-t12-clamp-limits/viewer/verify_motion.mjs
node revisions/rev-t12-clamp-limits/viewer/verify_camera.mjs
```

The first checks every vertex/index against the source, local assets and the
unchanged committed mechanical release. The second compares 6,390 transformed
vertex poses against the original equations at five linkage angles and three
rear-hinge positions, plus both switch states. The browser's “Viewer performance”
panel runs a 60-frame orbit benchmark. CPU timings measure submission work;
requestAnimationFrame intervals measure observed cadence, not isolated GPU time.

Saved same-browser baseline: 12 legacy orbit frames averaged 496.1 ms CPU/frame.
The first Three.js detail-view run averaged 0.753 ms CPU/frame, with 16.659 ms
between frames, no pose updates and no geometry rebuilds during orbit. These are
local measurements, not guarantees for every device.

Official references: [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer),
[BufferGeometry](https://threejs.org/docs/pages/BufferGeometry),
[pinned source](https://github.com/mrdoob/three.js/tree/r180).
