# Current working model — T9 mechanics / M4.1 maintained controls

[Interactive cutaway](revisions/rev-t9-value-drive/output/comparison.html) · [FreeCAD](revisions/rev-t9-value-drive/cad/transom_hybrid_rev_t9.FCStd) · [Assembly STEP](revisions/rev-t9-value-drive/cad/transom_hybrid_rev_t9.step) · [Current buying list](procurement/2026-10-24/BUYING_LIST.md) · [Ranked comparison](procurement/2026-10-24/value-optimization/README.md) · [M4 wiring](controls/manual-m4/README.md).

The accepted opening goal is approximately 30–35 seconds in exchange for lower cost. T9 uses a stock Pololu 4742 motor, stock 37 mm clamp on 10 mm metal risers, independent axle cartridge, existing friction wheel and metal load base with ASA guards. M4 uses the current-limited 4035 driver, 12 V / 5 A external supply and maintained OPEN–OFF–CLOSE switch, with a wall QT Py controller, hardware endpoint/OFF gating, 40-second timeout and latched jam/fault stops. Firmware, the exact stock-board assembly map and commissioning procedure are included. A dual analog buffer isolates sensor dividers from the ADC; stock1609 replaces the smaller board. Boot/reset requires a 60-second cooling wait with OFF acknowledged. No network control is enabled.

Only the base's front-return free corner changes to R8 for motor clearance. Use the [T9 SendCutSend ZIP](revisions/rev-t9-value-drive/output/sendcutsend_rev_t9.zip); replace S01 base in an old cart. Other metal/ASA geometry and measured mounting interfaces remain. No custom axle or CNC housing.

Current merchandise is $372.72, $19.92 more than M3. The $455.83 planning figure carries forward previous shipping/tariff allowances; M4 DigiKey freight and tariffs are unconfirmed. Tax, intentionally unconfirmed McMaster freight, fabrication and printing are additional. No final delivered total is claimed.

Validation includes exact-solid/export checks, all nine combined hinge/slot cases, a changed-interface audit, load/current/speed/heat calculations and M4 firmware and fault-injection tests. Physical traction, stopping distance, received fit and hot soak require assembly. M4 states explicit operating/current/temperature criteria; no 140°F room qualification or unattended operation is claimed.

M3 hold-to-run remains archived; T8.1/M2 remains the preserved faster alternative. All previous native files and milestone tags remain. Local Git history is not an off-device backup. No orders or remote push.
