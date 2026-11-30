# Motor selection audit — 23 October 2026

**Superseded for selection:** the user subsequently specified a10–15second
stroke,15–20pulley turns and a possible10lbf pull. The loose rope also needs
seating tension,so that hand-force estimate is not confirmed net turning force.
See the [new requirements](../fast-drive-2026-10-23/README.md). The following audit
is preserved for its earlier5lbf/slow-travel assumptions; its recommendation is
not the current buying instruction.

**Keep the selected $15.58 E-S Motor for the attended prototype.** Its catalog
rated output torque and speed suit the estimated load, and its interfaces match
the checked T7 assembly. A broader search found a cheaper DigiKey motor and
properly comparable low-speed alternatives. The earlier Pololu-only comparison
was too narrow to support a general price conclusion.

This is a catalog sizing and digital-interface audit. It does **not** establish
hot-service capability or prove traction on the actual old pulley. The user
clarified that the space may top out around **140°F**; this is an estimate,
not a measured maximum. **150°F is not a hard requirement**, and lack of a
150°F rating is not by itself grounds to reject a candidate. No motor
has been substituted, no native CAD or supplier geometry changed, and no order
placed. Prices below exclude freight and tax.

## Required torque and speed

Inputs are the user's **approximately 5 lbf rope pull**, measured 126 mm pulley
OD, and selected 50.8 mm drive-wheel OD. The pull is an estimate, not a measurement
of peak breakaway or worst-position force. Conservatively use the pulley outer
radius for the rope; a rope sitting deeper in the groove reduces the calculated
requirement. Existing worm/thread losses are already included in the rope pull
and must not be counted again.

```
5 lbf = 22.24 N
Pulley torque = 22.24 N × 0.063 m = 1.401 N·m
Motor torque = 1.401 × (25.4 / 63) = 0.565 N·m
Pulley speed = motor speed × (50.8 / 126) = motor speed × 0.4032
```

I use **2× estimated running torque**, or **1.130 N·m rated output torque**, as
the selection target for this old, uncertain mechanism. This is an engineering
reserve choice, not a universal standard or a guarantee against every jam.
Stall torque is not a usable continuous rating.

At 3, 5, 7.5 and 10 lbf, required motor torque is respectively **0.339, 0.565,
0.847 and 1.130 N·m**. The selected motor's rated margin falls from 2.40× at
5 lbf to 1.20× at 10 lbf. All conclusions depend on the pull estimate.

## Properly comparable catalog motors

These are 12 V reversible geared motors. Speeds below are **at rated load**,
not advertising/no-load speeds. Torque reserve is rated torque divided by the
0.565 N·m estimated demand. The 15-turn times are illustrative: the user reported
over a dozen turns, not an exact 15-turn travel.

