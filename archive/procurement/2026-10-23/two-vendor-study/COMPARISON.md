# DigiKey + McMaster purchasing feasibility — 23 October 2026

**Motor comparison superseded by the [six-motor sizing audit](../../../research/motor-sizing-2026-10-23/AUDIT.md).**
The earlier Pololu example below was not representative of available motors.
DigiKey's $11.90 DFRobot FIT0492-A is $3.68 cheaper than the selected motor and
exceeds the estimated running demand, although its 1.56× rated torque reserve
misses the audit's 2× selection target. A comparable 15 RPM McMaster motor was
also found. The historical $47.10 example is not a general consolidation premium.
Neither alternative has been approved as a drop-in. The user subsequently clarified
that about 140°F is an estimated peak; 150°F is not a hard requirement.

The current T7 design does not have a verified complete basket from only these
two storefronts. This is a sourcing comparison, not a replacement BOM or a new
CAD release. The approved buying list remains unchanged at $326.57 before
fabrication, printing, freight and tax.

## What is already covered

| Current fulfillment group | Stock subtotal |
| --- | ---: |
| McMaster-Carr | $101.62 |
| DigiKey electronics | $128.80 |
| Winco hinge, bought through DigiKey Marketplace | $14.72 |
| Already ordered through those two websites | **$245.14** |
| All other current vendors | **$81.43** |

The other $81.43 comprises goBILDA $49.15, AndyMark $9.20, BelMetric $7.50
and E-S Motor through RobotShop $15.58. Standard hardware has plausible
McMaster alternatives, but no full equivalent hardware basket was quoted or
validated here. In particular, finishing-washer seats cannot be assumed equal
from thread size alone. The selected goBILDA mount/cartridge interfaces and
AndyMark wheel/hub were not found at either requested supplier. goBILDA's
[distributor list](https://www.gobilda.com/distributors/) names RobotShop as
its US distributor, not DigiKey.

## Priced alternatives illustrate the tradeoff

| Item | Selected part | Candidate | Difference |
| --- | ---: | ---: | ---: |
| Motor | E-S GM37, $15.58 | [Pololu 2829 at DigiKey](https://www.digikey.com/en/products/detail/pololu/2829/16499759), $38.95 | +$23.37 |
| Wheel and hub | AndyMark wheel + hub, $9.20 | [McMaster 2481K117 roller family](https://www.mcmaster.com/2481K117/), $32.93 | +$23.73 |
| These two items only | $24.78 | $71.88 | **+$47.10** |

These are **not approved substitutes** and $47.10 is **not a complete two-vendor
project premium**. No complete redesigned total or delivered-price difference
is established. The comparison does not prove all possible alternatives cost
more, nor does a failed exact-part search prove the suppliers cannot supply
any workable mechanism.

The Pololu motor is 37 mm diameter with a 6 mm D shaft, but runs at 67 RPM,
versus the selected 18.5 RPM. Its manufacturer specifies a 16 mm output shaft
and 5.5 A extrapolated stall current, versus the existing motor's 21.5 mm shaft
and 1.6 A stall. The DigiKey generic shaft-length attribute says 22 mm; use the
manufacturer's dimension and resolve that discrepancy before any redesign.
Motor placement, coupling engagement, speed and electrical starting/overload
behavior need checking. See the [manufacturer specifications](https://www.pololu.com/product/2829/specs).

The McMaster filtered 6 mm-shaft roller table offers 20, 25 and 30 mm diameters.
The priced 30 mm roller is 12 mm wide, with an 8 mm hub width, included set
screws and 55A/70A hardness choices. Existing T7 uses a 50.8 mm diameter,
25.4 mm wide wheel bridging the 23.62 mm pulley lips. A 30 mm roller needs a
10.4 mm change in radial contact position and a new groove/lip contact check;
it is not a direct swap. Published temperature range is −40 to 180°F.
The family and price were read from McMaster's live browser table; see the
saved catalog snapshot.

## Shipping implication and decision

DigiKey labels the Pololu motor a Marketplace item shipped by Pololu, with a
possible separate shipping fee. The existing Winco hinge already has its own
$16.90 marketplace freight. Two websites therefore would not necessarily
produce two parcels or two shipping charges. No ZIP-specific replacement
cart was quoted.

Recommendation: retain the checked drivetrain for the first working build.
A strict two-storefront design is a separate redesign and is not a verified
cost-saving purchasing change. No shopping cart, purchase, CAD, supplier
fabrication file or main buying list was changed by this study.
