# Rev G — catalog parts and fit status

The motor module uses purchased parts only: no metal cutting/drilling, custom shaft, printed tire carrier, or fabricated housing collar. Original vendor STEP files are retained in `cad/vendor/`. The two limit stations are checked as separate assemblies; their final positions and fastening to the window structure are still open.

**Drive module: $165.59.** Two stock endpoint mounting stations add **$9.57**. Basic electrical parts/allowances add **$66.74**: **$241.90 before shipping and tax**, including full fastener packs. Adding controller/current/temperature hardware brings the listed budget to **$265.70**. Firmware and installation are not included; the manual circuit alone has no jam timeout. Reusing a suitable regulated 12 V supply saves $24.95. Reusing an existing Home Assistant room sensor saves $5.95.

These are economical documented candidates, not a claim of the lowest delivered price. The motor is a RobotShop marketplace item fulfilled by E-S Motor; do not assume RobotShop free shipping covers it. Most mechanics share one ServoCity order; wheel and Nub share one AndyMark order. Compare clamp freight with a local equivalent meeting the stated band range/width. Do not spend more merely to reach free-shipping thresholds. Listed electrical miscellaneous/box prices are allowances, not exact completed baskets.

**Ordering hold points:** rope pull is estimated at 5 lbf, with its actual peak unmeasured; the spring's required tension and band grip are unproven; the broad tire must seat on the real rims without walking off; actual end-limit positions/frame screws and guard/catch are not finalized. Buy the trial wheel/mount components knowing this is a bench-fit revision. Do not treat the complete list as installation-ready.

## Drive — $165.59

