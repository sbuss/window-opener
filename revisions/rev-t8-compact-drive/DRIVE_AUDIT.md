# T8.1 drive, traction and heat audit

The selected motor remains ServoCity 638282, 12 V / 437 RPM. Its published rated point is **0.314 N·m, 389 RPM, 2 A**. Minimum stall torque is 2.157 N·m and maximum stall current is 20 A; those are separate catalog limits, not a measured motor curve. Gearbox rated torque is 0.981 N·m. Brief starting torque and continuous rated torque are different limits.

[Measurement and correction audit](MEASUREMENT_TORQUE_AUDIT.md) · [Calculation results](output/drive_checks.json) · [Motor drawing](../../research/fast-drive-2026-10-23/sources/638282_437rpm.pdf) · [Manual circuit](../../controls/manual-m2/README.md)

## Bucket tests and torque

The 1 L baseline in each bucket cancels in differential torque; it supplies rope grip. Equal empty bucket masses are assumed. Later water readings are interpreted as extra water under that procedure. The test already includes friction in the old screw mechanism: do not add its efficiency loss a second time.

Using the full 63 mm pulley radius is conservative because the rope center runs inside the groove. Its exact effective radius was not measured. Tire torque below uses the unloaded 25.4 mm tire radius and excludes additional new-drive losses.

| Test | Differential pull | Pulley torque | Motor/tire torque |
|---|---:|---:|---:|
| Opening breakaway, 3 L extra | 29.42 N | 1.853 N·m | 0.747 N·m |
| Closing breakaway without metal contact, 2.7 L | 26.48 N | 1.668 N·m | 0.673 N·m |
| 1 L running reference | 9.81 N | 0.618 N·m | 0.249 N·m |
| Abnormal metal-contact release, 4 L | 39.23 N | 2.471 N·m | 0.996 N·m |

Actual reported running force is **just over** 1 L, not exactly 1 L and not a measured whole-stroke maximum. Set the open limit before metal contact. The abnormal 4 L case is excluded from normal operation.

## Is 26% reserve sufficient?

At the 1 L reference, rated torque divided by required torque is 1.260: **26% reserve**. That is a reasonable prototype selection for brief, attended strokes; it is not evidence that a larger motor is necessary. Starting demand is 2.38 times rated running torque and is brief. It remains below the gearbox torque rating; startup capability still needs confirmation at the available voltage/current limit.

The uncertain running load and new bearing/tire losses affect that reserve:

| Assumed case | Required torque | Reserve above demand |
|---|---:|---:|
| 1 L, no added loss | 0.249 N·m | 26.0% |
| 1.1 L, 95% external drive efficiency | 0.288 N·m | 8.8% |
| 1.2 L, 90% external drive efficiency | 0.332 N·m | −5.5% |

These are sensitivity cases, not measured losses. A smaller actual rope radius improves reserve: at an illustrative 54 mm radius the 1 L case has 47% reserve. Extra tire normal force may also increase old-mechanism bearing friction compared with the bucket test. Retain the motor for the attended prototype, then check running current, reliable full-stroke starts and temperature. An above-rated sensitivity is explicitly flagged, not silently treated as a passing duty point.

## Speed, wire loss and startup

The diameter ratio is 126/50.8 = 2.4803, so 49 pulley revolutions require 121.54 tire revolutions. Independent work calculations agree at 190.21 J for the 1 L / outer-radius reference. Forty feet of 16 AWG power conductors have about 0.186 Ω resistance at 60°C. Timing sensitivities include six additional feet of conductor and 0.05 Ω allowance for driver, fuse and contacts; these allowances are not guaranteed installation maxima.

Corrected first-order motor speed scales the no-load intercept with voltage, then subtracts the torque-dependent speed drop. It predicts **19.1 seconds nominal**, 23.4 seconds at low catalog speeds / 11.4 V supply and cross-bound current. The 1.2 L / 10% loss low case predicts 24.8 seconds and exceeds continuous rated torque. Thus **about 19–25 seconds across the stated steady-speed cases**, not guaranteed travel time. Startup, braking and slip are not included; the powered endpoint must also precede the full 49-turn metal-contact position.

Local no-load/rated interpolation gives about 1.69 A running and 4.04 A opening startup. Interpolation between separate maximum no-load/current and minimum-stall-torque endpoints gives 7.27 A startup as a sensitivity. The old 7.45 A expression double-counted the no-load offset at stall. These endpoints do not establish an exact current curve. The 8.5 A supply and approximate 8 A chopping setting require bench verification; chopping is not a jam shutoff.

## Traction and structural demand

Nominal spring length is 21 mm: 12 mm compression and 154.8 N spring force. The static sweep gives 73.05–102.56 N normal force at nominal pitch, with assumed mass/CG and hot spring-rate sensitivity. The worst sampled starting case requires friction coefficient **0.403 with no reserve**. At coefficient 0.5 it has about 24% traction reserve; at 0.4 it is slightly short. Clean aged rim/tire friction is not published. The tire bridges both pulley lips and cannot enter the 9.93 mm groove.

Load path: tire → stock hub and 6 mm axle → purchased bearing cartridge → stock floor clamp → formed base → rear stock hinge and front spring → attachment plates/U-bolt → existing operator. ASA carries no drive load. Separate wheel bearings remain because the motor radial limit is only 3.5 kgf.

The corrected static audit uses the actual 3 mm hinge pin / 12 mm moving-knuckle center span, actual extended rear bend and 52.4 mm tire contact height above the floor. It gives 129.1 MPa rear-bend gross K2 stress and 554 N bearing-bolt uplift demand. These replace 122.5 MPa / 480 N inherited screens. The 53 N contingency sweep gives 872 N equivalent knuckle reaction and 10.3 N·m rear-hinge moment. This is a demand calculation, not a pin strength or hinge capacity certification. GN237 room-temperature guide values (1000 N FR0, 800 N FR90, 500 N axial) do not certify that combined wrench. Actual clamp retention, hinge behavior and conduit reaction require the assembly trial. [Load results](output/load_checks.json)

## Heat

The motor operating ambient limit is **60°C / 140°F**. A 140°F room leaves no allowance for solar-heated internal air. Supply and driver stay shaded at the wall; the supply's full-power ambient limit at 100 VAC is 40°C, followed by derating.

The previous 161 J / 1.7°C estimate counted winding I²R only. It must not be read as total motor heating. The corrected energy balance subtracts shaft output from electrical input, including modeled brush, no-load and gearbox losses. For a deliberately extended 30-second run plus 0.5-second startup input allowance:

| Case | Estimated total heat | Uniform bulk rise at assumed 211 g | At catalog 330 g |
|---|---:|---:|---:|
| Nominal reference | 342 J | 3.6°C | 2.3°C |
| Highest stated sensitivity | 840 J | 8.8°C | 5.7°C |

Heat capacity 450 J/kg·K and participating masses are assumptions. Neither result bounds winding hotspots or establishes duty rating. The catalog drawing gives 330±20 g assembly mass; the former 211 g was a conservative assumed participating mass, not motor weight.

Solar screening with assumed 600 W/m² transmitted irradiance, 0.017 m² projected area and white absorptivity 0.3 gives 3.06 W absorption. Assumed convection 5 W/m²·K over 0.05 m² suggests about 12°C solar-only rise; dark absorptivity 0.9 gives about 37°C. This is a comparison, not a measured room prediction. Use light ASA and shade. Log case and internal-air temperature in hot soak and representative cycles. Initial commissioning criterion: both below 55°C and at least 60 seconds rest after a full stroke. This is an engineering trial criterion, not automatic protection or a qualified hot-weather operating rating.
