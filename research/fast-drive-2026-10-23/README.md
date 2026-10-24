# Faster drive requirements — 23 October 2026

The user wants a complete stroke in **10–15 seconds**, estimates **15–20 pulley
turns**, and will confirm the count. The possible **10 lbf** hand-force estimate
is a provisional upper-bound case, not a measured net turning force: the loose
rope must be pulled down to obtain grip. That seating tension is separate from
the differential rope force that produces torque.

The prior recommendation of the 14 RPM motor is superseded for the new speed
requirement. The previous CAD and supplier files are preserved as T7, but they
are not a released design for this faster drive. The previous $326.57 basket is
historical pricing, not a quote for the required revision.

For the current 126 mm pulley and 50.8 mm tire:

- 20 turns in 15 seconds requires **198.43 motor RPM under load**.
- To keep both 15-turn and 20-turn strokes within 10–15 seconds at constant
  speed, the useful range is **198.43–223.23 loaded motor RPM**.
- At a true differential rope force of 10 lbf, required shaft torque is
  **1.130 N·m**; output power at 20 turns / 15 seconds is **23.48 W**.
- At 5 lbf, those torque/power values halve. Force measurement can materially
  change the least expensive suitable motor and spring selection.
- At assumed friction0.4, true10lbf needs **111.2 N** normal force before reserve.
  T7's modeled59–85N would not transmit that load. This conclusion is conditional
  on net turning force actually being10lbf; do not confuse rope seating force
  with friction-wheel preload demand.

A **candidate**, not a selected replacement, is the
[ServoCity Saturn5303-2402-0071 via RobotShop](https://www.robotshop.com/products/servocity-5303-series-saturn-planetary-gear-motor-w-encoder-7121-260-rpm).
The supplier lists $57.99,24V,4.37N·m rated torque at213RPM and11A,
with a25% rated-load duty cycle. This shows a catalog performance point in the
required range, not an installed stroke-time prediction or a drop-in fit.
Its8mmREXshaft,longer body and60A stall require a new mount/coupling and a
current-limited electrical design. Current at our lighter load would be lower
than the catalog rated-load current; it must be derived from performance data,
not silently assumed to be11A. The original2.08A supply and direct-switch wiring
have not been approved for it. A new motor,preload,axle/mount load and electrical
integration audit must precede any substitution or new fabrication release.

## Approximate force test with the loose rope

Attach equal known weights to the two rope legs, leaving only an inch or two
of downward travel and catching/supporting the containers between trials.
Increase one side's weight gradually. Mark/watch the metal pulley so rope slip
is not mistaken for pulley rotation. The **difference between the two weights**
approximates net driving force at the onset of motion, provided both weights are
freely suspended and no hand is adding unknown tension. Container weights count.

One US quart of water is about2.1lb. If the two suspended totals are6lb and4lb,
the net turning pull is approximately2lb, not6lb. If the rope slips first,
increase both baseline weights equally while retaining the same difference.
Repeat in both directions and at several opening positions; record the largest
breakaway and sustained-motion differences. The small permitted travel does not
measure a complete stroke. Keep all weights off fragile window parts.

This is a quasi-static approximation, not a force-meter reading. Until the test,
retain10lbf as the conservative sensitivity case without treating it as confirmed.
