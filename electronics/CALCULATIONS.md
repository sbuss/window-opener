# M5 electrical and fit audit

This is a desktop-checked prototype design. The circuit has not been assembled, paired to Google Home, loaded by the actual motor, or thermally tested. T9 metal and existing guard files are unchanged;the additive pickup has separate native/export checks.

## Current sensing and motor limit

DRV8874 nominal current mirror gain is450µA/A. The Pololu carrier's2.49kΩ sense resistor is intentionally loaded by newR24=10kΩ plus the two1MΩ divider: `R_eff=2490||10000||2000000=1991.61Ω`. CS is0.89622V/A and buffered ADC input is **0.44811V/A**. Firmware uses this gain and Espressif's calibrated-millivolt ADC API. A startup zero measurement, taken with RUN low, subtracts sense/ADC offset; ADC_CURRENT_SCALE then calibrates gain against known current. A zero above200mV inhibits motion. Do not treat gain-only calibration as sufficient.

The no-current and fault-clear threshold is **0.25A**, equivalent to112.0mV. A conservative difference of two±40mV ADC errors is80mV/0.44811= 0.179A; add TI's±30mA low-current mirror allowance and approximately10mA op-amp/offset allowance: below0.22A. This supports0.25A rather than the previous unsupported80mA threshold. Verify a disconnected motor reads below0.25A and faults; verify real low-load travel stays comfortably above this threshold. Calibration is not a substitute for those measurements.

TL431B reference:2.495×(1+390/1000)= **3.46805V**, plus its small REF-current correction. Both divider resistors are0.1%. A conservative1.5% reference allowance gives3.5201V, below TI's **3.6V recommended VREF maximum**. This corrects the earlier4.765V draft. FeedR21=1kΩ supplies7.9–9.1mA; after approximately2.5mA divider current the shunt remains above its1mA regulation requirement. Feed-resistor dissipation is below0.084W at12.6V, within0.125W at the shaded wall-box temperature. Do not add cathode capacitance without checking TL431 stability.

Nominal hardware chopping is **3.870A**, about25% above the estimated3.09A first-opening requirement. TI specifies current-mirror error through4A. The nominal point is below4A, but its tolerance could cross4A; consequently the±12% screening allowance below is **not a manufacturer-guaranteed ceiling**. Measure actual chopping before connecting the mechanism: accept≤4.3A and total supply input≤4.8A, without supply cycling. If high, replaceR22 with330Ω0.1%0805, retaining1kΩR23 and10kΩR24; nominal reference becomes3.31835V and chop approximately3.703A. Recheck starting torque after that change. Do not describe an above4A regulator point as guaranteed by TI's≤4A accuracy table.

The divider's Thevenin resistance is500kΩ;100nF gives50ms nominal filtering. The MCP6002 follower isolates that resistance from ADC sampling. The220Ω output resistor and averaging provide sampling isolation. The other amplifier buffers the10kΩ/B3977 NTC divider. NTC open/short and out-of-range readings stop motion. The C6's cited0–3.3V calibrated range depends on recent manufacturing dates specified in its datasheet; verify received modules and calibration. Normal current measurements here remain well below2.5V.

## Radio and5A supply

RECOM R-78E5.0-0.5 supplies500mA. Allow **400mA at5V**, including theHallhead≤25mA and STOP's15mA wetting current on3.3V. Espressif lists radio peaks of305mA Thread,315mA BLE and354mA Wi-Fi at3.3V/25°C; they are time-shared, not added. For Wi-Fi,354+45=399mA at3.3V,4.4V post-diode input and80% assumed XIAO conversion efficiency gives374mA at5V; plus25mA encoder≈399mA. This screens either transport electrically; M5.1 explicitly selects Wi-Fi,with BLE commissioning. No simultaneous Wi-Fi/Thread application is enabled. Conversion efficiency and hot peaks remain bench acceptance checks.

Conservative input screen: `3.869623×1.12 + (5.25×.400)/(11.4×.75)+.010 = **4.5896A**`, leaving approximately0.41A below the5A supply rating. The12% current-limit sensitivity and75% buck-efficiency floor are engineering assumptions, not vendor guarantees. Normal travel near1.16A has much more reserve. Separate500mA PCB input fuse protects this low-current branch. Main5A fuse,16AWG motor conductors,470µF bulk capacitor and TVS remain directly wired to the carrier power loop.

## Heat

M5.3 withdraws both the old65°C/50°C and proposed75°C/65°C external-NTC trip/reset settings. No manufacturer-documented mapping from this external thermistor's measured case/board temperature to safe whole-assembly operating limits was established. Therefore no custom numeric NTC temperature cutoff or reset threshold is implemented. The NTC remains diagnostic telemetry and its electrical/open/short checks remain. DRV8874's documented internal thermal shutdown assertsnFAULT and disables its H-bridge;the existing firmware latches that driver fault and requires deliberate local recovery,so the chip's automatic recovery does not restart the motor. This is fault protection,not permission to operate at thermal shutdown.

