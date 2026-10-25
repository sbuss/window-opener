# Builder review and resolutions

A separate design review checked the candidate bundle before release. The following issues were resolved in the sources and matching outputs.

- **Eccentric motor shaft:** the 37D output is 7 mm below the gearbox axis. The motor uses a stock 37 mm clamp with two 10 mm metal spacers, rather than the axle's 3 mm spacers. The shaft remains 27 mm above the floor. Exact-solid checks include the 6 mm boss, 16 mm exposed shaft, body and terminal envelope.
- **Control mode:** DRV8874 is hard-wired in PH/EN mode. EN low brakes; IN/IN mode would coast with both commands low. Twelve selected-limit/manual states are checked. Power loss coasts, and thermal protection can retry; no unattended control is implied.
- **Supply and connector coordination:** the matching supply is 12 V / 5 A, the Switchcraft 721A jack is rated 5 A, and the fuse is 5 A. The factory current-limit network replaces the old external 18 kΩ setting resistor. Carrier power connects directly to its pads with mechanical strain relief.
- **Motor current and heat:** the 1 L running observation is a reference, not an upper bound. The 1.2 L / 10% loss case exceeds the general 25%-stall-current recommendation. The combined hot/low-voltage breakaway sensitivity has only about 6% stall reserve. These limitations remain explicit; no unpublished motor ambient rating or whole-device 140°F qualification is claimed.
- **Wall box:** an exact stock flame-retardant Hammond box replaces the unspecified smaller box. Five nonoverlapping component/service keepouts fit inside a conservative central envelope. This establishes a placement plan, not a manufactured PCB or tested thermal installation.
- **Base clearance:** the new motor initially left 0.68 mm at a shelf corner. One R8 convex round raises the exact nominal gap to 1.27 mm without moving holes, bends, spring seats or cover fixings. The base's native, STEP, DXF and supplier package were regenerated and verified together.
- **Purchase quantities:** required pieces and bought packs are separate fields. The final delivery check compares mechanical and electrical BOMs against the canonical purchase ledger and checks all archive members.

Desktop checks support an attended prototype with the commissioning criteria in manual M3. Actual traction, hot duty, stopping distance, received-part tolerances and supplier upload acceptance remain physical or external checks. They are not marked complete by a passing CAD file.
