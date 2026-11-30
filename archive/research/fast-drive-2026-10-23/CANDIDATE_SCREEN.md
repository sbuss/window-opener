# Motor screening after the water tests — 24 October 2026

The measured load makes a compact faster drive plausible. The user clarified
that **15 seconds is a goal, not a hard limit**. Prefer the compact option for
integration; a modest timing overrun alone does not justify a larger motor or
tire. No new numerical upper limit is inferred. This clarification does not
itself release a complete replacement basket. The old T7 motor, power supply,
22 AWG motor wiring and direct power-switch circuit remain superseded for the
10–15 second target. No fabrication files or native CAD were changed in this study.

The relevant measurements are approximately 3 L differential to start opening,
2.7 L to start closing near open without contact, and slightly over 1 L to keep
opening. These retain the stated continuing added-water interpretation. The
4 L reading releases metal contact and is excluded from ordinary travel. The
49-turn count locates the observed contact endpoint; powered opening must stop
before that position.

| Option | Catalog motor price | Wheel | Screening outcome |
|---|---:|---:|---|
| ServoCity 638284, 612 RPM HD, 12 V | $39.99 | Existing 2 in | Preferred compact integration candidate; modest timing overrun acceptable in principle, startup/thermal/electrical fit still to qualify |
| ServoCity 638282, 437 RPM HD, 12 V | $39.99 | Existing 2 in | About 16.7 seconds even unloaded, slower under load; retain only as an alternative if extra torque is useful |
| goBILDA 5202-2402-0014, 435 RPM, 12 V | $54.99 | Existing 2 in | About 16.8 seconds unloaded, slower under load; less attractive speed/cost than the compact candidate |
| goBILDA Saturn 5303-2402-0051, 360 RPM, 24 V | $59.99 | 3 in replacement | More torque reserve and lower power-wire current; requires new wheel clearance, motor mount, coupling and electrical integration |

Prices observed on manufacturer pages, before shipping/tax. They are motor-only
prices, not replacement-system totals. No exact larger-tire variant price or
stock claim is made here. goBILDA is already a supplier in the existing basket;
consolidation remains relevant when the configuration is selected.

## Compact candidate: 638284

