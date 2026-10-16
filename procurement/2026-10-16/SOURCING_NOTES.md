# S2 purchasing audit — 94131

This audit reconciles every ID in the released 82-row BOM. It does not change
geometry or turn an uncommissioned prototype into a physically qualified device.
The priced purchasing ledger includes three additional accounting rows: the
missing AC cord, one shared ASA spool, and the still-unpriced controller-completion
work. All figures are USD observations checked on 16 October 2026.

## What can be ordered by exact SKU

All 32 stock mechanical BOM rows now have a selected SKU, quantity, price and
supplier link. Their purchase outlay is **$154.98**, excluding delivery/tax.
The following order consolidation avoids additional shipments:

- goBILDA supplies nine drivetrain/spacer selections in one $47.21 order.
  The same exact brand SKUs no longer require a separate ServoCity order.
- AndyMark supplies the black 60A 2-inch wheel and single-boss 6 mm D Nub
  together, $9.20. The $2 Nub price is a sale, not a permanent assumption.
- McMaster supplies the spring pack, wheel screws and Loctite222 together,
  $44.01. The spring is $21.86 for FIVE, not $21.86 for each of the five.
- BelMetric supplies all fourteen metric fastener selections, $5.92 total
  in the required individual quantities. A few Bolt Depot unit prices were
  lower, but splitting this tiny basket introduces another delivery charge.
- The RAF sleeve is $2.42 at Mouser. That small order is a delivery-cost
  weakness; combine it with the later Mouser gland order if timing permits.
  No unverified substitute sleeve is presented as an exact fit.

The E-S motor is separately fulfilled even though it appears on RobotShop.
The Winco hinge and National U-bolt are other separate sources. Ace local
pickup is an option, not confirmed inventory for a particular 94131 store.
No retailer carts, full-address quotes, orders or supplier messages were made.
This is a consolidated purchasing recommendation, not a proven global minimum
delivered basket. Eight sources still have shipping overhead.

## Exact selections and corrections

- **H01:** $21.65 is the configured `237-AL-50-50-A-EL`, not a smaller zinc
  or 30 mm hinge's starting price. Exact SKU/price and 72-stock indication were
  read in the supplier selector.
- **P03:** `1521-0008-0040` is the correct 4 mm spacer. The HTML page title
  misleadingly says 2 mm; the Product metadata, product name and SKU are 4 mm.
  The earlier progress update describing a redirect to the wrong part was
  premature. The final ledger uses the exact 4 mm SKU.
- **H03:** BelMetric `SF6X16SS`, DIN7991 A2-70, is specified rather than an
  unqualified ISO10642 substitute. Some modern ISO10642 M6 products have
  13.44 mm maximum heads, larger than the legacy approximately12 mm modeled
  screw. Selecting a nominal standard is not a receipt inspection: check actual
  head diameter, flush seating in the purchased GN237 hinge, nut engagement
  and hinge travel before installation. No countersink modification is required
  or authorized by this purchasing document.
- **F01:** McMaster `92185A155` is a 316 stainless 6-32×1¼-inch socket screw,
  .226-inch diameter/.138-inch high head, with at least¾-inch thread.
  Its maximum unthreaded portion is12.7 mm, inside the25.4 mm wheel's
  clearance-hole grip; the rear Nub receives the threaded end. Four are needed,
  but a ten-pack costs$3.68. This explicit standard-fastener alternative avoids
  a stand-alone ServoCity screw order. Check supplied wheel/Nub geometry on receipt.
- **F18/F45:** BelMetric DIN912 A2-50 stainless screws replace the prior zinc
  screw packs in the purchasing recommendation. Lengths remain20/14 mm and
  nominal head geometry is unchanged. This document does not infer a higher
  load rating or a new structural qualification from the material change.
- **H10:** `AML5SS` is all-metal,8 mm across flats and4 mm overall high;
  it fits the design's≤6 mm nut acceptance envelope. Adjust to actual spring
  length, not to a fixed count of exposed threads.
- **H07:** `BR5X70FSS` is FULL thread. Do not select the partial-thread option.
- **S34/S36/S38/H05:** exact thin/captive nut heights and wrench sizes are
  recorded from exact-variant catalog data, not generic nut categories.
- **E10/S05:** `CF14JT1K00`/`CF14JT10K0` are Stackpole parts. Old notes
  mistakenly called them Yageo. The relevant electrical values are unchanged.
- **E17:** omit the separate out-of-stock80°C black-wire spool. Marked offcuts
  of the105°C Alpha3051 supply are already budgeted in E16.