| Motor / buying link | Price | Rated torque | Rated RPM | Reserve | Minutes for 15 pulley turns at rated RPM |
|---|---:|---:|---:|---:|---:|
| [Selected E-S 37SG-3530-270K-EN, RobotShop](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm) | $15.58 | 1.353 N·m | 14 | 2.40× | 2.66 |
| [DFRobot FIT0492-A, DigiKey](https://www.digikey.com/en/products/detail/dfrobot/FIT0492-A/7087165) | $11.90 | 0.883 N·m | 45 | 1.56× | 0.83 |
| [ServoCity 638264](https://www.servocity.com/16-rpm-hd-premium-planetary-gear-motor/) | $39.99 | 2.059 N·m | 15.6 | 3.65× | 2.38 |
| [ServoCity 638266](https://www.servocity.com/23-rpm-hd-premium-planetary-gear-motor/) | $39.99 | 2.059 N·m | 22 | 3.65× | 1.69 |
| [McMaster 6409K16](https://www.mcmaster.com/6409K16/) | $72.64 | 2.825 N·m continuous | 15 | 5.00× | 2.48 |
| [Nidec HG37-300-AA-00, DigiKey](https://www.digikey.com/en/products/detail/nidec-components-corporation/HG37-300-AA-00/14553408) | $30.52 | 0.588 N·m | 14.5 | 1.04× | 2.57 |

The **DigiKey DFRobot option is $3.68 cheaper and could move the estimated load**.
Its faster speed is not inherently disqualifying. It misses the selected 2×
reserve, however, and requires a separate interface and starting-current check.
It is a credible alternative, not an approved drop-in replacement. Its
[manufacturer specifications](https://www.dfrobot.com/product-1471.html) explicitly
distinguish 9 kgf·cm rated torque from the advertised 26 kgf·cm locked-rotor torque.

The Nidec is genuinely similar in speed and diameter, but only 4% above the
estimated load. Reject it for this uncertain mechanism. The listing showed zero
stock with incoming stock estimated January 2027. Its
[manufacturer data](https://www.nidec-components.com/j/catalog/dc-geared-motor/hg37.pdf)
give the rated/allowable torque; a much higher stall figure does not override it.

The ServoCity motors have enough torque but cost $24.41 more. The McMaster motor
has enough torque at the right speed but costs $57.06 more and is much larger.
Their purchase prices alone do not represent the cost of fitting them.

## Mechanical interfaces and electrical loading

The selected exact 270:1 motor drawing confirms the **37 mm gearcase, 6 mm D
shaft and 21.5 ±0.5 mm shaft length**. The drawing's 26.5 mm gearbox plus 47 mm
motor/encoder body gives 73.5 mm behind the shaft. T7 uses the 37 mm stock clamp
and 6-to-6 mm coupling, with 12.5 mm motor insertion, 11 mm axle insertion and
1.5 mm shaft-end gap. Its 27 mm shaft height matches the separate stock bearing
mount. The selected tire loads those bearings, not an unsupported motor shaft.
The existing nominal interface reports remain tied to the unchanged native hash.
Purchased tolerances, clamp grip and actual alignment still require receipt checks.

The DFRobot has the same broad 37 mm/6 mm interface, but a 20 mm shaft and
unreconciled complete body/boss/clamping envelope. The ServoCity motors require
a **32 mm clamp**, have 18 mm shafts and approximately 98 mm bodies, versus
73.5 mm for the selected motor. McMaster uses a **5/16 inch (7.94 mm) shaft**,
an 88.9 × 69.85 × 76.2 mm case, and 36.32 mm base-to-axis height. None of these
candidates is certified to fit the present CAD solely because it has sufficient
torque. No untested substitution has entered the buying list.

Selected catalog current is **0.48 A rated / 1.6 A stall**. Linear interpolation
between the published no-load and rated points estimates **0.24 A / 16.6 RPM**
at the 5 lbf load, or about 2.24 minutes for 15 turns at 12 V. This is not a
guaranteed speed/current curve. Existing hot-wire resistance gives approximately
0.31 V drop at that estimated current, or 0.61 V at catalog rated current,
before contacts and limit-bypass diode loss. Thus allow roughly **2–3 minutes**
for the illustrative 15-turn travel, rather than promising exact installed speed.

The selected 12 V / 2.08 A supply exceeds the motor's published 1.6 A stall
current at nominal voltage. The DFRobot is 0.68 A rated / 2.19 A stall; ServoCity
lists 0.9–1.2 A rated but 20 A stall; McMaster lists 1.4 A full-load with no stall
current established here. Substitution requires checking supply-limited starting,
switch DC motor duty and fault behavior, not simply comparing running amperage.
The M1 2 A fuse protects wiring and does not reliably clear a 1.6 A motor stall.
Hold-to-run and working endpoint limits remain required.

## Traction and heat are separate gates

T7's existing load calculation predicts **59.2–85.4 N normal force** across its
setup cases. With an assumed friction coefficient of 0.4, a 5 lbf tangential
force requires 55.6 N. The lowest modeled traction reserve is therefore only
**1.064×**, or 6.4%. Friction is unmeasured; dust, surface condition, runout and
alignment affect it. The 2.40× motor reserve is not a whole-assembly reserve.
Do not increase preload without rechecking mount, bearing and contact loads.

At the estimated 5 lbf operating point the motor power balance gives about
**1.91 W loss**; at its catalog rated point, about **3.78 W loss**. These are
electrical-input-minus-shaft-output estimates, **not temperature predictions**.
No winding thermal resistance, hot-duty curve or allowable ambient temperature
is published in the selected motor's archived datasheet. Accordingly, this audit
cannot establish its allowable hot ambient from catalog information alone.
Intermittent operation reduces average
heating but does not by itself prove a hot 2–3 minute stroke is acceptable.

Both ServoCity sheets specify operating ambient **−10 to +60°C (140°F max)**,
which reaches the revised approximate peak estimate, with no temperature
headroom. They remain candidates on temperature grounds; they are not rejected
for failing to cover 150°F. Their published ambient limit is useful evidence
that is absent for the selected motor, although the larger body, higher price
and electrical integration still make the selected motor preferable for the
attended prototype. McMaster's
266°F figure is **Class B insulation**, not a permissible ambient temperature.
The earlier 150°F calculation may remain as a conservative stress case; it is
not a procurement gate. The existing wire-drop calculation also retains its
conservative 65.6°C copper resistance rather than reducing its allowance.
Hot-service approval needs manufacturer limits plus a loaded hot-run check;
it cannot be inferred from torque margin or a room-temperature CAD fit.

## Evidence and reproducibility

- [Machine-readable specifications and source URLs](motors.json).
- [Reproducible sizing calculation](calculate.py) and [results](calculations.json).
- [Exact selected motor drawing archived 14 October](../interface-audit-2026-10-14/motor_drawing.pdf),
  SHA256 `73fa488352b9e4122c6eab6dd784c6fe196745f86e4d7bc14b963f16f9c5b5fc`.
  The 270:1 / 12 V row and dimensions were visually checked. A separate search
  result for another ratio is not the selected motor's drawing.
- [ServoCity 638264 drawing/specification](../thermal-audit-2026-10-15/ServoCity638264.pdf)
  and [638266 drawing/specification](../thermal-audit-2026-10-15/ServoCity638266.pdf).
- [McMaster product-page evidence](McMaster_6409K16.txt), read in the browser.
- T7 [mount interfaces](../../revisions/rev-t7-measured-fit/output/mount_alignment_checks.json),
  [coupling/geometry](../../revisions/rev-t7-measured-fit/output/geometry_checks.json),
  [load calculation](../../revisions/rev-t7-measured-fit/output/load_checks.json), and
  M1 [wire-route calculation](../../controls/manual-m1/verification.json).

Native SHA256 remains
`bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc`.
The approved stock basket remains **$326.57**, excluding fabrication, printing,
freight and tax. No complete DigiKey/McMaster replacement basket or delivered
price difference is established by this motor audit.
