# Thermal engineering audit — 2026-10-15

Packaging/harness update: [Rev C system design](../rev-c/SYSTEM_DESIGN.md) supersedes the two head glands and documents the wall controls. The Rev B protection core and original thermal evidence remain retained.
**Result: calculations and primary-data checks completed; hot-operation release remains held.** No physical heat test was performed. The 50°C room / 70°C sun-heated mechanical cases are design assumptions, not site measurements. The present motor and black 60A tire do not have the manufacturer thermal/duty data needed to approve either case. Temperature-fault logic cannot create a missing component rating.

The useful design changes from this audit are specific: use 105°C motor/sensor cable, a documented-temperature external supply, a documented-temperature stock control box, and separate board/motor protection sensing. The Q7 BOM now incorporates the cable, supply, stock control-box and sensor selections below. Both motor-housing gland entries are modeled and checked. These are documented design substitutions, not purchased/bench-qualified parts; schematic and thermal validation remain.

Evidence: [primary source ledger](../../research/thermal-audit-2026-10-15/SOURCES.md), [reproducible calculator](../../research/thermal-audit-2026-10-15/calculate.py), [all calculated cases](../../research/thermal-audit-2026-10-15/CALCULATIONS.md), [machine-readable results](../../research/thermal-audit-2026-10-15/results.json). Re-run with `python3 research/thermal-audit-2026-10-15/calculate.py`. The script's assertions check arithmetic/consistency; they do not constitute a hot-box test.

## Component screening against the two assumed temperatures

“Range passes” below means that the stated component temperature is inside documented material/device limits. It does not establish its installed temperature, life, traction or whole-board rating.

| Exact selected part | Primary thermal evidence | 50°C / 70°C result |
|---|---|---|
| E-S 37SG-3530-270K-EN 12 V motor/gearbox | Electrical drawing only; no ambient, duty, winding, gearbox/lubricant limit or thermal impedance | **HOLD / HOLD.** No invented 60/80/100°C motor rating. |
| AndyMark am-3156_Blk, 2 inch, 60A | TPU tread/polycarbonate hub; no grade-specific temperature, UV, hot-creep or compression-set limit | **HOLD / HOLD.** “TPU” and 60A are not service-temperature ratings. |
| igus QFM-0608-03, iglide Q | 135°C long-term, 155°C short-term; positive axial retention from 50°C | Range passes / range passes **with capture**. Existing flange plus screw-head/bridge capture is addressed below. |
| SMB F626-2RS | Steel cage/rings; supplier rubber seals ≤110°C; standard SRL grease −50…150°C | Material range passes / passes, at least 40 K below seal limit at 70°C, subject to actual grease and hot fit. |
| Adafruit 3190 / TI DRV8871 | IC ambient ≤125°C, junction ≤150°C; carrier has no hot ambient derating curve | IC range passes / passes; **installed thermal margin is conditional**, calculated below. |
| Adafruit 4739 / MPM3610 | Recommended junction ≤125°C; reference four-layer θJA 46 K/W | Conditional / conditional; 1.2 A product headline is not a hot-box continuous rating. |
| Seeed XIAO ESP32-C3 | Published board working range −40…85°C | Range passes / passes with only 15 K at 70°C before enclosed-air rise; 70°C enclosure operation rejected by the smaller-box model. |
| Adafruit 904 / INA219 | IC −40…125°C; 0.1 Ω shunt | IC range passes / passes; exact breakout shunt/connector derating remains separate. |
| Panasonic EEU-FR1E471 | −40…105°C; exact part 6000 h endurance, 1.29 A RMS at 100 kHz/105°C | Range passes / passes before ripple/hot-spot rise. Larger FR variants' endurance is not this part's rating. |
| Alpha 1172C / Adafruit 2976 | 80°C product insulation rating; Alpha CM/CMG use 75°C | Range passes at 50°C; **poor margin at 70°C**, replace in hot motor run. |
| Hammond 1591XXEGY / Adafruit 352 supply | No numeric service-temperature/derating limit found for these exact products | **Unqualified**; proposed documented alternatives below. |
| Walraven CR3379028 / E30 Heyco 2713 | Current clamp selected dimensionally; exact EPDM service-temperature rating not established; plug standard nylon is cataloged 85°C in existing interface audit | Clamp HOLD; plug has 15 K material range margin at 70°C, no UV/ingress life claim. |