At400mA/5.25V and75% regulator efficiency, conversion loss is approximately **0.700W**. Allow2.10W delivered to logic/encoder plus converter loss:2.80W worst electrical budget for that branch, not continuous measured heat. The Wi-Fi/BLE radio peaks are not continuous normal idle dissipation. The switching regulator avoids the roughly (12−5)×.40= **2.80W** that a linear regulator alone would dissipate at the same peak load. The driver adds approximately I²R: ~0.27 W at 1.16 A using nominal 0.2 Ω, or ~0.54 W using a doubled hot-resistance sensitivity. At startup3.87A, nominal driver dissipation could be~2.99W briefly. A closed-box hot test under the actual duty cycle remains necessary. The10kΩ NTC is bonded to the driver package area with electrical insulation; it measures board/driver temperature, not motor-head temperature.

## Hardware stopping and rail sequencing

At 3.3 V: LVC mux selects OPEN_RET for PH=0, CLOSE_RET for PH=1; LVC AND yields RUN × STOP_OK × selected_return. All 32 input combinations are tested. NC endpoint loops are independently excited by 5 V. Their 3.9 kΩ returns draw at least 1.2 mA and feed 5 V-tolerant Schmitt inputs, not raw ESP32 pins. Unused expander inputs are grounded.

RUN, PH and EN have external pulldowns. With 12 V only and the XIAO absent, RUN is low. With USB only, 5 V field-loop excitation and SLEEP are absent; D1 blocks USB backfeed into that 5 V rail, and the selected limit return is low. LVC devices have Ioff protection when 3.3 V is absent. Ioff specifies the fully unpowered case, not every voltage during a rail ramp. EN has a3.9kΩ pulldown; slow ramps and brownout transitions still require the commissioning scope check. USB programming still requires 12 V unplugged. A stuck RUN output does not defeat physical STOP or the selected endpoint; it does defeat software-only current/time stopping, which is why physical limits and STOP must be fitted.

## Mechanical package and fabrication

PCB **100 × 55 × 1.6 mm**, rounded R2 corners, two M3 clearance mounting holes at (32,5) and (95,46) mm. Fits the retained 130 × 60 × 40 mm conservative interior envelope: locate PCB lower-left at (10,2.5) mm, underside 4.8 mm above the floor. Use existing retained M3 hardware and nut spacers; no metal enclosure redesign.

Mount both stock modules with **6 mm clear gap below their PCB undersides**, using the specified long-side header pins and a removable soldering spacer. Driver underside power joints require insulation and strain relief; do not install header pins in VM/VIN/GND-power/OUT1/OUT2 positions. Highest module/component envelope is below 25 mm above the floor. Place lid switch bodies above z=25 mm; keep their lugs insulated and out of the board wiring volume. Reserve x=115–128 mm for the direct-wired 470 µF capacitor and panel jack. The antenna is outside the plastic wall box, using the manufacturer's U.FL antenna; do not use the on-board chip antenna over carrier ground copper.

Minimum track 0.15 mm, copper spacing 0.20 mm, via drill 0.30 mm/pad 0.60 mm, 1 oz copper, two layers, 1.6 mm FR4, green mask, lead-free HASL. Only low-current circuitry is routed on this board. The no-error KiCad DRC includes schematic parity and all unconnected-item checks. The JLCPCB BOM/CPL covers **49 SMT placements**; stock modules, regulator and screw terminals are installed afterward. Verify factory placement rotation against pad 1 in the assembly drawing before committing an order; a parsed BOM alone is not assembly approval.

## Brief STOP events

D3SS14 couples STOP_OK to the existing active-low FAULT GPIO: cathodeSTOP_OK, anodeFAULT_N. R12=220Ω pulls an opened STOP low. With R9≥9.9kΩ,3.465V rail and a conservative0.55V diode drop, FAULT_N≤0.614V, below0.75V (C6VIL at3.0V). Bench requirement: pressed STOP givesFAULT_N<0.5V at the actual temperature; the datasheet's forward-drop test point is not a blanket cold-temperature guarantee. Released STOP draws approximately15mA, included above. A GPIO17 falling-edge ISR latches the event even if the pin recovers before the20ms poll; polling cannot erase an unconsumed edge. A captured transient becomes a fault requiring acknowledgement. Direct STOP still removes EN while open with RUN stuck high; prevention of restart after release depends on functioning firmware. This is not a safety-rated emergency-stop latch.

## M5.1 pulley pickup and route

