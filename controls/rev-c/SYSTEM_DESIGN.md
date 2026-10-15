# Transom system Rev C: one conduit and a wall control station

This is the current system design. It supersedes Rev B's packaging and two-cable-entry arrangement. The existing Rev B motor-protection core is retained. This package is a circuit/connection design and tested command policy, not a routed PCB or flashed ESPHome device.

## Where everything goes

| Location | Contents | Reason |
|---|---|---|
| Moving aluminum housing | Motor, wheel, shaft, purchased bearing cartridge, springs and motor-case DS18B20 | These must follow the old operator swivel. No Wi-Fi antenna or logic PCB in this hot metal housing. |
| Shaded wall control station | XIAO ESP32-C3, DRV8871, INA219, 5V buck, limit/interlock/watchdog circuit, board DS18B20, terminals, OPEN/STOP/CLOSE and guarded internal ARM control | Brings controls to a reachable location, keeps radio outside metal and avoids adding motor/solar heat to logic. |
| Shaded, ventilated room-air location | SHT41 on a short cable from wall station, thermally separated from PCB and box | Room temperature is distinct from motor and controller temperature. Locate outside the rising warm air plume. |
| Existing window/frame | Two physical SS-01GL2 endpoint switches and flags | Sense actual linkage/window travel; counting motor turns is unreliable with a friction wheel. Endstop mounting remains site fitted and must be proved before unattended use. |
| Cooler indoor outlet | Listed 12V external supply | Keeps mains and supply heat outside the project enclosures. |
| Existing Home Assistant kit | Scheduling, room/outdoor temperature rules and Google Assistant bridge | One cover entity named Transom; the ESP32 remains responsible for every stop and fault. |

Use the existing Hammond 1554V2GY plastic box as the wall control station. Its 240x160x90mm exterior is larger than a light switch. Do not represent it as a standard single-gang switch. A 160x90mm carrier allocation inside it leaves wiring/service room; this is an allocation, not a fabricated PCB. Keeping the larger box is deliberate: the heat calculation below shows why shrinking the electronics box while shrinking the moving mechanism are different decisions. A separate normal wall plate can carry the controls with the plastic controller box beside/below it if preferred; same low-voltage input circuit.

## Why the controller stays at the wall

It is technically possible to put an ESP32 in the mechanism, but a closed aluminum box attenuates its radio, the enclosure is already occupied, and its surface can be much hotter than room air. It would need an external antenna or a plastic radio window, more room and a separate hot qualification. Keeping logic at the wall avoids those parts and keeps the moving assembly small. This is a packaging decision, not a claim that ESP32 chips cannot operate above 100F.

Screen at 50C/122F room ambient, including controller self-heating. Screen the motor housing separately at 70C/158F solar temperature plus motor losses. The user reported above 100F; neither screening value is a measured maximum. [sizing_results.json](sizing_results.json) gives the assumptions and calculated comparison. The larger plastic box passes the stated air-temperature comparison; the small 120x90x60 box does not under the pessimistic convection case. Chip ratings are not module/system qualifications. Close the enclosure for physical hot-soak testing with Wi-Fi active before commissioning.

## One conduit, electrically separate circuits

Use HellermannTyton HG-HI13 PA12 conduit 166-11501 with HG13-S-M16 fittings 166-21001. The conduit is 13mm OD/9.8mm ID; the fitting has an 11mm minimum bore and M16x1.5 external thread. Moving temperature range is -50..110C for the conduit; fitting is -50..135C. Purchase cut length rather than a 50m reel when available.

At the motor housing, a 16.5mm smooth through-hole and 30mm internal counterbore leave a 3mm panel land. Use the defined ALSS-M16 nut 166-50126 (20AF,23mm corner envelope,3.5mm thick) and AWS-M16 seal 166-50501 (24OD,1.5mm uncompressed). The supplied fitting nut has no dimensional credit. No special gland threads are machined in Q17. Install fitting/nut before motor; inspect final thread engagement and fit. The nominal 11mm thread minus 1.5 seal,3 land,3.5 nut leaves 3mm beyond the nut before thread-end breaks. The entry is not a whole-enclosure ingress certification.

Use four conduit fittings in total:wall,main-run entrance at fixed junction,flex exit at fixed junction,and motor housing. The two reused small glands at the fixed junction feed separate3-core limit-switch cables. The main route has ten 22AWG insulated conductors: two motor, three motor sensor, and five shared-common NC/NO limit wires. Head-only flex section needs only five if the limit circuits branch at the fixed frame. [wiring.csv](wiring.csv) defines every conductor and junction. Provide the passive switch branch at the fixed frame using insulated terminals in an accessible junction enclosure; do not drag the switches' frame wiring with the motor. The single opening at the motor housing carries motor power and temperature sensing. No second head gland is needed. Route the limit branch in the same raceway back to the control station.

Alpha 3051 stranded 22AWG wire is 1.575+/-0.051mm OD and has a 105C operating range. Ten maximum-size wires occupy 27.5% of the conduit bore by area. This is a packing screen, not an electrical-code ampacity approval. Keep the two motor wires twisted together. Keep DS18B20 data with its dedicated ground; do not use a motor lead as signal ground. The two motor outputs reverse polarity: neither is ground. Motor current never flows in the sensor or limit common.