Small connector, button, heat-shrink and generic-diode identities are not completely specified. The IC table does not close their missing whole-product ratings. Exact unresolved items are identified in the source ledger.

## Motor heat and stall energy actually calculated

The exact E-S drawing distinguishes **18.5 rpm no load from 14 rpm rated load**. At 13.8 kgf·cm = 1.3533 N·m and 14 rpm:

`Pinput = 12 × 0.48 = 5.760 W`

`Pshaft = torque × 2π × rpm / 60 = 1.984 W`

`Pmotor+gearbox loss = 3.776 W`.

This is a useful combined heat balance at the published rated point, not a measured winding loss. For an assumed overall thermal resistance of 5 / 10 / 20 K/W, it would imply 18.9 / 37.8 / 75.5 K steady temperature rise above the local thermal surroundings. At a 70°C enclosure, even the 5 K/W case implies about 89°C. **The actual thermal resistance and allowable winding/gearbox temperature are unknown**, so these sensitivity values cannot supply a pass or a safe run time. At a chosen allowable rise of 10 K, the heat path would have to be ≤2.65 K/W at this rated point; that performance has not been established.

Stationary input can approach `12 × 1.6 = 19.2 W` before wiring/driver losses. A 0.3 / 0.65 / 1.0 s energized stall deposits up to 5.76 / 12.48 / 19.2 J; 60 s would deposit 1152 J. These are bounding electrical-energy cases, **not a verified controller cutoff time or a permissible stall**. With an illustrative 20°C effective terminal resistance of 7.5 Ω and copper coefficient 0.00393/K, stall current falls to about 1.43 A at 50°C and 1.34 A at 70°C. Lower hot stall current does not imply a cool winding. The drawing does not establish its reference winding temperature or brush resistance, so this is sensitivity analysis only.

The 2 A driver limit/fuse exceeds the motor's stall current. Fast current/time protection, independent travel timeout and no automatic retry remain necessary in addition to the slow case sensor. No thermal thermostat/cutoff SKU can be correctly selected without the motor limit and mounting data.

A suggested ServoCity 638222 alternative was screened and rejected: its primary page supplies 1.961 N·m **stall**, not rated torque, and warns about gear damage on stall. The E-S rated load would be 69% of this motor's stall torque. A linear torque/speed/current screening gives 0.922 A, 6.2 rpm and about 10.2 W combined loss there. Its 60°C value appears only on a reseller page; the primary page does not provide it. A Portescap 35NT2R82 family has primary 85°C ambient/100°C rotor data, but requires a selected winding, compatible gearbox, electrical review and different CAD. Neither is presented as a qualified Q6 replacement.

## Closed control-box calculation

The calculator includes both boxes. Its deliberately explicit assumptions are: shaded mounting, no solar heat; total 5 V branch load **≤0.25 A continuous**, no battery/USB charging; 85% buck efficiency; 0.10 W other reserve; DRV8871 hot path resistance 1.10 Ω plus its 0.12 W maximum operating supply power; INA219 shunt heating. The 1.10 Ω screening resistance is the datasheet 25°C summed maxima scaled by about 1.6 from its typical temperature graph, rounded upward. This is not a guaranteed hot maximum.

For each box, five faces exchange heat; the rear wall is excluded. Assumed inside/outside convection coefficients 2/3 W/m²K, 3 mm plastic wall and 0.2 W/mK conductivity give 14.29 K/W for the existing box and 7.63 K/W for the proposed larger box. No radiant cooling or mounting/cable conduction is credited. A second 4/6 W/m²K case is also saved. These are screening models; stagnant pockets, board stacking or inadequate clearance can be worse.

| Box, at 50°C external ambient | Continuous motor current | Total box heat | Calculated internal air | Driver junction for assumed 80 / 120 K/W | Buck junction at assumed 160 K/W |
|---|---:|---:|---:|---:|---:|
| Existing 1591XXEGY | 0.48 A | 1.967 W | 78.1°C | 108.0 / 122.9°C | 113.4°C |
| Existing 1591XXEGY | 0.70 A | 2.279 W | 82.6°C | 135.3 / 161.6°C | 117.9°C |
| Proposed 1554V2GY | 0.48 A | 1.967 W | 65.0°C | 94.9 / 109.8°C | 100.3°C |
| Proposed 1554V2GY | 0.70 A | 2.279 W | 67.4°C | 120.1 / 146.5°C | 102.7°C |

