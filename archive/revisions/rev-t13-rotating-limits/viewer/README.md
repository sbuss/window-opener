# T13 retained-GPU viewer

Locally bundled Three.js r180 (MIT) renders the complete source mesh set with
indexed GPU buffers. No CDN dependency or geometric decimation. Camera orbit
keeps a fixed world target and scale; presets/focus changes explicitly fit.

The original drive follows its inherited motion equations. The added switch
bodies, OEM lead tails and printed collar rotate with the rod. Each factory
lever depresses independently against the fixed roof envelope. The service
loop uses five constant-diameter segments between rotating and fixed ends.
Their affine transforms retain the wire cross-section; no vertex rebuild is
needed during orbit or motion.

Rebuild from the repository root:

```
npm ci --prefix research/viewer_runtime
python3 revisions/rev-t13-rotating-limits/build_viewer.py
python3 revisions/rev-t13-rotating-limits/viewer/verify_viewer.py
node revisions/rev-t13-rotating-limits/viewer/verify_motion.mjs
node revisions/rev-t13-rotating-limits/viewer/verify_camera.mjs
```

The viewer shows one current model. All A/B angles and the roof clearance are
concept inputs until measured, as explained in the parent README. No physical
switch stopping performance or wire fatigue qualification is implied.

The review HTML embeds its scripts, mesh buffers and an actual CAD image
fallback. Phone layouts put the model above controls; script-blocking previews
retain the image. See [portable build and mobile checks](../../../research/viewer_runtime/README.md).
