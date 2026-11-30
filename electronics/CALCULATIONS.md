# M5 electrical and fit audit

This is a desktop-checked prototype design. The circuit has not been assembled, paired to Google Home, loaded by the actual motor, or thermally tested. T18 integrates the unchanged controller circuit into the ASA opener; current mechanical reports include the electronics bay.

## Current sensing and motor limit

DRV8874 nominal current mirror gain is450µA/A. The Pololu carrier's2.49kΩ sense resistor is intentionally loaded by newR24=10kΩ plus the two1MΩ divider: `R_eff=2490||10000||2000000=1991.61Ω`. CS is0.89622V/A and buffered ADC input is **0.44811V/A**. Firmware uses this gain and Espressif's calibrated-millivolt ADC API. A startup zero measurement, taken with RUN low, subtracts sense/ADC offset; ADC_CURRENT_SCALE then calibrates gain against known current. A zero above200mV inhibits motion. Do not treat gain-only calibration as sufficient.

The no-current and fault-clear threshold is **0.25A**, equivalent to112.0mV. A conservative difference of two±40mV ADC errors is80mV/0.44811= 0.179A; add TI's±30mA low-current mirror allowance and approximately10mA op-amp/offset allowance: below0.22A. This supports0.25A rather than the previous unsupported80mA threshold. Verify a disconnected motor reads below0.25A and faults; verify real low-load travel stays comfortably above this threshold. Calibration is not a substitute for those measurements.

TL431B reference:2.495×(1+390/1000)= **3.46805V**, plus its small REF-current correction. Both divider resistors are0.1%. A conservative1.5% reference allowance gives3.5201V, below TI's **3.6V recommended VREF maximum**. This corrects the earlier4.765V draft. FeedR21=1kΩ supplies7.9–9.1mA; after approximately2.5mA divider current the shunt remains above its1mA regulation requirement. Feed-resistor dissipation is below0.084W at12.6V, within0.125W nominal rating; apply the resistor manufacturer's temperature derating. Do not add cathode capacitance without checking TL431 stability.

Nominal hardware chopping is **3.870A**, about25% above the estimated3.09A first-opening requirement. TI specifies current-mirror error through4A. The nominal point is below4A, but its tolerance could cross4A; consequently the±12% screening allowance below is **not a manufacturer-guaranteed ceiling**. Measure actual chopping before connecting the mechanism: accept≤4.3A and total supply input≤4.8A, without supply cycling. If high, replaceR22 with330Ω0.1%0805, retaining1kΩR23 and10kΩR24; nominal reference becomes3.31835V and chop approximately3.703A. Recheck starting torque after that change. Do not describe an above4A regulator point as guaranteed by TI's≤4A accuracy table.

The divider's Thevenin resistance is500kΩ;100nF gives50ms nominal filtering. The MCP6002 follower isolates that resistance from ADC sampling. The220Ω output resistor and averaging provide sampling isolation. The other amplifier buffers the10kΩ/B3977 NTC divider. NTC open/short and out-of-range readings stop motion. The C6's cited0–3.3V calibrated range depends on recent manufacturing dates specified in its datasheet; verify received modules and calibration. Normal current measurements here remain well below2.5V.

## Radio and plug-in supply

RECOM R-78E5.0-0.5 supplies500mA. Allow **400mA at5V**, including theHallhead≤25mA and STOP's15mA wetting current on3.3V. Espressif lists radio peaks of305mA Thread,315mA BLE and354mA Wi-Fi at3.3V/25°C; they are time-shared, not added. For Wi-Fi,354+45=399mA at3.3V,4.4V post-diode input and80% assumed XIAO conversion efficiency gives374mA at5V; plus25mA encoder≈399mA. This screens either transport electrically; M5.1 explicitly selects Wi-Fi,with BLE commissioning. No simultaneous Wi-Fi/Thread application is enabled. Conversion efficiency and hot peaks remain bench acceptance checks.

Conservative input screen at the head: `3.869623 × 1.12 + (5.25 × .400)/(11.0 × .75) + .010 = 4.5985 A`. The 12% current-limit sensitivity and 75% buck-efficiency floor are engineering assumptions, not vendor guarantees. The selected GST160A12-R7B provides 11.5 A nominal; the conservative 50% hot/low-line screen permits 5.75 A. The separate 5.3 A upstream budget includes lead/connector-drop allowance. A 5 A inline fuse protects the local motor loop; it is not a precise current limiter. The 500 mA PCB fuse protects the low-current tap. Normal travel near 1.16 A has more reserve.

## Heat

M5.3 withdraws both the old65°C/50°C and proposed75°C/65°C external-NTC trip/reset settings. No manufacturer-documented mapping from this external thermistor's measured case/board temperature to safe whole-assembly operating limits was established. Therefore no custom numeric NTC temperature cutoff or reset threshold is implemented. The NTC remains diagnostic telemetry and its electrical/open/short checks remain. DRV8874's documented internal thermal shutdown assertsnFAULT and disables its H-bridge;the existing firmware latches that driver fault and requires deliberate local recovery,so the chip's automatic recovery does not restart the motor. This is fault protection,not permission to operate at thermal shutdown.

At400mA/5.25V and75% regulator efficiency, conversion loss is approximately **0.700W**. Allow2.10W delivered to logic/encoder plus converter loss:2.80W worst electrical budget for that branch, not continuous measured heat. The Wi-Fi/BLE radio peaks are not continuous normal idle dissipation. The switching regulator avoids the roughly (12−5)×.40= **2.80W** that a linear regulator alone would dissipate at the same peak load. The driver adds approximately I²R: ~0.27 W at 1.16 A using nominal 0.2 Ω, or ~0.54 W using a doubled hot-resistance sensitivity. At startup3.87A, nominal driver dissipation could be~2.99W briefly. A closed-box hot test under the actual duty cycle remains necessary. The10kΩ NTC is bonded to the driver package area with electrical insulation; it measures board/driver temperature, not motor-head temperature.

