# Building the mechanical model

From the repository root, use the Python bundled with FreeCAD on this Mac:

```sh
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python mechanical/cad/build.py
python3 mechanical/reuse_load_sections.py
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python scripts/verify_exports.py
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python mechanical/check_motion.py
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python mechanical/verify_sensor.py
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python mechanical/verify_compact_housing.py
python3 mechanical/check_controller_loads.py
python3 mechanical/calculate_loads.py
/usr/bin/arch -arm64 /Applications/FreeCAD.app/Contents/Resources/bin/python mechanical/verify_controller.py
python3 mechanical/check_print_constraints.py
python3 mechanical/package.py
python3 mechanical/build_viewer.py
```

Finish CAD generation before launching verification; do not regenerate CAD while checks are running. Final reports bind to the unchanged native-file hash.

The native-file guard refuses to overwrite unrecorded FreeCAD edits. Transfer intended edits to the generator or preserve them in Git before rebuilding.

Source is in cad/. Print STEP masters are in cad/print-masters/; the four printable STLs and minimal handoff ZIP are in print/. output/ contains generated viewer data, renders and verification reports. reference/baseline/ contains fixed input geometry used by the generator;it is not another current model to choose from.

Viewer packaging uses the pinned esbuild dependency in viewer/runtime/package-lock.json. Install it with `npm ci --prefix mechanical/viewer/runtime` if node_modules is absent. The generated page requires no network libraries at runtime.

For the local preview, run `python3 scripts/serve.py` and open http://127.0.0.1:8790/mechanical/.
