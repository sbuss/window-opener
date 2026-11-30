# Temperature guidance — M5.3

No custom temperature cutoff/reset is implemented from the externalNTC. The old65°C/50°C and proposed75°C/65°C values were engineering choices without a documented case-to-junction relationship for this assembly. They are withdrawn at the user's instruction. No other guessed temperatures replace them.

| Item | Manufacturer guidance | Meaning |
|---|---|---|
| TI DRV8874 | Recommended ambient−40..125°C;junction−40..150°C | IC operating conditions,power/thermal limits also apply. Not an enclosure rating.|
| TI DRV8874 protection | InternalTSD160/175/190°C(min/typ/max);20°C typical hysteresis | Fault protection on the die,not a normal operating target or a number to apply to an external sensor.|
| Seeed XIAOESP32-C6 | Working temperature−40..85°C | Module working range;does not qualify nearby driver,motor or complete sunlit box.|
| RECOM R-78E5.0-0.5 | Ambient−40..85°C with output derating;maximum case100°C | Follow manufacturer graph/load and measured case temperature.|

TI datasource:SLVSF66A,§6.3,§6.5,§7.3.4.4 andTable9:
https://www.ti.com/lit/ds/symlink/drv8874.pdf

Module/regulator sources:
https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/
https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf

Pololu carrier current guidance is empirical thermal performance,not a complete-board60°C sealed-box rating:
https://www.pololu.com/product/4035

## Implemented behavior

DRV8874's internalTSD disables its bridge and assertsnFAULT. Firmware handles nFAULT/latched falling edges as a driver fault,removes enable and requires the existing physicalSTOP/local acknowledgement and fresh command after the input is healthy and the existing cooldown expires. The driver's automatic recovery does not itself restart a stopped motor.

ExternalNTC is read/logged only. Finite readings do not become numerical thermal trips or block acknowledgement. Its electricalopen/short and invalid-conversion checks still stop motion as sensor faults. This change does not remove current,endpoint,STOP,encoder or runtime protections. It does not qualify the whole assembly to run until chipTSD or beyond component operating ranges.

## Placement

The user's sunroom can be hot at both the switch and opener. A cooler wall box is not assumed. Actual enclosure air and each relevant component temperature still matter,including direct sun and motor/board self-heating. No blanket60°C complete-assembly rating has been documented. The old40°C wall-box and55°C motor commissioning values were assumptions,not manufacturer certifications. No new motor rating is inferred.

Current100x55mmPCB is still in its wall-box package. Moving it into the motor housing needs an actual layout revision. Wiring options are inWIRING_OPTIONS.md;no wireless hardware/protocol is silently added here.
