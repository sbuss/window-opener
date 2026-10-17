# Short fixed camera edit

44.396 seconds, 17 stages, 1920×1080 at 24 fps, concise local synthetic narration. One static CAD render per stage, hard cuts, no orbit, pan, zoom or fades. Camera angle, target and scale are identical throughout, calculated from the projected union of the original meshes. All meshes share the pulley origin and tube axis; historical estimated dimensions are retained rather than rescaling them to current measurements.

[Phone download](https://chatgpt.com/space/page_c823b72dfae08191bbdc5046b5efbf69) · [Local player](index.html) · [MP4](transom_design_evolution_static.mp4).

File 1,436,741 bytes. Uploaded privately with file access confirmed. Full decode, source hashes, 17 stationary frame-pair checks and all 44 unchanged native CAD hashes passed. Every stage reviewed on the contact sheet. Actual phone playback has not been observed.

Rebuild: bundled Python with numpy and Pillow, `research/design_history/build_static.py`. Verify: `python3 research/design_history/verify_static.py`. Installed macOS speech service requires execution outside the sandbox. Intermediate renders remain in `/tmp/transom-design-history-static`. Original long video and mobile copy are preserved.
