# Controller Rev B — architecture and tested control core

Packaging/harness update: [Rev C system design](../rev-c/SYSTEM_DESIGN.md) supersedes the two head glands and documents the wall controls. The Rev B protection core and original thermal evidence remain retained.
**Design stage: hardware architecture and host-tested logic. No routed PCB, Gerbers, flashed firmware or electrical bench validation yet.** The mechanical Q7 audit is in `revisions/rev-q-machined/audit/FIT_AUDIT.md`. Mechanical fabrication remains held for the unresolved purchased fits and shaft/clamp qualification. This board design supersedes Rev A's manual wiring as the intended end-state; do not wire both circuits together.

## Arrangement

Keep electronics in the separate stock plastic box, away from the moving mechanism and direct sun. Route motor leads and a separate motor-temperature sensor cable to the aluminum housing. This avoids heating the logic with the motor and putting its Wi-Fi antenna inside metal. Use a low-voltage12V supply; no mains circuits on the board. Retain the purchased XIAO ESP32-C3, DRV8871 driver,5V regulator and INA219 for the first carrier-board revision. This reduces new power-stage development while consolidating wiring; it is not yet the lowest-volume-production-cost design.

**Heat requirement:** the sunroom exceeds100°F ambient. [Thermal requirements](THERMAL_REQUIREMENTS.md) set provisional50°C ambient and70°C sun-heated mechanical sensitivity targets, require component derating and separate board/motor temperature protection, and identify remaining qualification work. Those targets are not approved operating ratings. The portable core now implements two fresh protection readings, separate trip/reset thresholds and latched thermal shutdown. Sensors and the bus are selected below; GPIO/I2C adapters, schematic and PCB are not yet built. See [completed thermal calculations](THERMAL_AUDIT.md).

```mermaid
flowchart LR
  PSU[12 V supply] --> Fuse[Fuse and physical disconnect]
  Fuse --> Sense[INA219 current shunt]
  Sense --> Driver[DRV8871]
  Driver --> Motor[Motor]
  Fuse --> Buck[5 V regulator]
  Buck --> MCU[XIAO ESP32-C3]
  MCU --> Gates[Direction interlock and hard-limit gates]
  Limits[NC limit contacts] --> Gates
  Watchdog[Watchdog and latched permit] --> Gates
  Gates --> Driver
  MCU -->|health heartbeat| Watchdog
  Inputs[NC/NO diagnostics and buttons] --> MCU
  HA[Home Assistant: temperature requests] --> MCU
```

## Independent stop chain

- Both directional commands have10kΩ pull-downs at the controller and1kΩ pull-downs at the driver inputs. Default is both inputs low. The manual buttons request motion through the controller; they do not bypass protection.
- Each existing SS-01GL2 switch supplies both NC and NO signals, so the controller can distinguish a plausible endpoint from an open cable. Wire **5V to COM**, NC and NO back separately, with1kΩ return pull-downs on the board. The low-level-contact reference is5V/1mA; using3.3V/very weak pull-ups was not verified against that envelope. Protect/filter returns and use5V-tolerant,3.3V-powered Schmitt buffers (two SN74LVC2G17, four channels) before MCU/logic. This keeps5V away from ESP32 pins. Full input transient/EMC design remains to do.
- Hardware direction equations: `IN1 = OPEN_CMD AND NOT CLOSE_CMD AND OPEN_NC AND PERMIT`; `IN2 = CLOSE_CMD AND NOT OPEN_CMD AND CLOSE_NC AND PERMIT`. Thus contradictory commands turn both inputs off. Two four-input gates (SN74LV21A, active package variant to select) plus SN74LVC2G04 inverters implement these functions at3.3V. Four-input gate supply/threshold and power-sequence checks belong in schematic review. NC opening inhibits its direction even if firmware/I2C/Wi-Fi is stalled.
- Add TPS3431 watchdog, powered at3.3V, permanently enabled: SET1 high, CWD10kΩ toVDD selects nominal200ms timeout (170–230ms specified). Software issues a falling-edge heartbeat every50ms **only after** completing the health/control update, never from a free-running PWM peripheral or independent timer interrupt. The hardware-independent core faults on a>100ms scheduling gap while active.
- A watchdog pulse alone is insufficient because WDO recovers. Feed active-low WDO into the asynchronous clear of a SN74LVC1G74 permit latch (D=high, preset=high). A power-on/brownout supervisor, e.g. TPS3808G33 with open-drain reset, shares the clear net, with proper pull-up. Only an explicit human ARM action may produce a rising clock edge after health checks. Watchdog recovery alone must never restore PERMIT. Exact supervisor timing and reset/startup circuitry need datasheet-level schematic/ERC review.
- Read actual PERMIT back through the input expander. A lost permit is a fault, even if watchdog output has recovered. Persistent fault storage and a fresh local acknowledgement are required; after power loss the device starts disarmed with Auto disabled. A reachable physical disconnect cuts all12V to motor and regulator.