| ID / part | Need / buy | SKU | Pack price / total | Fit note |
|---|---|---|---|---|
| M01 · [GM37 12 V 18.5 rpm gearmotor with encoder](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm) | 1 / 1 × 1 | 37SG-3530-270K-EN 12V | $15.58 / **$15.58** | 6 x 21.5 mm shaft; 37 x 26.5 mm gearbox, same modeled envelope. Supplier rated 14 rpm / 1.353 Nm / 0.48 A; stall 1.6 A. Selected for estimated 5 lbf pull, about 2.2x rated torque reserve. Family shaft offset 7 mm retained; actual wire exit/traction need trial; encoder unused. |
| M02 · [2 inch black 60A Stealth wheel](https://andymark.com/products/stealth-and-sushi-wheels?variant=44493373898924) | 1 / 1 × 1 | am-3156_blk | $7.20 / **$7.20** | Choose BLACK, 2 inch, 8 mm Nub bore. Width 25.4 mm spans 22.225 mm pulley rims. It does not enter the groove. Traction/contact remain a bench test. |
| M03 · [6 mm D-bore single-boss HD Nub](https://andymark.com/products/hd-nubs) | 1 / 1 × 1 | am-4308 | $2.00 / **$2.00** | Correct 16 mm bolt-circle wheel adapter. Includes its set screw; do not substitute a 16 mm square-pattern hub. |
| M04 · [96 mm full-height U-channel](https://www.servocity.com/1120-series-u-channel-3-hole-96mm-length/) | 1 / 1 × 1 | 1120-0003-0096 | $6.99 / **$6.99** | Fixed to tube using two bands; channel open downward. |
| M05 · [192 mm low-side U-channel](https://www.servocity.com/1121-series-low-side-u-channel-7-hole-192mm-length/) | 1 / 1 × 1 | 1121-0007-0192 | $9.99 / **$9.99** | Moving motor tray. The full-height version collides with the tire. |
| M06 · [38 mm steel hinge](https://www.servocity.com/2902-series-hinge-5-hole-38mm-length/) | 2 / 2 × 1 | 2902-0005-0038 | $7.99 / **$15.98** | Two hinges share one axis. Steel leaves tapped M4; catalog geometry checked, structural rating not supplied. |
| M07 · [40 x 40 mm aluminum grid plate](https://www.servocity.com/1116-series-grid-plate-5-x-5-hole-40-x-40mm/) | 2 / 2 × 1 | 1116-0040-0040 | $2.29 / **$4.58** | Two stock plates support hinges on low-side channel. |
| M08 · [37 mm clamping motor mount](https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/) | 2 / 2 × 1 | 1400-0032-0037 | $8.99 / **$17.98** | Two mounts on gearbox, pinch screws toward spring side. Four 10 mm risers match eccentric motor shaft height. |
| M09 · [6 mm pillow block / bearing post](https://www.servocity.com/1602-series-1-side-2-post-pillow-block-6mm-bore/) | 2 / 2 × 1 | 1602-0032-0006 | $7.99 / **$15.98** | One each side of wheel, supported on 3 mm risers. |
| M10 · [6 mm D-shaft, 100 mm long](https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-100mm-length/) | 1 / 1 × 1 | 2101-0006-0100 | $4.29 / **$4.29** | Uncut stock length; 6 mm round bearings accept its D profile. |
| M11 · [6 mm to 6 mm flexible clamp coupling](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/) | 1 / 1 × 1 | 4002-0006-0006 | $6.99 / **$6.99** | 12.5 mm motor insertion, 11 mm roller shaft insertion, 1.5 mm gap between shaft ends. |
| M12 · [6 mm shaft clamping collar](https://www.servocity.com/2910-series-aluminum-clamping-collar-6mm-id-x-19mm-od-9mm-length/) | 2 / 2 × 1 | 2910-0919-0006 | $4.49 / **$8.98** | Integral standoff faces bearing inner ring. Front collar needs listed 2 mm spacer. |
| M13 · [8 mm OD extension spring, 48–80 mm eye spacing](https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/) | 1 / 1 × 1 | 2915-0001-0002 | $5.49 / **$5.49** | Trial spring only: installed length about 67.4 mm, released about 74.9 mm. Published maximum load is not a spring rate; measure preload before use. |
| H01 · [M4 ID spacer, 6 mm OD, 10 mm long](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/) | 4 / 1 × 4 | 1502-0006-0100 | $2.29 / **$2.29** | Four motor-mount risers. |
| H02 · [M4 ID spacer, 6 mm OD, 3 mm long](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-3mm-length-4-pack/) | 10 / 3 × 4 | 1502-0006-0030 | $1.79 / **$5.37** | Four bearing risers, four moving hinge spacers, two spring-eye spacers. Buy three packs. |
| H03 · [M4 ID spacer, 6 mm OD, 6 mm long](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-6mm-length-4-pack/) | 4 / 1 × 4 | 1502-0006-0060 | $1.99 / **$1.99** | Fixed hinge spacing. |
| H04 · [4 mm ID / 7 mm OD / 0.50 mm shim](https://www.servocity.com/2807-series-stainless-steel-shim-4mm-id-x-7mm-od-0-50mm-thickness-12-pack/) | 4 / 1 × 12 | 2807-0407-0500 | $2.29 / **$2.29** | One beside each moving hinge spacer to compensate for 2.5 mm grid-plate thickness. |
| H05 · [6 mm ID / 8 mm OD / 2 mm shaft spacer](https://www.servocity.com/1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/) | 1 / 1 × 4 | 1521-0008-0020 | $2.29 / **$2.29** | Front bearing inner ring to collar, clears retaining shoulder. |
| H06 · [M4 socket-head screw, 9 mm](https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-9mm-length/) | 4 / 1 × 25 | 2800-0004-0009 | $3.29 / **$3.29** | Moving plate/hinge: 2.5 +3 +0.5 +3 mm thread engagement. |
| H07 · [M4 socket-head screw, 12 mm](https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-12mm-length/) | 12 / 1 × 25 | 2800-0004-0012 | $3.59 / **$3.59** | 4 bearing, 4 fixed hinge, 4 grid-plate bolts. Verify thread bottoming when assembling. |
| H08 · [M4 socket-head screw, 16 mm](https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-16mm-length/) | 6 / 1 × 25 | 2800-0004-0016 | $3.79 / **$3.79** | 2 spring anchors. Same bag provides 4 bolts for the separate limit stations. |
| H09 · [M4 socket-head screw, 18 mm](https://www.servocity.com/2800-series-zinc-plated-steel-socket-head-screw-m4-x-0-7mm-18mm-length-25-pack/) | 4 / 1 × 25 | 2800-0004-0018 | $3.89 / **$3.89** | Motor clamp feet: 2.5 mm channel +10 mm spacer +5.5 mm thread engagement. |
| H10 · [M4 flat washer, 8 mm OD / 1 mm thick](https://www.servocity.com/2801-series-zinc-plated-steel-washer-4mm-id-x-8mm-od/) | 12 / 1 × 25 | 2801-0004-0008 | $1.99 / **$1.99** | 4 under plate nuts and 4 capturing spring eyes. Same bag provides 4 limit-station washers. |
| H11 · [M4 nylon-insert locknut](https://www.servocity.com/m4-x-0-7mm-nylock-nut/) | 10 / 1 × 25 | 2812-0004-0007 | $2.99 / **$2.99** | 4 plate nuts, 2 spring anchors; same bag provides 4 limit-station nuts. |
| H12 · [6-32 socket-head screw, 1-1/4 inch](https://www.servocity.com/6-32-socket-head-screws/) | 4 / 1 × 25 | 632128 | $4.79 / **$4.79** | 25.4 mm wheel +6.35 mm aluminum Nub engagement. No separate nut. Avoid overtightening plastic hub. |
| M14 · [SAE 44 full-316 stainless worm-band clamp](https://hcl-clamping.com/products/ideal-tridon-1-2-worm-gear-hose-clamp-full-316ss-marine-grade) | 2 / 2 × 1 | Ideal-Tridon 6744-6 / TRI-67-6-HG-44 | $2.50 / **$5.00** | 32–82 mm diameter range; 12.7 mm band. Modeled wrap perimeter 220.5 mm (~70.2 mm equivalent circle), around BOTH tube and channel. Routing and screw case are envelopes; grip/bending need a trial. Do not choose by tube diameter alone. |

## Endpoint hardware — $9.57

| ID / part | Need / buy | SKU | Pack price / total | Fit note |
|---|---|---|---|---|
| L01 · [Stock plastic micro-switch mounting kit](https://www.servocity.com/1207-series-switch-mount-32-1-2-pack/) | 2 / 1 × 2 | 1207-0032-0001 | $4.99 / **$4.99** | Includes two small screws per mount; nominal 9.5 mm pitch and 6.4 mm switch body fit checked against SS-01GL2 envelope. Installed endpoint position is not finalized. |
| L02 · [40 x 40 mm stock grid plate](https://www.servocity.com/1116-series-grid-plate-5-x-5-hole-40-x-40mm/) | 2 / 2 × 1 | 1116-0040-0040 | $2.29 / **$4.58** | One per limit station. M4 bolts/nuts/washers from drive bags. Frame attachment and lever strike points require real open/closed poses; no custom metal plate needed. |

## Control — $66.74

| ID / part | Need / buy | SKU | Pack price / total | Fit note |
|---|---|---|---|---|
| E01 · [Adafruit DRV8871 reversible motor driver, 3190](https://www.adafruit.com/product/3190) | 1 / 1 × 1 | E01 | $7.50 / **$7.50** | 12 V compatible, 3.3/5 V logic. Factory roughly 2 A regulation is NOT a stall cutoff for selected motor. |
| E02 · [Adafruit MPM3610 5 V buck converter, 4739](https://www.adafruit.com/product/4739) | 1 / 1 × 1 | E02 | $6.95 / **$6.95** | 12 V input to 5 V logic supply; reused when adding ESP32. Not a linear 7805. |
| E03 · [Omron/Aratas SS-01GL2 roller lever switch, gold contacts](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-01GL2/369849) | 2 / 2 × 1 | E03 | $4.72 / **$9.44** | Gold low-level contacts, COM/NC interrupt corresponding driver logic input. Stock L01/L02 mount replaces earlier fabricated switch bracket. See separate fit CAD. |
| E04 · [Adafruit 1505 16 mm momentary NO pushbutton](https://www.adafruit.com/product/1505) | 2 / 2 × 1 | E04 | $0.95 / **$1.90** | Label OPEN and CLOSE. Reused as smart-controller inputs later. |
| E05 · [Adafruit 352 12 V 5 A regulated enclosed supply](https://www.adafruit.com/product/352) | 1 / 1 × 1 | E05 | $24.95 / **$24.95** | Conservative documented option, not the cheapest possible. Reuse a sound listed 12 V DC regulated adapter rated >=2 A if available. Verify center-positive plug. More amps do not force more current into motor; fuse the load. |
| E06 · [Fuse holder + 2 A fuse + reachable 12 V master switch + wiring/connectors/capacitors/resistors](https://www.mcmaster.com/products/fuse-holders/) | 1 / 1 × 1 | E06 | $10.00 / **$10.00** | Allowance for 2 A fuse/holder, >=12 V DC 3 A master switch, wire, terminal blocks, jack, strain relief, 1k pulldowns and suppression capacitors. Select final cable lengths and enclosure connectors on site. |
| E07 · [Enclosed electronics box and button panel](https://www.homedepot.com/b/Electrical-Electrical-Boxes-Conduit-Fittings-Boxes-Brackets/N-5yc1vZbohn) | 1 / 1 × 1 | E07 | $6.00 / **$6.00** | Reusable or catalog plastic enclosure. Button holes in plastic are allowed; no custom fabricated metal. Exact box and cable entries not selected. |

## Automation add-on — $23.80

| ID / part | Need / buy | SKU | Pack price / total | Fit note |
|---|---|---|---|---|
| S01 · [Seeed XIAO ESP32-C3, 113991054](https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html) | 1 / 1 × 1 | S01 | $4.90 / **$4.90** | Wi-Fi controller; use non-strapping GPIO assignment in CONTROL_SPEC. Device firmware still needs implementing. |
| S02 · [Adafruit INA219 0.1 ohm high-side current sensor, 904](https://www.adafruit.com/product/904) | 1 / 1 × 1 | S02 | $9.95 / **$9.95** | Also needed for the specified local overload trip. INA219 measures only motor-driver branch; firmware is still required. It provides no independent cutoff. |
| S03 · [Adafruit SHT41 room temperature/humidity sensor, 5776](https://www.adafruit.com/product/5776) | 1 / 1 × 1 | S03 | $5.95 / **$5.95** | Shaded room-air sensor, 3.3 V I2C. Place away from motor/roof. Existing suitable HA room sensor can replace it. |
| S04 · [Small I2C leads, 1N5819 diode, 10k pull-downs and controller wiring](https://www.adafruit.com/category/306) | 1 / 1 × 1 | S04 | $3.00 / **$3.00** | Do not put 5 V on ESP32 GPIO. Reuse buck, driver, limits and buttons. No new motor mechanics. |

## Why these particular interfaces

- The tire is 25.4 mm wide and the pulley is 22.225 mm wide, leaving 1.5875 mm nominal overhang per side. The 6.35–9.525 mm rope groove is much narrower than the tire: contact is on the two outer rims. The real rounded lip profile and tread shoulder reduce the usable alignment margin; a static CAD overlap is not traction proof.
- Wheel and Nub use a **16 mm bolt circle**. A goBILDA **16 mm square** hub does not match. The Nub is clocked 45° relative to its supplier datum; its 6 mm D bore matches the stock shaft. The 6 mm shaft also fits the round 6 mm bearings.
- Low-side channel is essential for the 50.8 mm wheel. The roller center is 27 mm above its tray, on 24 mm-high bearing posts plus 3 mm spacers. The selected motor shaft is 7 mm off the gearbox center, so its mounts need 10 mm spacers.
- Fixed hinge spacers are 6 mm. Moving hinge spacers are 3 mm plus 0.5 mm shims outside 2.5 mm grid plates. These are catalog dimensions; no spacer cutting is needed.
- The two bands wrap the full fixed channel and existing tube. The equivalent diameter is only a length screen; a noncircular clamp's load capacity cannot be inferred from its nominal hose size.

See [assembly and limitations](README.md), [motion review](output/motion_review.html), [machine-readable prices](parts_list.csv), and [saved verification](output/verification.json). The former root parts list describes Rev A and is superseded for mechanics by this list.
