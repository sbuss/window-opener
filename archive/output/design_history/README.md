# Design-history video

Current edit: [18 second all-cutaway video](cutaway/index.html) · [MP4](cutaway/transom_evolution_cutaway.mp4). Covers hidden throughout, fixed camera and scale, no narration. Phone download is the first attachment on the private cloud Page below. Earlier edits are preserved.

Phone download: [private cloud Page](https://chatgpt.com/space/page_c823b72dfae08191bbdc5046b5efbf69). Sign in with the same ChatGPT account and open the MP4 attachment. This avoids the Mac-only loopback server. The mobile copy is 720p H.264/AAC, 8,303,004 bytes, with the full narration and 19 chapters. Full decode passed; playback on the actual phone has not been observed. Rebuild with `python3 research/design_history/build_mobile.py`. Full-resolution master remains unchanged.

[Watch](index.html) · [MP4](transom_design_evolution.mp4) · [Transcript](TRANSCRIPT.md) · [Source manifest](manifest.json).

Generated from the actual archived CAD tessellations,starting with the Rev A Git tag and ending with T6. Slow camera orbits,chapter titles,English caption track,local synthetic narration and embedded MP4 chapters. Views are fitted independently;no scale comparison is implied. The final quote refers only to the four custom metal parts. Historical experimental mechanisms are not presented as built or validated hardware. All native CAD hashes were checked unchanged;full H.264/AAC decode and duration/resolution checks passed.

Rebuild with the bundled Python and `research/design_history/build_video.py`. Intermediate audio,meshes,raw render buffers and executable stay under`/tmp/transom-design-history`.
