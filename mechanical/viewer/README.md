# CAD viewer

The interactive renderer displays the saved CAD meshes without simplifying them. Its runtime dependencies are bundled into the generated page.

Run`python3 mechanical/build_viewer.py`from the repository root.Openmechanical/index.htmlthrough the local server described in[the build instructions](../BUILDING.md).

The mobile viewer uses the same source meshes. Its privateSite checkout and node_modules are local caches,not model sources.
