# CAD design-history video generator

A narrated 1080p history using the project's actual saved meshes and milestone notes. The first model is read directly from `rev-a-prototype:output/model_mesh.json`; the ending is the released T6 mesh. Intermediate stages are identified individually in `storyboard.json`.

No AI-generated geometry, morphing or fabricated installation footage. The renderer uses exact saved triangle coordinates, a depth buffer and a slow camera orbit. The presentation fits each model independently and says so on screen. Historical choices are described as experiments, and the final $99.44 quotation is limited explicitly to the four custom metal parts.

Local synthetic narration uses the installed macOS Samantha voice. English WebVTT captions, a readable transcript and embedded MP4 chapters provide alternate navigation. Final exports are under `output/design_history/`; temporary triangles,compiler output,chapter audio and video clips stay under `/tmp/transom-design-history/`.

Rebuild:

```sh
/Users/sbuss/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 research/design_history/build_video.py
python3 research/design_history/serve_video.py
```

The script records source mesh hashes and verifies that every native FreeCAD file remains unchanged. It also checks codecs,resolution,duration and a complete decode. `--pilot` generates stills for visual review before the full encode. The loopback player serves only an explicit file allowlist and supports byte ranges for video seeking.