This protects against the stated normal endpoint, stale sensor, jam/timeout and stalled-control-loop cases. It is not a certified safety controller and does not claim immunity to welded contacts, shorted limit wires, failed power transistors or pinch hazards. Use the measured travel and torque in commissioning; current detection alone cannot detect tire slip.

## Pin and connector plan

The original C3 stays; a DS2482S-100+ at0x18 serves both protection sensors; one MCP23008 input expander at0x20 provides diagnostic contacts/buttons. INA219 remains0x40; optional SHT41 is0x44. GPIO2/8/9 boot-strapping pins remain unused. Disable UART logging on GPIO20/21.

| XIAO marking | ESP32-C3 GPIO | Function |
|---|---:|---|
| D1 |3| OPEN_CMD |
| D2 |4| CLOSE_CMD |
| D3 |5| Buffered OPEN_NC |
| D10 |10| Buffered CLOSE_NC |
| D4 |6| I2C SDA |
| D5 |7| I2C SCL |
| D6 |21| WDI heartbeat |
| D7 |20| ARM latch clock,10k pull-down |

| MCP23008 input | Function |
|---|---|
| GPA0 | Open button, active low |
| GPA1 | Close button, active low; both buttons = STOP |
| GPA2 | Buffered OPEN_NO |
| GPA3 | Buffered CLOSE_NO |
| GPA4 | Hardware PERMIT feedback |
| GPA5 | Dedicated local ARM/reset acknowledgement button |
| GPA6–7 | Reserved, defined levels; no floating inputs |

Expander pins default to inputs; initialize all explicitly. Use hardware input pull resistors. Poll/validate all inputs within the50ms loop. I2C transaction timeouts are bounded; no sample may be considered fresh merely because a cached value exists. Expander failure inhibits commands and stops movement. Addresses/footprints/board revisions must be checked before layout.

Connectors: J7=3V3/GND/1-Wire for the remote motor DS18B20+, keyed separately from motor power; J1=12V/GND after fuse/disconnect; J2=MOTOR A/B; J3=OPEN COM5V/NC/NO; J4=CLOSE COM5V/NC/NO; J5=OPEN/CLOSE/ARM/GND; J6=3V3/GND/SDA/SCL for optional room sensor. Keep motor and sensor connectors distinct/keyed. Do not route motor current through signal-terminal traces. The16AWG fuse-holder leads still need a connector sized for them or proper insulated junctions to the22AWG board cable.

Use two genuine, externally powered DS18B20+ sensors: one bonded thermally to the motor case with electrical insulation where needed, one at a board location correlated to the hottest driver/regulator/logic point. Bind fixed ROM identities to their roles; missing or swapped identity is a sensor fault. DS2482S-100+ operates at3.3V, both address pins low for0x18, standard1-Wire mode. Allow100nF local bypass. Use11-bit conversions (maximum375ms), scheduled every500ms; publish timestamp only on a completed, CRC-checked conversion. Check device/reset/presence/CRC status and use bounded I2C timeouts. Do not mark cached values fresh. Treat power-on85°C placeholder as invalid until a completed conversion; account for the datasheet's error in commissioning.

Separate Alpha5103C sensor cable passes through the second motor gland; Alpha5102C carries motor current through the other. Both have105°C insulation and sunlight resistance. Provisional sensor bus length≤3m, within a calculated1nF budget; validate actual capacitance, waveforms and motor-noise immunity. Keep signal/power routing apart and specify ESD/filtering on the schematic. The larger Hammond1554V2GY control box belongs in shade; the MeanWellGST60A12-P1J preferably stays outside the hot room. Sensor location and attachments require hot-spot/lag measurements, not just CAD fit.

Retain local470µF/25V and100nF driver bypass,100nF at motor terminals, and100nF per logic IC. Review bulk capacitance/regeneration, current limit, TVS/reverse-polarity protection and supply/buck margins during the actual schematic. The DRV8871's nominal~2A stock limit exceeds the selected motor's1.6A stall and is **not** the motor-protection setting. The INA219 shunt belongs only in the motor-supply branch, with logic/buck upstream. Full-speed DC only initially; PWM would change the current-measurement interpretation.

