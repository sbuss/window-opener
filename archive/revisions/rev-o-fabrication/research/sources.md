# Procurement and design evidence — checked2026-10-14

BOM links in `PARTS_LIST.csv` are the maintained purchasing references. An exact SKU with a size-selector link is distinguished from a confirmed exact product URL. Price blanks mean no refreshed price, not free. Website accessibility does not prove inventory or mechanical fitness.

## Spring and pivot

- [Lee LTR078N01S](https://www.leespring.com/product/torsion-spring-ltr078n01s-stainless-steel): RH stainless,1.98mm wire,16.69mm free OD,4.25coils,10.62mm body,50.8mm legs,90deg free angle and rated deflection;1101.6Nmm torque at90deg. Rate12.24Nmm/deg inferred by division. Two at70deg give1713.6Nmm total. Listed$13.80 each. [Manufacturer catalog](https://www.leespring.com/sites/default/files/2023-03/lee-spring-catalog-us.pdf), printedp289: stainless factor0.933 relative to listed music-wire torque. Model dimensions are a loaded approximation; no fatigue or elastic FEA claimed.
- [igus Q](https://www.igus.com/iglide-ibh/flange-bearings/product-details/iglide-q-m), QFM-0608-03:6/8/12mm diameters,3mm total width,1mm flange. [igus bearing-fit tables](https://www.igus.com/contentData/Product_Files/Download/pdf/2016%20iglide%20section.pdf) specify8.000–8.015mm housing holes for8mm OD bearings. A raw laser hole is not anH7 hole.
- [McMaster shoulder-screw table](https://www.mcmaster.com/products/low-profile-shoulder-bolts/):90323A469,18-8stainless,6mm shoulder40mm long,10×3mm head,M5x0.8 thread6mm. Source table provides geometry; unit price not exposed.
- ServoCity1512-0008-0080 and1514-0010-0060 are discontinued. Current replacements are [1521-0008-0080](https://www.servocity.com/1521-series-6mm-id-spacer-8mm-od-8mm-length-4-pack/) and [1522-0010-0060](https://www.servocity.com/1522-series-8mm-id-spacer-10mm-od-6mm-length-4-pack/), each$3.49/4pack. Same nominal dimensions; actual nested running fit still needs a bench check.

## Housing and cutting

- [nVent CADDY catalog](https://www.nvent.com/sites/default/files/dam/cmc-usen.pdf),454005:26–28mm OD clamp range,3/8inch cap nut. [Older manufacturer dimensional catalog](https://www.nvent.com/sites/default/files/acquiadam/assets/M548C.pdf) gives23.01875mm band width and closureM6x25. Neither supplies the35mm boss radius or usable female depth assumed in the layout. Manufacturer discontinued status and distributor availability remain a purchase gate. Suspension load rating is not a torque-grip rating.
- [SendCutSend checklist](https://sendcutsend.com/faq/do-you-have-a-file-setup-checklist/):1:1 closed profiles, correct units, no extra drawing geometry. [6061](https://sendcutsend.com/materials/6061-aluminum/) and [feature/tolerance guidance](https://sendcutsend.com/blog/basic-tolerances-and-cut-feature-relationships/) inform nominal clearances. [Kerf guidance](https://sendcutsend.com/faq/what-is-the-size-of-your-laser-kerf/): no customer kerf compensation. Small parts may not qualify for supplier deburring; hand deburring specified.

## Cable / controls

- [Alpha1172C](https://www.alphawire.com/products/cable/alpha-essentials/communication-and-control-cable/1172c/):22AWG two conductors,4.17mm nominal /4.42mm maximum OD,80C range, minimum bend radius10xOD. The initially considered Adafruit PG7 gland only accepts up to4.29mm, so it was rejected.
- [LAPP SKINTOP table](https://products.lappgroup.com/online-catalogue/cable-glands/skintop-cable-glands-plastic-metric/standard/skintop-st-m.html?format=pdf):53010000 isM12x1.5 long-thread black,3.5–7mm cable range,15mm thread. [Matching locknut drawing](https://imager.lapp.com/e/lapp/IxNMTvvLiYtWEfUsJRUaNg~~/DB53119000EN.pdf):53119100,17mmAF,18.7mm outer diameter,5mm thick. Rear12.5mm hole accommodates maleM12 clearance. Cable sweep/gland body are not in CAD.
- [Littelfuse holder](https://www.littelfuse.com/assetdocs/littelfuse-fuse-holder-ato-fhac-datasheet-rd1?assetguid=272e0b1a-a576-4173-8740-c1eb469efd79) and [0287002.U](https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893): matchedATO/ATC holder and2A fuse; MINI fuse not compatible.
- [C&K7101SYZQE](https://www.digikey.com/en/products/detail/c-k/7101SYZQE/25966):5A28VDC SPDT. One throw left unused/insulated makes a physicalON/OFF disconnect.
- Basic and smart-control architecture remains [CONTROL_SPEC.md](../../../controls/CONTROL_SPEC.md). End-limit field mounting and smart firmware are not complete. BOM does not imply automatic operation is ready.
