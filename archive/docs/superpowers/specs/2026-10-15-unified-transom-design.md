# Unified transom controls and enclosure

User brief: a compact motorized transom, a wired wall control, Google Home voice commands, schedules and selectable indoor/outdoor temperature control. One conduit at the mechanism; remove unjustified sidewall openings. Preserve previous CAD in Git. The hot, sunny, humid, dusty sunroom is part of the design environment.

## Selected architecture

Put the ESP32 and motor driver together in the shaded plastic wall control station. Put only motor, drive mechanics, motor-case protection sensor and passive limit-switch wiring at the moving metal housing. Use the user's existing Home Assistant kit as the automation hub, with ESPHome locally and Google Assistant through Home Assistant. Manual operation and motor protection are local and do not depend on Home Assistant or internet.

One flexible nonmetallic conduit contains all low-voltage conductors. Use a generous service loop across the original operator swivel and carriage release pivot. No rigid conduit across a moving joint. Consolidation changes the harness, not the electrical isolation of motor power, sensor ground and dry-contact returns. No mains in either project enclosure.

Room air is sensed remotely from the hot aluminum and motor, in a shaded ventilated location near the wall controls. Keep room, motor-case and controller protection measurements distinct. A probe directly below the actuator can be an option after radiation shielding and comparison measurements; it is not the default room sensor.

## Alternatives considered

Integrated logic under the metal cover would require space, an antenna outside metal, additional conductors to the wall switch and hot-enclosure qualification. An external antenna would use another penetration. A plastic radio cover would change the mechanical/weather design. Reject that packaging for this build.

A commercial blind module is attractive only if its outputs support this 12V reversing DC motor and the required current/limits. Ordinary mains blind relays do not. Retain an ESP32 plus a documented DC H-bridge and the existing tested motor-protection core.

## Deliverables and limits

1. Resolve wall slots by exact-solid release-motion checks; remove only geometry proven unnecessary.
2. Replace the two rear glands with one stock conduit fitting. Include nut/seal/tool access, cable fill, bend allowance and a routed service-loop design.
3. Deliver a complete system diagram, connection schedule, purchased electronics list, heat comparison and automation priority/behavior specification.
4. Deliver tested command/automation policy and installable Home Assistant configuration templates, with explicit interfaces to the existing host-tested motor core. Do not call templates flashed firmware or a routed PCB.
5. Regenerate native CAD, STEP, quote parts and review viewer together; run existing geometry/export checks applicable to changed interfaces. Version and commit sources with outputs.

The completed deliverable is a resolved system design and matching CAD. Physical hot-soak, purchased-lot acceptance, real endpoint mounting and final measured commissioning remain installation tasks. They must be named rather than silently replaced by assumed ratings. No supplier submission, hardware purchase or live window actuation is authorized by this design task.
