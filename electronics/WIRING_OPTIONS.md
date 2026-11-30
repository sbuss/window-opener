# Controller placement and wiring — M5.3 decision record

The user established that the opener and wall switch are both in a hot sunroom. A cooler wall-box assumption is withdrawn. No undocumented externalNTC temperature cutoff or reset is implemented. TheNTC remains diagnostic and documentedDRV8874 hardwarethermal faults remain latched. SeeTHERMAL_GUIDANCE.md;no complete60°C assembly rating is claimed.

## Controller and driver at the opener

An external12V supply feeds the opener through one long two-conductor low-voltage power cable. The motor uses short local power leads. Hall5V/GND/OUT stay local. Both independentNC limit loops stay wired to the controller over short local runs. The Hall and limit sensors are outside the printed box,so they still need short leads through suitable entries;"one cable" means one long feed,not zero local sensor wiring. No mains voltage is introduced into the printed motor housing.

A wireless wall control sendsOPEN/CLOSE/STOP requests. Google Home/Matter remains another command source. Prefer a direct local radio path for the wall control so manual operation does not require a Google automation or internet. ESP-NOW is one feasible implementation on anESP32;it requires a compatible powered/battery wall transmitter and deliberate pairing/channel/retry design. A random Matter button is not a guaranteed direct-binding replacement. Google explicitly notes its app does not expose MatterBinding configuration for anOn/OffLightSwitch. No specific wireless switch or receiver has been selected,priced or implemented by this change.

Keep a directly wiredNC STOP and local recovery controls at the opener. A wirelessSTOP is a radio request,not an electrical interruption of enable. Existing firmware requires physicalSTOP and local acknowledgement after faults,and a local acknowledgement after boot;remote commands cannot perform that recovery. A wireless version must retain reachable local controls or explicitly redesign this interaction before release. Existing endpoint,current,timeout and temperature protections stay local and independent of radio delivery. Loss of a radioSTOP packet must not be described as harmless simply because limits exist.

The wall transmitter needs its own battery or supply and a documented temperature range for its actual placement. Many domestic wall controls have lower temperature limits than theESP32 module;do not assume interchangeability from aMatter logo. These are selection requirements,not a reason to add long sensor wiring.

The existing100x55mmPCB is still packaged for the wall box. Integrating it into the opener requires a CAD/PCB packaging revision,antenna clearance,NTC placement,connector/service access and hot testing. This document recommends that architecture;it does not claim that those changes have already been made.

## Existing architecture: controller in the wall box

Power supply connects at the wall controller. Nine long conductors go toward the opener/window:

| Circuit | Conductors | Purpose |
|---|---:|---|
| Motor |2|Reversible motor power;these same wires determine direction. No separate motor-control line.|
| Hall pickup |3|5V,ground,digitalpulse output.|
| Two independentNC endpoints |4|Two separate out/return loops.|

Conduit is a routing/protection choice,not an electronics requirement in itself. The chosen cable,location and physical protection must suit the installation. Current routed design uses conduit and a flexible service loop. Do not connect the low-voltage circuits to mains conductors or assume an arbitrary bundled cable has suitable conductor sizes.

This option has no wireless wall transmitter/battery;local buttons and physicalSTOP connect directly to the same controller. The board remains easier to service at the wall. Both locations still need their real temperature checked.

## Wired wall control with controller at the opener

An alternative keeps the controller at the opener but uses a thin5-conductor wall-control cable:OPEN,CLOSE,button common,and the existing separate2-wireNC STOP loop. This preserves the present electricalSTOP behavior. The12V power feed is still two motor-sized conductors. Total long routing would be7conductors instead of9,but only2 carry motor current and no Hall/limit signals run back to the wall. This is the simplest way to retain a directly wired wallSTOP if a cable is already being installed.

## Power-feed sizing

For a20ft one-way route,16AWG copper has about0.16ohm roundtrip resistance:approximately0.64V drop at4A,plus connection losses.14AWG reduces this to about0.10ohm/0.40V. Final selection must check startup voltage at the opener and the supply's actual placement/rating. Moving the driver does not remove the need for a motor-sized power cable.

## Sources checked2026-11-30

- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_now.html
- https://developers.home.google.com/matter/supported-devices
- https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/
- https://www.pololu.com/product/4035
- https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf

Status:no inventedNTC cutoff/reset;documenteddriver fault handling retained and host-tested;controller relocation and wireless wall control are proposed,not implemented or included as verified purchasable hardware.
