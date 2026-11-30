# Bearing-mounted spring anchor implementation plan

> **For agentic workers:** Use superpowers:executing-plans to implement this plan task by task.

**Goal:** Replace the vulnerable ASA front posts with verified purchased metal support for the spring, preserving a working stock axle/bearing/drive assembly.

**Architecture:** Overlay the saved T16.1 assembly in a new T17 revision. Use manufacturer CAD for the 1401 clamp and a real stock perforated steel plate. Adjust bearing station, spacers, fasteners or stock shaft length to make the actual patterns and clearances work.

**Tech stack:** FreeCAD Python, STEP/STL, existing exact-solid and motion checks, independent beam/thread/shaft calculations, existing phone renderer.

**Spec:** User approved the illustrated bearing-mounted anchor and requested real-part, alignment, load and torque verification; stock axle may be lengthened if needed.

## Global constraints

- Preserve T16.1 native file and uncommitted user work; create local `codex/t17-bearing-spring` experiment branch.
- Keep purchased dual bearings and a stock 6 mm shaft unless evidence requires a change. No custom machined axle.
- Prefer existing factory holes and simple edge trimming over custom fabricated anchor parts.
- No release claim based solely on CAD validity. Separate calculated screens, supplier data and physical commissioning.
- Keep printed enclosure nonstructural at the front spring anchor; retain removable thin lid.
- Update matching native/source, STEP/STL, BOM, printer ZIP, review and version history; verify through `research/verify_exports.py` dispatch.

## Review focus

- Stock hole coordinates, usable thread depth and head clearance must be checked against supplier solids, not guessed patterns.
- Rear/forward bearing moves change axial retention stacks and shaft bending, even when the holes fit.
- The plate can foul the tire, magnets, lid or bearing screw despite having a clear centreline.
- Spring force and preload move with the hinge; verify full release range and preserve traction moment.
- Catalog parts lack some load/temperature ratings; identify assumptions and physical checks instead of inventing certificates.

### Task 1 — supplier geometry and feasible interface

- [x] Verify product pages, prices and manufacturer STEP for clamp, plate, spacers, screws and any changed shaft.
- [x] Measure candidate CAD hole axes/thickness; prove two clamp screws and centered spring hole align.
- [x] Select bearing station and stock spacer/bolt stacks; reject collisions before full assembly.

### Task 2 — native CAD and print change

- [x] Create `revisions/rev-t17-bearing-spring/cad/build.py` overlay of guarded T16.1 native/source metadata.
- [x] Replace clamp/anchor, remove ASA posts, update changed bearing/axial hardware and floor holes. Retain source parts by identity where unchanged.
- [x] Export `transom_t17.FCStd`, assembly STEP, model meshes, four print masters and matching STLs.
- [x] Verify contacts, stock holes, thread core/depth, endplay, model/export equality and print-bed/support constraints.

### Task 3 — load and movement verification

- [x] Check spring and wheel reaction equilibrium, friction demand, plate net sections/deflection, clamp frame, M4 threads/bolts, floor contacts, shaft bending/torsion and motor reaction torque.
- [x] Check sampled release/linkage motion, complete rotating pulley/magnet envelopes, lid service path and dimensional allowance budgets.
- [x] Correct any geometry/stack failure and rerun affected checks; retain measured/source assumptions explicitly.

### Task 4 — coherent review and delivery

- [x] Update real-part BOM with source links and before/after changes, assembly instructions and minimum printer ZIP.
- [x] Produce assembled close-up and full view with intact CAD meshes; update private phone page only to checked revision.
- [x] Run the export verifier, targeted revision checks and delivery binding; record limitations and commit sources/outputs together.

Completion scope: all calculable and digital checks finished. Undocumented purchased-part capacities and physical/hot-ASA proof remain explicitly unverified; this is not a production strength release.