## Hardware stopping and rail sequencing

At 3.3 V: LVC mux selects OPEN_RET for PH=0, CLOSE_RET for PH=1; LVC AND yields RUN × STOP_OK × selected_return. All 32 input combinations are tested. NC endpoint loops are independently excited by 5 V. Their 3.9 kΩ returns draw at least 1.2 mA and feed 5 V-tolerant Schmitt inputs, not raw ESP32 pins. Unused expander inputs are grounded.

RUN, PH and EN have external pulldowns. With 12 V only and the XIAO absent, RUN is low. With USB only, 5 V field-loop excitation and SLEEP are absent; D1 blocks USB backfeed into that 5 V rail, and the selected limit return is low. LVC devices have Ioff protection when 3.3 V is absent. Ioff specifies the fully unpowered case, not every voltage during a rail ramp. EN has a3.9kΩ pulldown; slow ramps and brownout transitions still require the commissioning scope check. USB programming still requires 12 V unplugged. A stuck RUN output does not defeat physical STOP or the selected endpoint; it does defeat software-only current/time stopping, which is why physical limits and STOP must be fitted.

## Mechanical package

The unchanged100×55mm PCB is mounted vertically inside the opener's T18 side bay on its existing M3 holes at(32,5) and(95,46)mm. The independent controller fit report checks native KiCad coordinates,5mm underside standoffs,2mm solder clearance, module/terminal envelopes, USB service and antenna separation. The chassis is112mm wide; length and height stay unchanged. The3mm drop-in lid remains nonstructural. See [controller fit checks](../mechanical/output/controller_fit_checks.json) and [assembly](ASSEMBLY.md).

The external GST160A12-R7B adapter and25ft factory AC cord replace the old long DC motor route. An external inline keyed connector and the shared rear entry,5A fuse, bulk capacitor and TVS feed the driver; no control wires go to the wall. Current mirror, VREF, hardware enable and PCB tracks remain unchanged. The electrical minimum-input calculation is now11.0V after conservative DC lead and connector drops; it still leaves the TL431 above minimum shunt current. See [power and added-load arithmetic](../mechanical/output/controller_load_power_checks.json) and [thermal guidance](THERMAL_GUIDANCE.md).

## Brief STOP events

D3SS14 couples STOP_OK to the existing active-low FAULT GPIO: cathodeSTOP_OK, anodeFAULT_N. R12=220Ω pulls an opened STOP low. With R9≥9.9kΩ,3.465V rail and a conservative0.55V diode drop, FAULT_N≤0.614V, below0.75V (C6VIL at3.0V). Bench requirement: pressed STOP givesFAULT_N<0.5V at the actual temperature; the datasheet's forward-drop test point is not a blanket cold-temperature guarantee. Released STOP draws approximately15mA, included above. A GPIO17 falling-edge ISR latches the event even if the pin recovers before the20ms poll; polling cannot erase an unconsumed edge. A captured transient becomes a fault requiring acknowledgement. Direct STOP still removes EN while open with RUN stuck high; prevention of restart after release depends on functioning firmware. This is not a safety-rated emergency-stop latch.

## Current pulley pickup and wire route

The Waveshare 9522 board is mounted by screw to the steel spring bracket. Eight bare 4 × 2 mm magnets give eight pulses per pulley revolution and about 392 over the measured 49 revolutions. Its 5 V/GND/DOUT harness runs locally to J6; pin 4 is unused. The 25 mA Hall allowance must be checked on the received module. Its threshold and switching on the steel-backed pulley require physical commissioning; historical DRV5033 die-field and printed-capsule calculations do not apply.

There are no wall-control conductors. Local motor and power pigtails are 16 AWG. No motor or Hall pair runs that distance. The existing conduit entry carries local endpoint wiring and local sensor wires. Check actual conduit fill and use a flexible final section, independent wire restraint and motion slack as described in WIRING_OPTIONS.md.

## Documented temperature limits and remaining scope

TI DRV8874 datasheetSLVSF66A§6.3 specifies recommended ambient−40..125°C and junction−40..150°C. §6.5 gives internal thermal shutdown160/175/190°C(min/typ/max),with20°C typical hysteresis;§7.3.4.4 andTable9 describe bridge disable/nFAULT and recovery. These junction values are not external-NTC setpoints. No value is copied into software as a case-temperature cutoff. XIAOESP32-C6 specifies working temperature−40..85°C. RECOMR-78E5.0-0.5 specifies−40..85°C with output derating and maximum case100°C. Those apply to different measured locations/conditions and are not a whole-housing qualification.

Both wall and opener may be in the hot sunroom;the old≤40°C wall-box assumption is withdrawn. A requested60°C room does not establish local enclosure air,motor case,driver junction or regulator case temperatures. Current motor55°C ceiling and controller40°C assumption were commissioning assumptions,not supplied manufacturer ambient certifications;they must not be presented as documented product limits. No complete60°C assembly qualification is claimed.

Sources checked2026-11-30:https://www.ti.com/lit/ds/symlink/drv8874.pdf ; https://www.pololu.com/product/4035 ; https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/ ; https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf .

SeeTHERMAL_GUIDANCE.md andWIRING_OPTIONS.md. The current PCB is modeled inside the opener; physical commissioning remains required.
