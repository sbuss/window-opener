# M5 Thread PCB Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Deliver a routed, validated, priced custom controller with working Matter-over-Thread firmware and manual controls.

**Architecture:** Stock XIAO C6 and Pololu DRV8874 on a two-layer carrier replace the M4.1 hand wiring. Hardware endpoint/STOP gating remains independent of software; a deterministic tested control core accepts local and fresh Matter commands.

**Tech Stack:** KiCad 10, Python generators/verification, ESP32 Arduino 3.3.12 C++/Matter, C++ host tests, supplier quote UI.

**Spec:** controls/thread-m5/DESIGN.md

## Global Constraints
- Preserve the T9 mechanical files and M4.1 archive; no purchase or external messages.
- Existing Google TV Streamer, spring-return OPEN/CLOSE and a separate NC hardware STOP.
- Keep all current motor limits and thermal commissioning acceptance criteria unless an explicit engineering calculation justifies a recorded change.
- Native CAD, manufacturing files, BOM, firmware and review outputs travel together in Git.

## Review Focus
- Network callbacks or a reconnect replay must never start stale motion.
- A selected endpoint or STOP opening with MCU_RUN stuck high must remove EN.
- USB-only and all rail ramp/down combinations must not back-power motor logic into motion.
- Radio peaks and current-limit tolerance must fit the existing 5 A supply.
- Friction-wheel slip must not be presented as a known intermediate position.

### Task 1: Circuit and purchasing definition
**Files:** controls/thread-m5/{DESIGN.md,circuit.json,research/sources.json,research/selection.json,CALCULATIONS.md}
**Interfaces:** circuit.json defines references, exact pins/nets and footprints; selection.json defines exact MPNs and pricing observations consumed by fabrication and release tools.
- [x] Read manufacturer schematic, footprint, GPIO, driver and regulator data; record source URLs/hashes.
- [x] Write tests for hardware truth table, divider/ADC range, rail sequencing budget and motor supply budget; observe failures before implementing the circuit data.
- [x] Define the exact circuit, connectors, pin allocation and manufacturer-sourced footprints; make checks pass.
- [x] Commit the reviewed circuit and calculations.

### Task 2: Native PCB and fabrication release
**Files:** controls/thread-m5/hardware/, manufacturing/, build_hardware.py, verify_hardware.py
**Interfaces:** consume circuit.json; produce schematic/board, Gerber ZIP, drill files, assembly BOM/CPL, drawings and machine-readable rule-check reports.
- [x] Create the native KiCad schematic and placed PCB with matching netlists.
- [x] Route every net, check antenna/USB/connector/box envelopes, and run ERC/DRC; correct all errors.
- [x] Export Gerbers/drills and independently compare net connectivity, outline and hole coordinates against native data.
- [x] Render actual board and schematic for visual inspection and commit sources with exports.

### Task 3: Firmware and regression tests
**Files:** controls/thread-m5/firmware/, tests/, build_firmware.py, INSTALL.md
**Interfaces:** circuit GPIO map and thresholds feed a portable core; hardware adapter samples inputs/applies outputs, Matter adapter only posts fresh commands.
- [x] Translate M4 behavior into failing host tests including the Review Focus network/stop cases.
- [x] Implement core, C6 adapter, endpoint behavior and Thread/BLE commissioning; make tests pass.
- [x] Compile real pinned C6/Thread firmware, verify transport and memory fit, and package binaries/source/install instructions.
- [x] Commit tested firmware and artifacts.

### Task 4: Quotes, release and independent review
**Files:** controls/thread-m5/{PRICING.md,ASSEMBLY.md,COMMISSIONING.md,review.html,verify.py}, procurement/2026-10-25/, CURRENT_MODEL.md, PARTS_TO_BUY.md, VERSION_HISTORY.md
**Interfaces:** consume released fabrication/BOM/firmware and the frozen M4 ledger; produce current buying set, actual fabrication quote and one complete review entry point.
- [x] Quote actual fabrication files without ordering; verify exact parts, minimum buys, shipping scope and controller-versus-lot totals.
- [x] Finish assembly, commissioning, source licenses and linked review, update current pointers without regenerating mechanics.
- [x] Run full verification, dispatch a fresh independent whole-release reviewer, and resolve material findings with targeted tests.
- [x] Commit coherent release and report exact costs, files and physical validation boundaries.

## Execution boundary / user changes

Completed as a desktop prototype milestone, with all3independent Important review findings corrected. User explicitly replaced the exactJLCassemblyquote step with an estimate. Therefore BOMmatching/factoryplacementapproval/order are not claimed complete. User subsequently raised RFcoverage and WiFi; the preferencequestion is pending. CurrentThreadbinary is preserved while WiFi is recommended. Source/existing T9exports are unchanged;all physical acceptance tests remain explicit. See controls/thread-m5/PROGRESS.md for evidence and rulings.
