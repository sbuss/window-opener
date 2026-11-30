# T16 stock strap research — 2026-11-29

Chosen: [Maker straight PLATE-STRIP-2](https://makerstore.cc/product/2-hole-joining-plate/)
($2.40) and [T PLATE-T-5](https://makerstore.cc/product/5-hole-t-joining-plate/)
($5.75), both 4 mm 6105-T5 with M5 clearance holes on 20 mm pitch. Manufacturer
states 40×18 and 60×60 mm overall sizes. The 18 mm T stem and 5.3 mm factory bore
remain nominal rather than fully dimensioned supplier drawings. Receipt check
precedes transfer of the shop modifications. No shipping quote/order was made.

The user's larger Newhouse strut fittings prompted this topology. The compact
joining plates fit the measured 5.34 mm insertion gap and 28 mm flat land.
The stock T is trimmed and drilled/filed; upper strip holes are filed. These
are modified stock pieces, not ready-made bolt-on fits or precision machining.

Chosen short spring: [Lee LCM125DA01M, current node 425281](https://www.leespring.com/compression-specific-new/425281).
Manufacturer catalog query response is retained in lee-spring-current.json;
selected_spring.json captures the selected row and $8.04 each for quantities1–19
from the product page. Stock inventory was not confirmed. OD7.55,ID5.05,wire1.25,
free12,rate28.852N/mm,solid6.875;all mm. The catalog's approximate140.36N at solid
is not a recommended working load. Older PDFs differ slightly from the current
rate;the current manufacturer JSON record is used.

The longer25mm member of that family was rejected:the bolt head would hit the
tube. The12mm spring clears in the sampled CAD motion;nominal loaded height8.124mm.
A below-T compression spring would push the moving housing in the wrong direction.
The spring therefore sits above the T and its bolt pulls the lower steel anchor
upward. Forward placement reduces needed force by about28% at the same hinge
moment and removes lateral offset. Actual tolerances/preload remain physical checks.

Steel anchor: [OnlineMetals7462](https://www.onlinemetals.com/en/buy/carbon-steel/0-25-x-0-5-carbon-steel-rectangle-bar-1018-cold-finish/pid/7462),
1/4×1/2inch1018 cold-finished bar,12inch listing$4.50 before shipping/tax. Cut88.9mm;
four clearance holes per template. Rear angle remains the prior stock section.
All cost figures are item prices,not a recomputed delivered-system total.

Full-rotation audit required one related pickup change:stock Eclipse N8014×2mm
magnets replace N8024×3mm. Use eight from a10pack;DigiKey4307-N801-ND:
https://www.digikey.com/en/products/detail/eclipse-magnetics-ltd/N801/16630803
The spring tie becomesM3×45. The entire magnet annulus,including0.1mm radial
and0.2mm rearward allowance,clears it in all sampled release states. TI's AJ
12mT maximum operate threshold is checked with a free-air60°C field screen;
real steel-backed pulse performance remains a commissioning test.

A stock AMPG ZSUM4.5X7-3-188 sleeve guides the small spring on that M3 bolt.
Manufacturer dimensions/tolerances:4.5OD±0.13,3.2ID+0.3/−0,7long±0.13mm:
https://newpim.ampg.com/public/assets/imgs/uploads/AMPG-Metrics-catalog.pdf
The guide floats rather than taking spring preload. It avoids machining a
spacer or relying on a freely wandering coil. Nominal spring length and maximum
sleeve length clear the moving seats in the sampled geometry.

## T16.1:use the factory pattern — 2026-11-29

Corrects the avoidable extra holes in T16. Use TWO identical Maker
PLATE-STRIP-3 straight straps60×18×4mm,$2.53each,plus the existing T plate$5.75.
All3plates=$10.81before shipping/tax. Upper strip is unmodified;the T stem
and lower strip's front edge receive only clearance cuts. Clamp and lower
anchor screws use their outside factory holes40mm apart;spring uses the T's
existing stem hole and lower strip center hole. No drilling/elongation or
extra Hall-wire hole. The drilled steel crossbar and its stock order disappear.
https://makerstore.cc/product/3-hole-joining-plate/

The upper's center factory hole and wider screw span are included in the new
net-section model. Its point-load bound uses a documented240MPa minimum
6105-T5 yield reference,assumed10%derating at60°C,and1.5design factor=144MPa.
The earlier125MPa generic upper-strip screen was not a manufacturer limit.
The other plate screens remain125MPa. No purchased assembly certificate or
actual hot material test is claimed.
https://catalogs.8020.net/data/uni19flx/011/html/export/80-20%20Inc.%20University%20Booklet.pdf