- **A01:** the supply's grounded IEC-C13 cord was missing from the old BOM.
  One is priced, with reuse allowed if an appropriate listed cord is owned.

## Costs that are not final

The sum of every priced line is **$603.06**. It includes controls that should
not yet be ordered, cable allowances, unavailable components and a whole ASA
spool. It is not a completed-system quote. In particular:

|IDs|Reason no final purchase can be recommended|What resolves it|
|---|---|---|
|S01–S04 custom metal|No new supplier quote or bend/preflight acceptance obtained|Quote the four preserved S2 sheet-metal STEP files together, using the upload guide|
|S05/S06 prints|One ASA spool is priced, but friend/printer/support waste/labor are unknown|Confirm ASA-capable printer and slicing; print and inspect one shell/lid|
|E20|Actual open/closed flag locations and bracket attachment geometry are not established|Measure real endpoint motion before selecting bracket/flag stock and hardware|
|E32|Rapid's exact HG-HI13 cut-length listing is discontinued; factory package50m|Verify a small-quantity source, or deliberately revise/validate the harness system|
|E33|Exact3.5mm SS316 M16 nut has no verified small-quantity US offer; TME shows no stock|Find stock/quote for exact part, or validate a replacement's actual thickness and engagement|
|E34|Exact1.5mm chloroprene M16 seal lacks a verified US small-quantity offer; factory package100|Find a matching offer/quote or validate a replacement stack|
|A03/controller|Architecture and host-tested control core are not a completed schematic/PCB/BOM|Finish electrical schematic, support-passive/adapter/termination selection, layout and electrical validation|

E31 has a conditional TME price, but buying connectors before obtaining the
matching tube/nuts/seals risks stranded parts and international shipping.
The discontinued Rapid listing is not used as a purchase link in the ledger.

The exact selected limit cable, Alpha5103C, is available as a continuous cut at
DigiKey but is expensive: a provisional ten-foot total is$126.27. The researched
alternative seller's$4.29/ft offer has a100ft minimum ($429 before shipping).
That lower advertised unit price is not the cheaper purchase for this project.
Ten feet is a length budget, not a measured field requirement. Do not order
non-returnable cut cable until the two branch routes are established. A cheaper
cable can be explored, but no unreviewed low-temperature, larger-diameter or
non-sunlight-rated cable has been silently substituted.

E16 is120ft of Digi-Spool **cut** Alpha3051 at$0.46860/ft ($56.23), not a5000ft
manufacturer spool. It provides36.576m total against the provisional≤3m main
route plus head/local slack. It is one slate color with conductor labels, not ten
reels of different colors. Further length optimization needs the actual route.

E15 is non-stocked at the small-quantity source (indexed12-week factory lead
time). DigiKey's other offer requires100, an unjustified$207.64 purchase.
E22's$2.79 ten-pack at Newark is a benchmark; do not make a separate international
fulfillment order if nuts can accompany the final gland order. E18 heat-shrink
kit is out of stock. S23 watchdog is also out of stock (an expected receipt date
is not a promised delivery). These are visible in the ledger; none is called
an immediately available purchase.

## Remaining controller scope

`controls/rev-c/SYSTEM_DESIGN.md` and `controls/rev-b/BOARD_DESIGN.md` describe
the intended ESP32/DRV8871 system with independent limit gating, watchdog/latch,
overload/runtime/temperature protection and wall controls. The released files
explicitly lack a completed electrical schematic, final supporting components,
PCB/adapters and a flashed/commissioned embedded implementation. Listing the
selected ICs does not finish those items. The miscellaneous/supporting-parts cost
is unknown, not zero. Hold the electronics purchase until that work is complete.

The logic electronics remain in the shaded wall station; the motor head carries
motor wiring and its temperature sensor, not the logic board. The existing
Home Assistant kit is reused. The optional Nabu Casa service is currently
$6.50/month or$65/year in the US before local tax; it is excluded from hardware.
No subscription was started.

## Evidence and limits

`evidence/` records public supplier metadata and primary-site lookup excerpts.
Some supplier pages were accessible only via an indexed primary-page result;
availability and prices can change before checkout. Per-row evidence fields
distinguish these from direct variant/configurator observations.

The model and released exports remain unchanged. This is a documentation and
procurement milestone, **not a fabrication-approved or installation-ready release**.
Real tube/yoke fit, clamp grip, pulley runout, traction, loads, endpoint placements,
external harness flex and physical hot operation still require the S2 acceptance
and commissioning checks. No new thermal or load certification is claimed.