Keep the total control-to-motor route at most 3m for this design. At 70C,1.6A stall screening, the 22AWG motor pair drops about 0.61V over 3m; at 0.48A it drops about 0.18V. The fuse protects the wiring and the local current/time logic stops a jam; the 5A supply rating is not an allowed motor current. Use 100nF suppression at the motor, twisted pair, bounded sensor reads/CRC and tests with repeated starts/reversals. Native cable packing does not prove noise immunity. Do not route raw I2C up this conduit.

Use a loose U/service loop with at least 75mm bend radius, exceeding both the conduit 25mm minimum and the wire 16.3mm minimum. Anchor the fixed end near the original tube swivel, leave enough free length for all crank poses and the 10deg carriage release, then secure the other end to the moving assembly. Start with 400mm free flex length and trim only after a full-motion check. These are installation dimensions, not a simulated full conduit route. No rigid conduit crosses either pivot. HelaGuard fittings retain the conduit but have no inherent wire strain relief: anchor the internal bundle to the stock motor clamp and wall carrier with heat-rated mechanical ties, leaving service slack. Verify that the loop changes tire normal force by less than 10% and never drags on the linkage. The spring-load calculations do not include an assumed-zero conduit stiffness.

## Electronics and wall operation

Retain the tested Rev B core and circuit: [BOARD_DESIGN.md](../rev-b/BOARD_DESIGN.md). The circuit includes XIAO ESP32-C3, 5V buck, DRV8871, INA219, gold-contact NC/NO limits, 3.3V input buffers, direction interlock, latched hardware watchdog permit and board/motor protection sensors. It does not need a Raspberry Pi or Google-specific chip in the actuator. The Home Assistant kit is the hub.

The wall buttons are command inputs, not motor-power switches. OPEN and CLOSE request travel; STOP cancels it. Manual wall or voice operation disables Auto until explicitly re-enabled so automation does not immediately undo it. An accessible master disconnect physically cuts 12V. A separate guarded ARM acknowledgement is required after power-up or a latched fault; remotely saying Open must not clear a fault. Add STOP to MCP23008 GPA6 leave GPA7 reserved at a defined level; retain all other Rev B pins. Enable Auto from Home Assistant only when the core permits it. Debounce buttons and reject a held switch as a fresh ARM event.

Two DS18B20s remain equipment protection: one on the motor case, one correlated to the hottest controller location. The SHT41 is room air only. Do not use an ESP32 internal chip-temperature reading as room temperature. No battery charging. Keep USB and external power isolated as required by the XIAO documentation.

The manufacturer motor ambient/duty limits and the replacement cartridge's hot grease/load rating are still unpublished. The controller's existing default is deliberately uncommissioned: measured thresholds and travel times are required before it permits operation. A case sensor cannot create a missing winding rating or replace fast jam protection. No claim of completed physical heat qualification is made.

## Smart-home behavior

ESPHome provides the local network connection to Home Assistant; use a template/custom cover adapter around the tested core, not independent unprotected GPIO switches. Expose cover.sunroom_transom, named Transom, with device_class window and OPEN/CLOSE/STOP only. Do not offer percentage positioning until there is measured actual-window position sensing. Publish open/closed only from valid complementary endpoint contacts; otherwise report unknown position or current motion accurately.

Home Assistant connects that cover to Google Home. Home Assistant Cloud is the straightforward optional paid route; its documented manual Google Assistant integration avoids the subscription but requires public HTTPS and more setup. Voice normally depends on internet; wall control and local motor protection continue without it. Google Home should see the cover, not the bare H-bridge outputs or ARM/reset control.

Changing mode disables Auto;choose the new mode,then explicitly enable Auto. Use one authoritative operating mode at a time:

- Manual: no automatic commands. Wall/voice commands are accepted subject to local protection.
- Indoor temperature: OPEN above75F for2minutes, CLOSE below70F for2minutes, hold state in between. Ten-minute automatic movement cooldown.
- Free cooling: the same indoor demand, but open only when outdoor air is55..85F and at least3F cooler than indoors. Close if indoor drops below70F, outdoors leaves the band, or outdoors rises to within1F of indoor. Outdoor temperature is a fresh real sensor in shade; a weather forecast is not a local measurement.
- Schedule: user-selected Home Assistant schedule helper requests open during its on periods and closed during off periods. No arbitrary daily times are silently chosen.

STOP, faults and physical limits have priority over every mode. Manual wall/voice commands disable automatic operation. Reboot starts disarmed and Auto off. Missing/stale temperature inhibits new temperature-based commands; it does not guess that closing is safe or undo a manual opening. In-flight motion remains protected locally by limits/current/temperature/runtime. No automatic retry after overload, thermal trip or timeout. Network reconnection must not replay retained movement commands. Duplicate requests cannot renew a motor timeout.

[policy.py](policy.py) is an executable, tested decision reference. [home_assistant_package.yaml](home_assistant_package.yaml) is the corresponding integration template. It consumes the device interface in [DEVICE_INTERFACE.md](DEVICE_INTERFACE.md). It cannot move an unbuilt controller, and the repository still has no routed PCB, fabricated carrier or flashed I/O/network adapter. These are explicit implementation boundaries, not hidden behind a ready-to-install claim.

## Evidence and purchase links

[Parts changes](PARTS.md), [connection schedule](wiring.csv), [sources](SOURCES.md), [tests](test_results.json), [calculations](sizing_results.json). Q17's CAD, STEP and current matching checks are in ../../revisions/rev-q-machined. Q16 is retained as the old comparison model and Git tag.
