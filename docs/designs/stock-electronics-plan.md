# Stock electronics implementation

- [x] Record stock part dimensions, hole centres, pin assignments and purchasing links from manufacturer sources.
- [x] Implement USB configuration/readback for the motor controller, preserving factory thermal settings and setting independent NC limits, command timeout and calibrated current limit.
- [x] Replace direct-driver firmware with the stock-controller protocol; retain motion/fault tests; add signed OTA, 8MB dual partitions, provisioning/upload tools and failure tests. Compile the exact release.
- [x] Replace the custom PCB in CAD with stock modules, matched mounts, solder/wire/tool/USB keepouts and strain relief. Regenerate matching native/STEP/STL/viewers and minimal printer ZIP. Recheck clashes, motion, lid removal, floor sections and loads.
- [x] Replace current PCB-ordering/BOM/wiring/installation documents and build package with stock-module instructions. Mark the previous custom design superseded without touching the user's M5.ses edit.
- [x] Run electronics and mechanical release checks, inspect the render, record validation and remaining physical tests in VERSION_HISTORY.md, commit matching sources/outputs and push to the authorized GitHub repository. Update the existing private phone viewer.
