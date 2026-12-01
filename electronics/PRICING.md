# Stock electronics prices

Checked 30 November 2026. No custom PCB, stencil or assembly order is needed.

| Quantity | Part | Buy | USD |
|---:|---|---|---:|
|1|Adafruit 5885 ESP32-S3 Feather, 8MB, external antenna|[DigiKey](https://www.digikey.com/en/products/detail/adafruit-industries-llc/5885/22596418)|17.50|
|1|Pololu 1364 SMC G2 24v12, connectors soldered|[Pololu](https://www.pololu.com/product/1364)|149.08|
|1|Pololu 2858 D24V22F5 fixed 5V regulator|[Pololu](https://www.pololu.com/product/2858)|26.95|
|1|KYOCERA AVX 9000352F0-AE20L0100 w.FL antenna|[DigiKey](https://www.digikey.com/en/products/detail/kyocera-avx/9000352F0-AE20L0100/21442793)|4.58|
|1|Vishay 1N5819-E3/54, cut tape|[DigiKey](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5819-E3-54/1023527)|0.71|
|1 pack|Pololu 1710 female signal jumper wires, 6in, 10-pack|[Pololu](https://www.pololu.com/product/1710)|5.95|
| |**Three boards**| |**193.53**|
| |Boards, antenna and diode| |198.82|
| |Including signal-pigtail pack| |204.77|
|1 set|Adafruit 2880 locking USB-service pigtails|[DigiKey](https://www.digikey.com/en/products/detail/adafruit-industries-llc/2880/5875804)|0.75|
| |**Including USB service plug**| |**205.52**|

This is the replacement electronics subtotal, not the whole opener or a delivered quote. The controller is the main expense: it replaces custom current sensing, current limiting, directional limit handling and the independent command-timeout circuit with a documented, assembled product. The change simplifies assembly and servicing; it does not promise cheaper merchandise than the previous custom PCB estimate.

Use **two electronics shipments**: add the Feather, antenna, diode and service-plug pigtails to the existing DigiKey order; add the motor controller and regulator to the existing Pololu motor/spacer order. The Feather is $17.50 direct from Adafruit if DigiKey stock changes. Pololu lists the controller as rationed; recheck availability before ordering. Do not substitute a different controller or antenna connector without checking compatibility.

The retained adapter, fuse/holder, TVS, power connector/cable, Hall board, magnets and limit switches are listed in [installation_bom.csv](installation_bom.csv). The six board-mount screws and nuts join the existing hardware order; [hardware_bom.csv](../mechanical/hardware_bom.csv) gives installed quantities. Generic fastener links are specification-based, not newly quoted packs. Consumable wire, insulated splices, heat-shrink and printing are additional.

The old $418.08 merchandise subtotal and PCB-lot estimates describe a different configuration and are not current totals. Freight, tax and any duty have not been requoted for this revision; McMaster shipping remains unconfirmed by your instruction. No purchase has been made. [Extracted price evidence](stock/price_check.json) records this comparison without saving supplier webpages.

Removing the $14.95 terminal carrier and adding the $0.75 locking service plug saves **$14.20** in merchandise. All three boards now use M2 mounting screws; the carrier-specific M3 screws, nuts, washers and nylon spacers are removed. The Feather’s six soldered leads have separate loom restraint.
