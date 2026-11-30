# Rev C electrical and harness selections

Retain the purchased motor/driver/buck/current monitor and Rev B independent stop circuit. The following list resolves packaging and wiring; prices are not a checkout quote. The whole-project BOM is ../../revisions/rev-q-machined/output/bom.csv.

| Qty | Part | Purchase/manufacturer link | Use |
|---:|---|---|---|
| 1 | Seeed113991054 XIAO ESP32-C3 | [Buy](https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html) | Local control and ESPHome network adapter;plastic box,antenna clear |
| 1 | Adafruit3190 DRV8871 | [Buy](https://www.adafruit.com/product/3190) | 12V reversing motor driver;stock~2A limit is not motor protection |
| 1 | Adafruit904 INA219 | [Buy](https://www.adafruit.com/product/904) | Dedicated motor-branch current shunt;retain0.1ohm/full-speed calibration |
| 1 | Adafruit4739 MPM3610 5V | [Buy](https://www.adafruit.com/product/4739) | Logic supply;respect USB isolation |
| 1 | Hammond1554V2GY | [Part](https://www.hammfg.com/part/1554V2GY) | Shaded wall control station;reuse current selection |
| 1 | MeanWellGST60A12-P1J | [Buy](https://www.digikey.com/en/products?keywords=GST60A12-P1J) | External listed12V supply;prefer cooler adjacent room |
| 2 | OmronSS-01GL2 | [Buy](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-01GL2/369849) | Gold low-level NC/NO endpoints;mount/flags on actual linkage |
| 4 | Adafruit1505 NO panel pushbutton | [Buy](https://www.adafruit.com/product/1505) | OPEN,STOP,CLOSE and guarded internal ARM requests;not motor-power contacts |
| 2 | GenuineDS18B20+ | [Buy](https://www.digikey.com/en/products?keywords=DS18B20%2B) | Motor case and controller protection;fixed role/ROM identities |
| 1 | Adafruit5776 SHT41 | [Buy](https://www.adafruit.com/product/5776) | Room air,short cable,shade/ventilation |
| 4 | HG13-S-M16 166-21001 | [Supplier](https://www.hellermanntyton.com/products/non-metallic-conduit-systems/hg13-s-m16/166-21001) · [Buy/search](https://www.tme.eu/us/en/katalog/?search=166-21001) | One at mechanism,two at fixed junction,one at wall;purchase exactSKU |
| Cut length | HG-HI13 166-11501 | [Supplier](https://www.hellermanntyton.com/products/non-metallic-conduit-systems/hg-hi13/166-11501) · [Buy](https://www.rapidonline.com/hellermanntyton-166-11501-hg-hi13-helaguard-pa12-conduit-13mm-49-7420) | Flexible moving section;route<=3m total,400mm initial free loop,R75 |
| 4 | ALSS-M16 166-50126 | [Supplier](https://www.hellermanntyton.com/products/conduit-system-accessories/alss-m16/166-50126) · [Buy/search](https://www.tme.eu/us/en/katalog/?search=166-50126) | Defined3.5mm nut;do not dimension an unspecified included nut |
| 4 | AWS-M16 166-50501 | [Buy](https://www.tme.eu/us/en/details/aws-m16/seals/hellermanntyton/166-50501/) | Seal at all four conduit fittings |
| Cut lengths | Alpha3051 stranded22AWG | [Supplier](https://www.alphawire.com/en/products/wire/hook-up-wire/premium/3051) · [Buy/search](https://www.digikey.com/en/products?keywords=Alpha%203051) |10marked insulated conductors in main route;head-only flex needs5 |
| 1 | Hammond1554B2GY | [Part](https://www.hammfg.com/part/1554B2GY) | Accessible fixed-frame passive branch junction,65x65x40;not a moving enclosure |
| 2 | LAPP53111200 with53119100 nuts | [Buy/search](https://www.digikey.com/en/products?keywords=53111200) | Fixed junction's small incoming/travel-limit cable branches only;reuse2oldglands,none on motor housing |
| Two branch lengths | Alpha5103C3x22AWG cable | [Buy/search](https://www.digikey.com/en/products?keywords=Alpha%205103C) | One fixed cable to each limit switch;max5.436OD fits the reused3.5-7mm glands. No moving motor cable jacket needed. |
| 1+4 | WAGO221-413 plus221-412 | [Buy/search](https://www.digikey.com/en/products?keywords=WAGO%20221-413) | One3way terminal splits limit5V common;four2way terminals join NC/NO returns. Motor/sensor wires can pass through without joints. |

The fixed junction serves as the branch between motor+sensor flex and frame limits. The ten-conductor protected main run uses individual3051 wires in conduit;the five motor/sensor wires continue through the junction to the flex section. Two5103C cables branch to the two frame limit switches. Their two COM conductors join the common5V wire at the three-way terminal. The four NC/NO conductors use four two-way terminals. Buying an unnecessary whole cable reel is not part of the recommendation. Fixed routing length and field-installed junction holes are installation work.

The Rev B hardware interlock/watchdog components must also be purchased;they are not inside the XIAO: twoSN74LVC2G17 buffers,oneSN74LV21A dual4-inputAND,oneSN74LVC2G04 inverter,TPS3431watchdog,SN74LVC1G74permitlatch,TPS3808G33supervisor,MCP23008andDS2482S-100+. Exact orderable package selections,passives and module mounting belong in the carrier schematic/BOM;do not call this a Gerber-ready board. These parts are added to the whole-project design BOM with datasheet/orderable-SKU links.
