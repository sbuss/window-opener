# Faster drive requirements — updated 24 October 2026

The latest [motor candidate screen](CANDIDATE_SCREEN.md) compares the compact
612 RPM option against a larger-tire 24 V alternative using the water tests.
The compact 638284/current-tire arrangement is preferred for integration; a
modest overrun alone is not grounds to enlarge the assembly. It does not release
a replacement motor or fabrication package.

The user aims for a complete stroke in **10–15 seconds**, with **15 seconds a
goal rather than a hard limit**, and now reports **49 full
pulley rotations** from closed to the reported full-open/high-friction position.
This supersedes the earlier15–20turn estimate. The user subsequently identified
**metal-on-metal contact at approximately the end of gear travel** as the cause
of sticking. The normal powered endpoint must be before this contact, with
enough clearance for stopping motion at the final drive speed. The exact limit
position and overrun remain to be established. Keep49turns as the observed
contact-position reference, not a command to run49turns into contact. The user
is measuring force near the beginning and end. The possible **10 lbf** hand-force estimate
is a provisional upper-bound case, not a measured net turning force: the loose
rope must be pulled down to obtain grip. That seating tension is separate from
the differential rope force that produces torque.

The prior recommendation of the 14 RPM motor is superseded for the new speed
requirement. The previous CAD and supplier files are preserved as T7, but they
are not a released design for this faster drive. The previous $326.57 basket is
historical pricing, not a quote for the required revision.

For the current 126 mm pulley and 50.8 mm tire:

- 49 turns in15seconds requires196pulleyRPM and **486.14 motor RPM under load**.
- 49 turns in10seconds requires294pulleyRPM and **729.21 motor RPM under load**.
- At a true differential rope force of 10 lbf, required shaft torque is
  **1.130 N·m**; required shaft output is **57.52 W** for15seconds or
  **86.28 W** for10seconds. This is a10lbf full-stroke sensitivity case, not a
  confirmed normal operating requirement. Electrical input would be higher and
  is not yet sized.
- At 5 lbf, those torque/power values halve. Force measurement can materially
  change the least expensive suitable motor and spring selection.
- At assumed friction0.4, true10lbf needs **111.2 N** normal force before reserve.
  T7's modeled59–85N would not transmit that load. This conclusion is conditional
  on net turning force actually being10lbf; do not confuse rope seating force
  with friction-wheel preload demand.

A candidate considered under the earlier15–20turn assumption was the
[ServoCity Saturn5303-2402-0071 via RobotShop](https://www.robotshop.com/products/servocity-5303-series-saturn-planetary-gear-motor-w-encoder-7121-260-rpm).
The supplier lists $57.99,24V,4.37N·m rated torque at213RPM and11A,
with a25% rated-load duty cycle. **It is too slow for the revised49turn target
with the current wheels**: even260RPM no-load would take about28seconds.
Its213RPM rated point would take about34seconds. These catalog numbers do not
qualify an installed stroke time or a drop-in fit.
Its8mmREXshaft,longer body and60A stall require a new mount/coupling and a
current-limited electrical design. Current at our lighter load would be lower
than the catalog rated-load current; it must be derived from performance data,
not silently assumed to be11A. The original2.08A supply and direct-switch wiring
have not been approved for it. A new motor,preload,axle/mount load and electrical
integration audit must precede any substitution or new fabrication release.

## Approximate force test with the loose rope

**Opening readings, 24 October:** the user reports 3 L to start opening,then just
barely over 1 L to keep it moving. Continuing the same added-water interpretation
gives approximately **6.61lbf/29.42N starting pull** and **slightly over
2.20lbf/9.81N running pull**. Opening from closed is inferred from the preceding
request. Starting torque at the current tire is **0.747N·m**; the running-torque
reference is **0.249N·m**, with actual reported demand slightly above that.
The 1 L value is not an exact measurement or a measured upper bound. No full-stroke
running maximum has been established, and closing running load remains unknown.

These readings supersede treating the 10 lbf sensitivity as ordinary continuous
demand. A candidate needs sufficient starting torque at low/zero speed and must
reach the target RPM at running torque; it does not have to produce the starting
torque at full running speed unless the mechanism actually demands it there.
The higher metal-contact release reading remains outside normal clear travel.

**Clear-travel reading, 24 October:** with metal contact eliminated, the user
reports movement starting near open at **2.7 L**. Taking this as extra water
under the preceding 1 L-per-bucket protocol gives approximately **5.95 lbf /
26.48 N**, or **0.673 N·m motor starting torque** at the current tire. Direction
is taken as closing from the preceding test. These interpretations were stated
to the user; added-versus-total wording was not repeated in the latest reading.
This is a normal clear-travel breakaway point, not a measured running force or
a verified full-travel maximum. The earlier 8.82 lbf reading remains separately
classified as release from metal contact.

**Confirmed differential reading,24October:** the user started with1L in each
bucket,then added4L to one bucket and the pulley started closing from the difficult
open position. Thus5L minus1L gives approximately **8.82lbf /39.23N starting pull**.
The user reports the initial1L per side supplied sufficient cord grip. This
corresponds to **0.996N·m motor start torque** at the current tire and2.471N·m at
the pulley outer radius. Equal empty-container masses are assumed to cancel;
freely hanging buckets without additional hand tension are assumed per the test
instructions. See the [measurement record](force_measurements.json).

The user then identified metal-on-metal contact as the cause of sticking.
Classify this as **breakaway to release end-of-travel contact**, not normal
clear-travel breakaway or running resistance. Preserve it as a contact-release
or recovery observation, but do not size a motor to push farther into contact.
The opening limit must operate before contact, accounting for stopping overrun.

This is one **breakaway** reading, not a measured running force or a complete load
envelope. Breakaway occurs at zero speed; do not label this reading alone as
proof of a continuous shaft-power requirement. The 10 lbf full-stroke calculation
remains a conservative provisional sensitivity case only. The later clear-travel
reading above supersedes the contact-release reading for the near-open operating
load. Opening sustained-motion demand is recorded above; closing sustained load
and other-position maxima remain pending. Cord grip from the 1 L baseline
does not measure the rubber drive tire's friction coefficient.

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

This is a quasi-static approximation, not a force-meter reading. Until the remaining tests,
retain10lbf as the conservative sensitivity case without treating it as confirmed.

Record the differential weight needed to start and maintain movement in each
direction near both closed and open. Test near the usable open position without
adding weight to force past the sharply stiff region. An intermediate position
is also useful because the maximum need not occur at an endpoint.

[Reproducible calculation](calculate.py) · [Results](calculations.json) ·
[Document and preserved-geometry checks](verification.json).
