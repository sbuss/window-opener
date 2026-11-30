# Rev I — load paths and the decision to retain three pipe clamps

**Rev I reduces the leverage that rocks the motor tray and removes redundant moving hardware. It remains a conditional stock-parts study: clamp grip, joint tolerances and spring preload are not qualified.**

## What changed

- Hinge-support spacing doubles from **32 to 64 mm**, by moving the rear support toward the motor. The spring clamp sits between them. The tire remains beyond the front support; the overhang is not eliminated.
- Two thin 40 × 40 × 2.5 mm grid plates become **stock 40 × 40 × 6 mm mounting blocks**, using their existing holes. Their outer outline is unchanged.
- One of the two closely spaced motor clamps, its two spacers and two screws are removed. One redundant rear hinge-shaft collar is removed. The two roller bearings and both hinge supports stay.
- A stock **4-inch shaft** replaces the 3-inch shaft. No shaft cutting. The front eye is retained axially by the front mount and one collar; the rear eye floats. Three stock jam nuts are now included to lock the threaded eyes.
- The motor, tire and 192 mm tray remain their catalog sizes. This reduces clutter and support loads; it does not shrink the entire assembly envelope.

## Force path

The pulley pushes on the tire with normal force **N** and tangential force **T**. Those loads pass through the wheel/Nub, 6 mm shaft, two bearing posts, motor tray, thick mounting blocks, two shaft clamps, common hinge shaft, rod-end eyes, pipe clamps and old operator housing. The housing and motor assembly continue to swivel together about the existing housing pivot. No new mount bridges that pivot or the output linkage.

The spring has a separate return path: moving tray → spring → fixed eye → third pipe clamp → housing. Its offset from the hinge produces the closing moment. Motor reaction torque closes through its clamp, tray, bearings and roller; it is **internal** to the complete carriage free body and must not be added again to tire traction.

On the whole old housing/pulley/motor assembly, the contact forces at tire and pulley are equal and opposite. Large individual hinge/clamp forces are local loads, not an additional equal-sized force at the old trunnion. Added weight and drive torque still need to be carried by the old mechanism.

## Static comparison

The comparison uses the user’s **estimated 5 lbf pull**, plus a chosen **10 lbf sensitivity case**. Neither is a measured peak. Other assumptions: tire friction coefficient 0.4, moving mass 1.2 kg, an approximate shared center of mass, modeled nominal crank angle 18°, centered contact across the two lips. The 395 mm tape circumference defines the assumed rope radius; actual rope engagement is deeper. Each row selects enough constant spring force for the less favorable drive direction, then checks both directions.

| Pull assumption | Revision | Required spring | Largest hinge-eye force | Isolated plate flex screen | Isolated rod flex screen |
|---|---|---:|---:|---:|---:|
| 5 lbf | H | 47.3 N | 155.6 N | 0.786 mm | 0.276 mm |
| 5 lbf | I | 49.2 N | 96.1 N | 0.037 mm | 0.144 mm |
| 10 lbf | H | 87.5 N | 317.0 N | 1.599 mm | 0.558 mm |
| 10 lbf | I | 90.9 N | 192.3 N | 0.075 mm | 0.294 mm |

At 5 lbf, peak hinge force falls **38.3%**. At 10 lbf it falls **39.3%**. These are static reaction-force reductions, not measured stiffness or strength improvements.

The isolated flex estimates explain the design direction. They are **not predictions of tire displacement** and must not be added together as assembly deflection. The plate screen assumes a 32 mm cantilever, 40 mm width, 50% effective section and aluminum E = 69 GPa. The threaded-eye screen assumes steel E = 200 GPa, an equivalent 7.7 mm root diameter and a perfectly fixed boss. Holes, bolted-joint slip, actual rod geometry, welds and clamp/liner compliance are not resolved. No yield or fatigue safety factor is established.

## How it can twist or rock

**Fore-and-aft rocking:** tire force beyond the front hinge support creates a couple. With only 32 mm between supports, large opposing hinge reactions were required. Doubling the spacing reduces those reactions. Deleting either hinge support would leave a much more demanding cantilever.

**Sideways flex and tray twist:** the former thin upright plates and long threaded eyes bend out of plane. The 6 mm blocks address the first weak feature. The open, perforated tray can still twist; this rigid-body calculation does not claim to resolve that compliance. Rod threads, eye clearance and the pipe-clamp bosses are now important remaining uncertainties.

**Roll around the housing:** all three pipe clamps rely on friction against the old tube. Three clamps do not create a positive anti-rotation key. In the nominal 5 lbf case, one Rev I clamp sees about **5.0 N·m**, even though the net mounting torque is only about **1.4 N·m**. In the nominal 10 lbf case that individual clamp demand reaches **10.3 N·m**. Opposing local torques explain the difference. The pipe-hanger’s static suspension rating cannot establish this capacity.

