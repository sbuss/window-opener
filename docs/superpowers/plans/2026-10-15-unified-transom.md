# Unified transom implementation plan

Execution: native in this session, following the user's request to work through the solution without approval stops. No delegated agents.

**Goal:** one coherent mechanical/electrical/automation design, with previous models preserved.

**Spec:** ../specs/2026-10-15-unified-transom-design.md

## Work

- [x] Preserve Q16 source/native fingerprints and create the Q17 branch.
- [x] Probe closed sidewalls using FreeCAD; inspect actual interference volumes over the full carriage release range. Retain only necessary local reliefs.
- [x] Select the exact stock conduit/fitting/seal/nut and a feasible through-hole mounting stack. Calculate fill, temperature range and minimum loop bend.
- [x] Update the generator, machining notes, BOM and current viewer; keep the old comparison model.
- [x] Re-run nominal/release/site checks, support and load comparisons, stock fits and required STEP/DXF verification.
- [x] Write controls/rev-c design, wiring schedule, component selection, placement/thermal calculation and tested automation-policy module. Keep Rev B core as the motor-protection boundary.
- [x] Create Home Assistant package/configuration with explicit Auto/mode selection, manual priority and stale-sensor inhibition.
- [x] Inspect current interactive model and system diagram; verify delivered links, record limitations in VERSION_HISTORY.md, and commit matching sources/outputs locally.

## Review focus

Manual STOP must cancel a pending automatic start; remote events must not continually reverse the motor; stale temperature must not issue commands; a reboot must not arm; the conduit loop must not supply appreciable tire preload or foul the old swivel. Exercise software cases with host tests and inspect mechanical cases with geometry and an explicit installation acceptance check.
