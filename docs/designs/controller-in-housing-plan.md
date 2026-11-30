# Controller relocation implementation plan

Goal: an opener containing its complete controller, powered by a stock wall-plug supply.
Architecture: existing M5 board in a vertical ASA side bay; short local sensor/motor wiring and a wireless control; wall unplugging removes power.
Spec: controller-in-housing.md.

- [x] Extract actual board mounting and purchased-component envelopes; verify supply and connector drawings.
- [x] Add PCB, modules, terminals, power harness, antenna, service spaces and mounting hardware to CAD. Enlarge only the necessary side bay and drop-in lid. Preserve all drivetrain and clamp geometry.
- [x] Independently check new parts, mounting stacks, wiring bends, antenna spacing, lid extraction and motion. Regenerate native CAD, STEP and printable files; run existing export/load/motion checks.
- [x] Update wiring, assembly, parts, thermal guidance and current-file links; retain the hardware enable circuitry with J4 service jumper for the authorized wireless installation and documented driver protection.
- [x] Rebuild review pages and the minimum print package. Verify controller firmware and unchanged PCB manufacturing hashes. Review the complete change, commit and push to the authorized repository.

Review focus: board mounting holes versus adjacent copper; motor/bearing and moving-spring collisions; terminal and USB access; power-feed polarity/current/drop/temperature; lid removal without disconnecting the spring or antenna. Physical fit, RF and heat commissioning remain required after fabrication.