**Reversal changes tire pressure:** in Rev I the normal-force lever arm is 54.1 mm and the traction lever arm is 21.2 mm in magnitude. At the nominal 5 lbf assumption, fixed spring tension produces about **54–71 N** of contact force across the two directions. At 10 lbf, it is about **109–143 N**. Moving the hinge to roller-center height does not eliminate this effect.

**Axial walking:** the broad tire overhangs the pulley only **1.59 mm per side nominally**. The front hinge eye has 0.6 mm modeled clearance on each side; that permits roughly 1.2 mm total endplay before considering wear, collar setting, rim rounding or shaft/coupler alignment. This uses a meaningful part of the tread margin. Fit and axial location must be checked on actual parts; the tire should stay centered through reversal and full window travel.

## Sensitivity and the spring problem

Rev I was also checked at 0.8–1.5 kg assumed moving mass, three modeled housing poses, and contact shifted ±11 mm toward either pulley lip. A single calculated preload is retained throughout each row; it is not retuned between directions/poses. Friction coefficients below are scenarios, not measured rubber properties.

| Pull | Assumed friction | Required fixed preload | Largest hinge-eye force | Largest individual clamp torque | Below spring’s published 78.5 N maximum? |
|---|---:|---:|---:|---:|---|
| 5 lbf | 0.3 | 63.1 N | 141.1 N | 7.5 N·m | Yes, force-at-length still unknown |
| 5 lbf | 0.4 | 51.1 N | 117.3 N | 6.4 N·m | Yes, force-at-length still unknown |
| 5 lbf | 0.6 | 39.1 N | 94.0 N | 5.3 N·m | Yes, force-at-length still unknown |
| 10 lbf | 0.3 | 116.9 N | 273.8 N | 14.7 N·m | **No** |
| 10 lbf | 0.4 | 92.8 N | 226.2 N | 12.5 N·m | **No** |
| 10 lbf | 0.6 | 68.8 N | 179.7 N | 10.3 N·m | Yes, force-at-length still unknown |

The [2915-0001-0002 spring](https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/) is only a trial placeholder. Its modeled span is 65.39–76.79 mm over the release range. The catalog maximum of 8 kgf (78.45 N) is not its force at those lengths or a spring rate. At the doubled pull and friction 0.4, about **93 N** is required across the sampled sensitivities: this spring does not meet that case. Do not stretch it past its rating to compensate. A replacement requires a published rate/initial tension or a measured force curve at the installed and released lengths; an arbitrary stronger spring can overload the old housing or bearing supports.

For context, 12.5 N·m at one clamp would require about **3.0 kN total contact-normal force** if clamp friction were 0.3 and the effective radius were 13.69 mm: P ≥ M/(μr). This is a friction screen, not a required bolt preload or permission to tighten to that load. Painted-tube condition, EPDM creep, cap-nut weld strength and actual clamp geometry remain unverified.

## Why retain the third clamp?

It provides spring leverage, while the other two support the hinge. Attaching the spring on the hinge axis produces zero closing moment. Reusing the nearby rod shank with a collar brings the anchor toward the axis, increasing required spring force; reaching a useful position needs an offset bracket and more fasteners. The checked stock alternatives have not reduced both bulk and load. The pipe clamp’s quick-closing screw also lacks a documented spare mounting interface. Removing it or using it as a new anchor would compromise the stock assembly assumption.

A single motor clamp is a more defensible deletion: the roller is supported by two separate bearings and a flexible coupling, so the gearbox clamp primarily carries motor torque and weight. At the 1.353 N·m rated motor torque, a 32 mm foot spacing implies a torque couple of about **42 N** at each foot, before weight and eccentricity. Motor-to-clamp friction and screw seating remain physical checks. No wheel preload is intentionally carried by the motor’s output bearing.

## Stock-parts status and validation

All specified metal profiles, shafts, mounts, eyes, spacers, washers and screws are catalog items; no new holes, cut rods or fabricated brackets are specified. The 6 mm mounting blocks use [original supplier STEP geometry](https://www.servocity.com/1222-series-flat-pattern-mount-1-1/). The pipe clamps and rod ends remain catalog-dimensioned envelopes, and spring-anchor capture is not yet physically proven. See the [parts audit](PARTS_LIST.md). This is not an installation-ready shopping release.

The force and moment sums are asserted in the [analysis source](research/analyze_load_paths.py), including the individual clamp torques and the spring’s equal/opposite reactions. Full inputs and outputs are saved in [JSON](output/load_path_analysis.json). The [CAD verification report](output/verification.json) covers native/STEP integrity, stock hole probes and sampled motion clearances. Those checks do not establish load capacity.