DRV5033AJQLPG sensor3.6mAmax plus5.25V/2.2k pullup2.39mA<6mA,well inside25mA allowance. 20ft22AWG5V/GND roundtrip≈0.65Ω gives<4mV drop at6mA. Sensor2.5V minimum leaves ample voltage margin. Hall30kHzresponse and1kΩ/10nFboardfilter (~10µs) preserve a millisecond-or-longer pulse at2turns/s;validate actual pulsewidth/noise. Open-drain output50Ωmax×2.39mA≤0.12V,belowLVCLOW threshold;3.6mAbudget does not include pullup current twice.

Conduit fill:100×(2×2.286²+7×1.524²)/9.906²=27.22%. This is a geometric fill screen,not permission to omit cable strain relief/bend radius. Two23ftmotorwires fit50ftstock;seven23ftsignalwires plus39ftlocal/slack fit200ftstock.

At3turns/s,a1g capsule at48mmradius hascentrifugalforce mω²r=0.0171N. Nominalbondareaπ×4.25²=56.75mm²;even0.1MPa assumed bond gives5.68Ncapacity. This arbitrarylowassumedstrength is a demand screen only;the real ASA/oldsteel bond and surfaceprep must pass handpull and hotsoak. Gravity torque for15g sensor arm at35mm≤0.0052Nm;keeper-edge index tab arrests rotation. It is not a structural motor clamp.

Nominal2.5mm airgap,−1mmsetup,−.25mmprint,−.5mmrunout,−.2mmthermal gives0.55mmremaining CADbudget. Require actualcoldgap≥1.5mm through360°andallwindowpositions. Printedframe50mm at100ppm/K×40K≈.2mmthermalchange. Neither CTE nor runout allowances are measured tolerances. Free-airdiscfield B=Br/2[(z+h)/√((z+h)²+r²)−z/√(z²+r²)],r2,h3,Br1.17T gives0.02437T atz5mm (~24.37mT),aboveAJ12mTmaxthreshold;releaseawayfrommagnet≤1mT target. Steelbacking anddieoffset require installedfield/pulsetest.

Final review correction: clearance is between **printed carrier and capsule**,not hidden Hall case. Hall case is0.8mmbehindcarrier;casegapnominal3.3mm. Worst nominal magnet-to-die stack:0.8capsuleskin+2.5air+0.8carrierwall+1.62maxpackage+0.18pocketfloat+0.1magnetfloat=6.0mm. Free-airfield at6mm=16.09mT;widestslotadds1mm and may not meet12mTmaxthreshold. Only accept a gap passing the actual pulsetest;the slot is installation adjustment,not a guarantee of sensing across its full range.

## M5.2 higher-resolution pickup

Eight4×3mm magnets atR48,45°pitch:chordspacing2×48×sin22.5°=36.7376mm,capsuleedgegap28.2376mm.49wheelturns×8=392pulsesnominal;1count=1/8turn,about0.255%fullstroke. At3turns/s,pulsefrequency24Hz,well belowtheHallresponse/boardfilter limits. Counter timing and2sno-pulse fault unchanged.

Each captured magnet/capsule has the same radial/axial envelope;the already-checked fullrotationannulus also bounds all8. Equalspacing reduces the imbalance compared withone magnet. Installed field must release between neighboring magnets:steel returnpaths and fringe fields are not inferred safe from switching bandwidth. Commissioneight separate lows/eight intervening highs over a fullturn,bothslowhandturn andmotornoise. Position still inferred from signedpulsecount duringRUN,not quadrature.

## Documented temperature limits and remaining scope

TI DRV8874 datasheetSLVSF66A§6.3 specifies recommended ambient−40..125°C and junction−40..150°C. §6.5 gives internal thermal shutdown160/175/190°C(min/typ/max),with20°C typical hysteresis;§7.3.4.4 andTable9 describe bridge disable/nFAULT and recovery. These junction values are not external-NTC setpoints. No value is copied into software as a case-temperature cutoff. XIAOESP32-C6 specifies working temperature−40..85°C. RECOMR-78E5.0-0.5 specifies−40..85°C with output derating and maximum case100°C. Those apply to different measured locations/conditions and are not a whole-housing qualification.

Both wall and opener may be in the hot sunroom;the old≤40°C wall-box assumption is withdrawn. A requested60°C room does not establish local enclosure air,motor case,driver junction or regulator case temperatures. Current motor55°C ceiling and controller40°C assumption were commissioning assumptions,not supplied manufacturer ambient certifications;they must not be presented as documented product limits. No complete60°C assembly qualification is claimed.

Sources checked2026-11-30:https://www.ti.com/lit/ds/symlink/drv8874.pdf ; https://www.pololu.com/product/4035 ; https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/ ; https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf .

SeeTHERMAL_GUIDANCE.md andWIRING_OPTIONS.md. CurrentPCB/CAD package has not been moved into the opener.