The [manufacturer product page](https://www.servocity.com/612-rpm-hd-premium-planetary-gear-motor/)
and [specification sheet](https://www.servocity.com/content/spec_sheets/638284_612_rpm_hd_precision_planetary_gearmotor_-_specifications_2.pdf)
identify a 32 mm gearbox, 38 mm motor can, 85.6 ±0.5 mm body, and 18 ±0.1 mm
shaft with 6 mm nominal diameter (0/−0.03 mm). It is not a drop-in fit in the
existing 37 mm clamp. Use an appropriate stock 32 mm clamp if pursued. Retain
external axle bearings: the motor's stated radial-load limit is only 3.5 kgf,
which is below the existing spring contact load.

At the current 50.8 mm tire, the opening start measurement requires approximately
0.747 N·m. The catalog minimum stall torque is 1.569 N·m; this establishes a
cold catalog startup screen only. It is not a continuous torque allowance or
proof that the available supply/controller will start it hot. The gearbox's
rated torque tolerance is 0.981 N·m and momentary tolerance is 1.961 N·m.

Rated motor load is 0.2256 N·m at 540 ±54 RPM and 2 A. The just-over-1 L running
reading corresponds to slightly over 0.2491 N·m, already about 10% above that
rated-load torque. Short, infrequent strokes may make this workable, but the
supplier gives no overload duty curve to qualify it from paper alone. The
20 A maximum stall current is not an acceptable normal operating current.

Straight-line screening from the no-load/rated points gives:

| Assumed running differential | Nominal estimate | Paired low-speed endpoint sensitivity |
|---|---:|---:|
| 1 L reference, below reported actual demand | 13.69 s | 15.22 s |
| 1.2 L sensitivity | 14.12 s | 15.69 s |
| 1.5 L sensitivity | 14.80 s | 16.45 s |

These are constant-speed equivalents, excluding startup, stopping, tire slip,
wiring voltage loss and hot performance. The low-end calculation pairs both
published speed endpoints low; it is a sensitivity, not a guaranteed joint
motor curve. The 1.2 and 1.5 L figures are not user measurements. A motor can
therefore be a useful inexpensive prototype. Its tolerance crossing 15 seconds
is not a disqualifier under the clarified goal. Report an expected time range
instead of treating 15 seconds as a pass/fail threshold. Do not advertise the 612 RPM no-load number as installed speed.

The specified operating range ends at 60°C / 140°F. This matches the user's
estimated possible peak ambient, leaving no demonstrated allowance if the air
inside a sunlit enclosure is hotter. It does not establish successful operation
in that enclosure, and storage temperature is not an operating rating.

## Alternative with more reserve: 24 V Saturn plus 3 in tire

The [manufacturer product page](https://www.gobilda.com/5303-series-saturn-planetary-gear-motor-50-9-1-ratio-24mm-length-8mm-rex-shaft-360-rpm-3-3-5v-encoder/)
and [specification sheet](https://www.gobilda.com/content/spec_sheets/5303-2402-0051_spec-sheet.pdf)
list 3.128 N·m at 295 RPM / 11 A, with 360 RPM and 1.3 A unloaded at 24 V.
It has an 8 mm REX output; the existing 6-to-6 mm coupling is incompatible.
An appropriate stock REX-to-6 mm coupling would be required.

A 76.2 mm tire needs about 1.121 N·m to start opening and slightly over
0.3736 N·m to keep opening. Both are below the catalog rated torque. Linear
screening gives 13.80 seconds and 2.46 A at the 1 L reference, or 14.11 seconds
and 3.62 A at a hypothetical 2 L running load. These are estimates at nominal
terminal voltage and catalog conditions; they exclude acceleration, braking and
slip. The faster ratio itself still cannot meet the target with the old 2 in
wheel, even without load. Larger [AndyMark Stealth tires](https://andymark.com/products/stealth-and-sushi-wheels)
exist, including a 3 in Nub-bore version; their exact envelope and attachment
must be checked in revised CAD before release.

This is the stronger torque-reserve option, but not the smallest or cheapest
complete system by default. A 60 A stall source must not be connected through
the old direct-switch arrangement. Current limiting, controlled stopping and
a supply/wiring audit are required. Published performance is characterized at
21°C and may fall as temperature rises; the cited sheet does not qualify a
60°C ambient installation. Do not substitute a large cold torque margin for a
thermal check.

## Electrical consequences common to the faster candidates

The old 22 AWG, 20 ft route has a calculated hot out-and-back resistance of
about 1.28 ohms. Even an illustrative 2.5 A would lose roughly 3.2 V in that
wire alone. It cannot be silently retained when claiming the nominal speed.
Motor cable gauge, connectors, supply and current limiting must be matched
before a buying release. The wall switch can remain hold-to-run as a signal
input; it need not carry motor startup current.

The [Pololu G2 controller guide](https://www.pololu.com/docs/0J77/all) provides
one off-the-shelf route with adjustable hardware current limiting, braking,
analog control and directional limits, without needing an ESP board for the
manual first version. It is an integration candidate, not a selected BOM item.
A current limit caps torque but does not by itself stop a prolonged jam; the
control specification must also address a stalled motor while the user holds
the switch. Limits must trigger before contact with a verified stopping margin.

## Decision supported by this study

Do not order the old slow motor. **Prefer the compact 638284 with the existing
2 in tire for the next integration checks.** Preserve the current small tire
and avoid a larger enclosure solely to guarantee a 15-second stroke. The paper
estimates are roughly 14–16.5 seconds over the stated running-load and catalog
speed sensitivities, before installed wiring, startup, stopping and hot effects;
this is not a guaranteed installed range or a new user-specified maximum.

Complete the startup/current-limiting, short-cycle thermal, stock mount/coupling
fit and supply/wiring checks before changing the CAD and purchase package. A
modest timing overrun is acceptable in principle; lack of torque, excessive
heat or poor fit remain engineering concerns. Keep the Saturn/larger-tire path
as an alternative if those checks actually require it. Neither path is a
released complete fast-drive design yet. This is a completed catalog screen,
not a physical test.

Calculations and assumptions: [candidate_screen.json](candidate_screen.json).
Reproduce with [screen_candidates.py](screen_candidates.py). The two compact
motor sheets are archived in [sources](sources/638284_612rpm.pdf) with hashes in
the calculation record. Original T7 native and manufacturing exports remain
preserved and marked as superseded for the faster-drive requirement.
