# Maintained manual control implementation plan

Goal: replace hold-to-run M3 with maintained OPEN–OFF–CLOSE, independent endpoint/OFF gating, timeout and latched jam stopping.
Architecture: wall-mounted QT Py RP2040 runs a tested deterministic controller; a 5 V HCT gate permits enable only while the selected NC loop is powered. No geometry change or network functionality.
Tech stack: standalone CircuitPython, CPython unittest, existing Python BOM/review generators.
Spec: controls/manual-m4/DESIGN.md. The user authorized the described behavior with “Yeah do that”; routine implementation choices are delegated to the builder.

## Constraints and review focus

Keep T9 native and all fabrication/print bytes unchanged. Preserve archived M3. Source additions from existing suppliers. Never claim physical tests or a refreshed delivered quote from static tests. Watch reset with selected input, limit bounce, CS loading/filter delay, full-duty current-limit mode and USB/external power isolation.

## Task 1 — Control core and deployed adapter

- [x] Write tests for switch/limit/timeout/overload/reversal/cooling/reset/sensor cases in controls/manual-m4/test_controller.py; run before the controller exists and observe failure.
- [x] Implement firmware/controller.py with Controller.step(now_ms, inputs) returning run, direction, state and fault. Use exact constants from DESIGN.md.
- [x] Implement firmware/code.py with documented board pins, ADC conversion, fail-low initialization, finally stop and 1 s watchdog. Include standalone installation files and version/hash metadata.
- [x] Test the real adapter through fake CircuitPython GPIO/ADC/time/watchdog modules, including exception shutdown and watchdog arming. Run unittest with no failures.

## Task 2 — Complete electrical plan and purchasing

- [x] Verify exact switch, controller, logic, regulator, diode, thermistor and resistor/capacitor stock/price sources.
- [x] Write pin-by-pin netlist, wiring SVG, assembly placement, installation and commissioning notes. Check divider extrema, CS load/filter, logic thresholds, regulator thermal budget and component keepouts.
- [x] Add a reproducible M4 procurement overlay from frozen VE2, preserving mechanical lines. Generate BOM, CSV/import, current buying page and exact price delta with freight/tariff uncertainty visible.

## Task 3 — Release integration and verification

- [x] Update T9 review controls/current pointers and VERSION_HISTORY; preserve current CAD and manufacturing hashes.
- [x] Run control and electrical verification, release packaging/link/arithmetic checks and native preservation checks. Visually inspect the control/buying review.
- [x] Save a coherent local Git milestone. No purchases or remote push.

Final independent builder review found and closed reset/cooling and stale-sample timing defects. 49 software cases pass; boot/reset has a 60-second inhibit. Physical commissioning is explicitly separate from this completed design/software release.
