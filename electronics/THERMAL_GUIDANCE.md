# Temperature and power guidance

The controller is inside the opener. Both the external adapter and opener can be in the hot sunroom. No cooler-wall assumption is used, and **no numerical external-NTC temperature cutoff or reset threshold is implemented**. The NTC reports temperature; the driver's documented internal thermal shutdown and latched fault handling remain active.

| Component | Documented operating guidance |
|---|---|
| TI DRV8874 | Ambient −40 to125°C; junction −40 to150°C, subject to thermal dissipation limits. Internal TSD is160/175/190°C min/typ/max, with20°C typical hysteresis. TSD is fault protection, not a normal operating target or external-thermistor setting. |
| Seeed XIAO ESP32-C6 | Module working range −40 to85°C. |
| RECOM R-78E5.0-0.5 | Ambient −40 to85°C with derating; maximum case100°C. The published graph permits full500mA through70°C, falling to60% at85°C. The design's400mA peak budget is80% of full output; check actual continuous loading and case temperature. |
| Molex1461530100 antenna | Manufacturer146153 product specification: −40 to85°C with matching. Use the MHF1 version, not the differently keyed MHF4L version. |
| Kycon KPJX-CM-4S | Drawing specifies −40 to85°C and7.5A per contact. Pins1/4 and2/3 are paired for this adapter. |
| Littelfuse FHAC holder | Drawing specifies maximum105°C; supplied wire is125°C-rated. Fit the retained5A fuse. |
| Mean Well GST160A12-R7B | External138W/11.5A supply. Apply its horizontal-installation derating curve; at least50% load remains available across the published low-line curve. Keep it ventilated and off the moving housing. |
| Eaton P006-025 cord | Listed10A/125V cord, operating −20 to60°C. |

Manufacturer sources: [TI](https://www.ti.com/lit/ds/symlink/drv8874.pdf), [Seeed](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/), [RECOM](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf), [Molex](https://www.molex.com/en-us/products/part-detail/1461530100), [Kycon](https://www.kycon.com/Pub_Eng_Draw/KPJX-CM-xS.pdf), [Littelfuse drawing](research/vendor/fhac.pdf), [Mean Well](https://www.meanwell.com/Upload/PDF/GST160A/GST160A-SPEC.PDF), [Eaton](https://www.eaton.com/us/en-us/skuPage.P006-025.html).

## Heat screen

The arithmetic is in [controller_load_power_checks.json](../mechanical/output/controller_load_power_checks.json). The external supply's conservative50% capacity is5.75A, exceeding a5.3A design input bound. The output remains fused at5A; the adapter's higher nameplate current does not increase the driver's current setting.

The 5 V branch allows 2.10 W output plus 0.70 W converter loss: 2.80 W input. At4A, bridge conduction would be3.2W at0.2Ω or6.4W at0.4Ω; at1A and0.4Ω it is0.4W. These resistance values are sensitivity cases, not a claimed worst-case hot RDS(on). A35-second high-current sensitivity case gives 322 J from bridge conduction plus the 2.8 W branch. It is not a junction-temperature prediction: a bulk housing heat-capacity calculation cannot establish die temperature.

There is no published motor ambient rating or validated model of ASA creep, solar heat gain, housing cooling and driver junction rise for this assembly. Before automatic use, test the actual enclosed device at the hottest intended location. Measure enclosure air, regulator case, motor case and driver-area NTC; compare each applicable component with its documented operating and derating limits. Check supply voltage, motion, pulse counting, Wi-Fi and fastener preload. The component ranges above do not add up to a certified60°C enclosure rating.

## Protection behavior

DRV8874 TSD disables the bridge and asserts nFAULT. Firmware latches that fault, removes enable and requires the established physical STOP/local acknowledgement, cooldown and fresh command before another start. Cooling does not itself restart motion. Electrical NTC open/short or invalid readings remain sensor faults. Current, endpoint, STOP, encoder and runtime protection remain unchanged.