Use the Seeed-required external-power diode arrangement and avoid simultaneous USB/external5V until the exact module power path is reviewed. Keep USB access and antenna clearance on the carrier. Do not infer a PCB outline or component heights from this pin plan; board/enclosure layout is a separate remaining deliverable.

## Logic implemented in controller.hpp

The portable C++17 core is compiled/tested on the host, with no dependency on a particular Arduino/ESPHome release. It deliberately has no GPIO, networking, I2C, flash or board-support implementation yet.

- Disarmed on boot. Configuration is unusable by default: measured current threshold and directional travel times must be supplied and commissioned explicitly.
- Fresh OPEN/CLOSE requests get500ms all-off delay. Reversal stops first; repeated commands do not renew the running timeout. STOP cancels queued movement and disables Auto.
- NC opens remove hardware drive immediately. Software settles the NC/NO pair for30ms. `NC=0, NO=1` is a plausible endpoint; equal NC/NO states or both endpoints active are faults. Implausibly early full-travel endpoint is a fault. Starting mid-travel requires a manual command, not inferred elapsed-time position.
- Current samples must be finite, within the configured sensor range and≤150ms old. A provisional0.7A threshold may be explored only on a supervised bench; it is **not** encoded as a commissioned default. Startup blanking is bounded to300ms and overload persistence to250ms. Current/watchdog settings must be validated against the motor's heating and real load.
- Both board and motor protection readings must be finite, plausible and≤1000ms old. Trips latch even while armed/idle; STOP cannot hide an overtemperature. Cooling must reach separately configured reset thresholds and a fresh local acknowledgement is required. Defaults set thermal_qualified=false, so no temperature limits are silently commissioned. Test fixture65/70°C thresholds are examples only.
- Independent directional maximum run times stop low-current slipping as well as ordinary travel. Derive from measured travel; do not substitute a120s placeholder. No automatic jam retry.
- Faults latch, request persistent storage, clear position and disable Auto. Reset does not restart. A local acknowledgement and successful storage operation are explicit inputs to rearming. `persist_fault_requested` is a request to a future flash adapter, not evidence that flash was written.
- An endpoint signal indicates switch state, not independent proof that the sash actually moved. Actual flags, travel consistency and wiring faults must be tested.

The existing Home Assistant template implements>75°F open /<70°F close with persistence and cooldown. Keep automatic mode disabled on boot and after faults. A future adapter must translate commands to this core, publish truthful state/faults and enforce temperature freshness. Google Home is a command UI; local control remains authoritative.

## Validation and next board work

`test_controller.cpp` covers boot inhibition, missing calibration, local acknowledgement, start/reversal delay, STOP cancellation, duplicate commands, startup/overload, stale current, scheduler gap, open limit wire, correct endpoint, early endpoint, invalid contacts, fault reset, permit loss, unknown-position Auto rejection and non-finite current. It also covers missing thermal calibration, disconnected/stale/non-finite sensors, idle and running trips, threshold equality, STOP priority and cooled local rearm:27 scenarios plus48 hardware-gate truth cases. These are host behavior tests, **not a hardware-in-loop or electrical validation**.

Run:

```
clang++ -std=c++17 -Wall -Wextra -Werror -fsanitize=address,undefined -g controls/rev-b/test_controller.cpp -o /tmp/transom-controller-tests
/tmp/transom-controller-tests
```

Next: complete the electrical schematic with actual package pin numbers and reset/power circuitry, ERC; select footprints and verify module/connector heights in the stock box; route and DRC; implement GPIO/I2C/watchdog/persistent-state/HA adapters; bench test with motor detached before window commissioning. No fabrication-ready PCB files are claimed by this architecture package.

## Primary references

- [Seeed XIAO ESP32-C3 pin/power documentation](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/)
- [Omron SS switch datasheet](https://components.omron.com/sites/default/files/datasheet_pdf/B032-E1.pdf)
- [TI DRV8871](https://www.ti.com/lit/ds/symlink/drv8871.pdf)
- [TI TPS3431 watchdog](https://www.ti.com/lit/ds/symlink/tps3431.pdf)
- [TI SN74LVC1G74 latch](https://www.ti.com/lit/ds/symlink/sn74lvc1g74.pdf)
- [TI SN74LV21A gates](https://www.ti.com/lit/ds/symlink/sn74lv21a.pdf)
- [TI SN74LVC2G17 input buffer](https://www.ti.com/lit/ds/symlink/sn74lvc2g17.pdf)
- [TI TPS3808 supervisor](https://www.ti.com/lit/ds/symlink/tps3808.pdf)
- [Microchip MCP23008](https://ww1.microchip.com/downloads/en/DeviceDoc/MCP23008-MCP23S08-Data-Sheet-20001919F.pdf)