The 80/120 K/W breakout values and 160 K/W regulator value are **assumed sensitivity values**, not measured carrier thermal resistances. TI's 41.1 K/W and MPS's 46 K/W apply to their reference boards. A 125°C driver junction is used as a design screening ceiling below its 150°C limit. The existing box is marginal at normal current and fails the 0.70 A continuous screening case. The larger box materially improves margin. At 70°C external ambient, normal-current predicted air is 98.1°C in the old box and approximately 85.0°C in the new box: that location is not approved for these electronics. Maintain shade and the 50°C target.

The 0.70 A row evaluates heat if high current persisted; it is not an allowable normal operating current. Continuous-stall rows in the JSON intentionally fail; values beyond ratings are required heat-budget temperatures, not actual-temperature predictions after thermal shutdown or damage. The regulator's assumed 0.221 W conversion loss has usable margin at the 0.25 A logic budget. Increasing that budget requires rerunning the model. A fan cannot cool below ambient.

## Cable, capacitor and mechanical checks

At 70°C, Alpha's 22 AWG pair has calculated loop resistance 0.12797 Ω per one-way meter (using its 20°C DCR and the copper coefficient). At 0.48 A: 0.0295 W/m heat and 0.0614 V/m drop. At 1.6 A: 0.3276 W/m and 0.2048 V/m. In an isolated-cable, h = 3 W/m²K sensitivity case, the original 4.17 mm jacket rises about 8.3 K in indefinite stall, leaving little of its 80°C margin and exceeding a 75°C cable-use limit. Conductor-to-jacket gradients, bundled routing, hot contact and sun are not included. This supports replacement with 105°C cable; it does not qualify indefinite stall or a cable touching the hot motor can.

For the exact Panasonic capacitor, `Iripple² × 0.043 Ω` gives 0.0099 W at an assumed 0.48 A RMS ripple, or 0.110 W at 1.6 A. The impedance is a 20°C/100 kHz value used for sensitivity, not a measured hot ESR. The 0.48 A example is 37% of its 100 kHz/105°C ripple rating. Actual ripple spectrum, regeneration voltage and proximity to the driver still govern; full-speed DC motor current is not automatically capacitor RMS ripple. Keep the capacitor away from hot ICs and confirm its case ≤105°C and VM peaks <25 V. Its 6000 h rating is endurance under specified test conditions, not a 6000 h whole-system life estimate.

Using the existing audit's assumed CTEs, uniform 20→70°C heating adds 0.01102 mm clearance at the 19 mm aluminum/steel bearing seat. A 19H7 bore and P0 bearing OD give 0…0.030 mm room-temperature nominal tolerance clearance, increasing to 0.011…0.041 mm hot. That helps prevent clamping but increases looseness; it is not positive bearing retention. A 6 mm stainless shaft at assumed CTE 17.3 × 10⁻⁶/K versus steel rings at 12 × 10⁻⁶/K consumes 0.00159 mm clearance over the same rise. Actual shaft diameter/grade and bearing clearance remain unknown. The 15 mm axial differential magnitude is 0.0087 mm; from 0.10 mm minimum specified float, a conservative subtraction still leaves 0.0913 mm in this uniform-temperature case. Gradients and stack tolerances are separate.

The Q bushing's flange (12 mm OD) and retained 10 mm screw head overlap the 6 mm bore annulus, so its existing capture can supply the axial-retention function required above 50°C; do not rely on press fit alone. With nominal 0.30 mm axial space and only 2 mm cylindrical support, outward capture travel must stay ≤0.30 mm, leaving ≥1.70 mm support. Uniform heating of a 3 mm Q bushing versus a 10 mm steel shoulder consumes only about 0.0015 mm of nominal endplay. This nominal capture/expansion screening passes; purchased tolerances, head position, flange condition and load remain inspection gates. Do not estimate installed Q bore clearance by unconstrained polymer expansion alone.

## Concrete thermal selections

