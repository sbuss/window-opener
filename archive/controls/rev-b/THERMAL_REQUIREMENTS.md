# Sunroom thermal requirements — 2026-10-15

Packaging/harness update: [Rev C system design](../rev-c/SYSTEM_DESIGN.md) supersedes the two head glands and documents the wall controls. The Rev B protection core and original thermal evidence remain retained.
**Status: design requirements, not a qualified operating rating.** User reports ambient above 100°F (37.8°C). The actual maximum, solar heating, motor temperature rise and duty cycle have not been measured. The portable core now implements two-sensor temperature protection and passes host tests; embedded adapters and electrical validation remain. [Completed calculations and selections](THERMAL_AUDIT.md) provide the heat budget.

## Design envelope

- Use **50°C / 122°F ambient** as a provisional design target for component selection and enclosed-board testing. This is an allowance above the reported temperature, not a measured maximum.
- Evaluate the exposed mechanical assembly at **70°C / 158°F** as a provisional solar-heating sensitivity case. Do not infer that its surface cannot get hotter or that all its components can operate at that temperature. Add motor self-heating separately.
- Preserve the light/silver exterior preference. Place the separate electronics box in shade; locate the power supply outside the hot sunroom where practical. Do not assume ventilation can cool below ambient. Dust protection, humidity/condensation and service access remain requirements.

## Parts and fits to qualify

| Area | Required evidence before release |
|---|---|
| Motor and gearbox | Manufacturer ambient/duty limits, winding/gearbox temperature limits and lubricant specification; hot start, full-travel and repeated-operation measurements. Motor-case temperature is a proxy with lag, not a winding measurement. |
| Tire, bushings, bearing seals/grease, clamp liner and plug | Exact purchased material temperature/UV ratings; hot creep, grip, tire deformation and bearing rotation/endplay checks. |
| Bearing seats and pivots | Check hot and cold tolerance extremes, including temperature gradients and purchased tolerances. The existing 20→70°C calculation gives 0.01102 mm extra diametral clearance at a 19 mm aluminum/steel seat and 0.0087 mm differential growth over 15 mm; this is sensitivity analysis only. |
| Driver and regulator | Use the actual breakout/carrier copper, enclosure and duty cycle to establish temperature rise and current derating. Chip ambient/junction ratings and thermal shutdown are not whole-board ratings or normal control setpoints. |
| Logic, sensors and connectors | Select documented operating ratings with headroom above measured local temperatures. Seeed lists the XIAO ESP32-C3 working range as −40…85°C; that does not qualify the rest of this assembly. |
| Supply, cable and capacitors | Verify the exact supply's ambient derating and cable insulation limits. Prefer 105°C-rated electrolytics, with ripple/life checked at actual temperature; this alone does not qualify a module containing other parts. |

## Required local thermal protection

The room-temperature sensor used for 75°F-open / 70°F-close automation is separate from equipment protection. Provide temperature measurement near the driver/regulator hot spot **and at the remote motor case**. A sensor in the shaded control box cannot protect a sun-heated motor. Two genuine DS18B20+ sensors and a3.3V DS2482S-100+ bridge are selected. Separate105°C Alpha5102C/5103C cables and two modeled motor glands provide independent motor/sensor entries. Board schematic, cable noise checks and physical sensor mounting/correlation remain.

Before commissioning, establish separate board and motor trip limits from the weakest applicable component rating, measured sensor-to-hot-spot offset, sensor error and transient lag, with margin. Do not use 50°C or 70°C automatically as shutdown settings. The controller must:

1. Require valid, fresh readings from both protection sensors before enabling movement; disconnected, stale or implausible readings inhibit motion and latch a fault.
2. Remove both direction commands on overtemperature, cancel pending motion, disable Auto and request persistent fault storage. Retain the independent current, runtime and watchdog protections; a case sensor alone is too slow for a stall.
3. Require cooling below separately qualified reset thresholds and a fresh local acknowledgement before rearming. Cooling, a reboot or a Home Assistant command must not restart movement.
4. Report which sensor caused the fault. Thermal protection takes precedence over the room's request to open for cooling.

The schematic must also review an independent motor thermal cutoff if the motor lacks suitable internal protection. Its rating, attachment and wiring must be selected from motor data; no unqualified thermostat is added to the purchase list.

## Verification to complete

Test the closed electronics box at the design ambient with Wi-Fi active and maximum allowed motor duty. Log motor case, enclosure, board hot spots and supply temperatures through steady operation and cooldown. Check starts at hot soak, repeated full travel, sensor failures, threshold boundaries, shutdown latency and reset behavior. Correlate case/board sensors to protected hot spots. Inspect hot mechanical grip, bearing freedom and tire contact. Revise the envelope if site measurements exceed it.

The updated BOM selects Hammond1554V2GY, MeanWellGST60A12-P1J, Alpha5102C/5103C, DS18B20+ and DS2482S-100+. The portable logic enforces fresh readings and latched thermal faults; commissioned trip/reset thresholds remain unset. No fan or independent motor cutoff is selected. Sensor adapters/wiring, schematic integration and physical hot-soak validation remain outstanding.

## Primary sources

- [Seeed XIAO ESP32-C3 working-temperature specification](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/), checked 2026-10-15.
- [TI DRV8871 datasheet: thermal information, protection and layout requirements](https://www.ti.com/lit/ds/symlink/drv8871.pdf), checked 2026-10-15. Applies to the IC under specified conditions, not automatically to the selected breakout.
- Existing mechanical sensitivity calculation: `revisions/rev-q-machined/audit/check_fit.py` and `output/fit_audit.json` (paths relative to repository root and the mechanical revision respectively).