| Function | Thermal selection | Integration condition |
|---|---|---|
| Motor cable | Alpha **5102C**, 2 × 22 AWG, shielded, 105°C, sunlight resistant | OD 4.978 mm nominal / 5.232 mm max fits 3.5–7 mm gland. Allow ≥52.3 mm bend radius using max OD. Verify actual 105°C marking and field length; shield termination/strain relief to be designed. |
| Sensor cable | Alpha **5103C**, 3 × 22 AWG, shielded, 105°C, sunlight resistant | Separate run and entry. OD 5.182 / 5.436 mm; bend radius ≥54.4 mm. Existing two-wire motor cable cannot carry powered sensor plus motor. Q7 now models and checks a separate second gland/hole; external bend radius and installed sensor cable still require verification. |
| External 12 V supply | Mean Well **GST60A12-P1J**, 12 V/5 A, −30…70°C | Visually checked primary derating graph: 5 A through 50°C, 2.5 A at 70°C horizontal. Calculated motor-stall + logic/reserve budget 1.731 A fits both. Prefer outside hot room; use listed grounded C13 cord for its C14 inlet. 5.5/2.1 mm center-positive output matches intended jack size; verify delivered polarity/connector rating. |
| Separate stock box | Hammond **1554V2GY**, solid gray UV-stabilized polycarbonate, −40…110°C | Larger 240 × 160 × 91 mm stock box; new board/drilling layout required. Keep in shade. Do not substitute ABS 1554VGY. This clears a material-rating gap and improves assumed surface heat dissipation; it does not qualify all enclosed parts. |
| Equipment sensors | Two genuine ADI **DS18B20+**, TO-92, externally powered at 3.3 V | One thermally coupled to motor can; one at correlated board hot spot. −55…125°C; ±0.5°C over −10…85°C, ±1°C to 100°C. Electrically insulate leads; select attachment material with documented ≥105°C service rating. No generic waterproof probe cable rating is assumed. |
| Sensor interface | ADI **DS2482S-100+**, SO-8, I2C-to-1-Wire bridge, −40…85°C | 3.3 V local I2C, address 0x18 with address pins grounded; 100 nF bypass. Saves MCU pins and keeps I2C inside the box. Standard-speed 1-Wire only. Both sensor ROM IDs fixed during commissioning. |

For DS2482, total bus capacitance must remain ≤1 nF. Sensor cable's 206.7 pF/m ground capacitance plus 100 pF allowance gives a capacitance-only length bound of 4.35 m. **Specify ≤3 m provisionally**, with board sensor stub ≤50 mm; use a longer installation only after rise-time/noise checks or a redesigned line driver. A cable-length formula alone is not an EMC qualification. Keep motor and sensor runs separated, shield grounded at controller, motor sensor externally powered with local 100 nF bypass. The 3.3 V supply-drop budget is negligible at sensor current; check 1-Wire waveform and transient protection with the motor switching.

Use 11-bit conversions (≤375 ms), request every 500 ms, and mark data fresh only after a completed conversion and valid scratchpad CRC from the assigned ROM. Do not refresh timestamps from a cached value. Detect missing/shorted bus, wrong sensor, bridge reset, invalid data and missed completion. Reinitialize after power loss and require a completed conversion before enabling motion; the power-on 85°C scratchpad value is not a fresh measurement. Configure volatile resolution after startup without repeated hot EEPROM writes. Firmware acquisition must be asynchronous so the watchdog/control loop keeps running. A 1000 ms completed-sample age limit is compatible with this schedule.

## Release decision and unavoidable physical data

The completed analysis supports the cable/supply/box changes and the sensing architecture. It does **not** release a hot-running mechanism. The motor and tire lack primary application limits; installed module heat paths, worst site temperature, real current/travel/duty, hot tire grip/creep and sensor attachment lag cannot be determined from CAD or these datasheets.

Before commissioning, obtain motor/gearbox duty and allowable temperatures (or finish a rated replacement design); establish tire suitability; instrument the closed assembly at 50°C and the mechanical assembly at the actual solar condition, using independent reference sensors at ICs, motor case and winding correlation as available. Measure normal/hot starts, repeated travel and a controlled jam energy/cutoff. Record board-sensor-to-driver/regulator/XIAO and motor-sensor-to-winding offsets and lag. A single board sensor only protects multiple hot spots once those offsets are bounded; otherwise add sensors.

Set each trip at or below the weakest applicable limit minus measured hot-spot offset, sensor error, lag allowance and engineering margin. Reset must have lower temperature plus fresh local acknowledgement. There are no approved numeric trip/reset temperatures yet, and 50/70°C are not automatic setpoints. The controller must remain uncommissioned until these inputs exist. Record results in the released model's version history as **analytical screening passed / physical qualification incomplete**, rather than “heat tested.”
