# Controller and installation pricing

The current arrangement is M5.4 inside the T18 opener. [Installation BOM](installation_bom.csv) lists the changed power, antenna, cable and mounting parts; [mechanical hardware](../mechanical/hardware_bom.csv) covers the mechanism. Buy the49SMT placements as an assembled PCB, not as individual hobbyist orders.

The current PCB files are unchanged, so the existing **$53–93 estimate for five bare PCBs with two top-side SMT assemblies** remains an estimate, not a new factory quote. The user previously chose estimates rather than signing in for a completed assembly quote.

Power adapter, AC cord, DC receptacle and antenna replace their old ledger entries. They are all available through DigiKey to consolidate the electronics shipment. PCB screws/nuts join the existing hardware order; the extra two nylon spacers reuse the Hall-spacer SKU. The opener needs no extra radio. A Home Assistant host is a separate future project for Pico integration; it is not included in this installation BOM. The wall toggle, STOP button and wall enclosure are omitted.

New delivered pricing has not been quoted. The earlier stock subtotal and shipping figures below describe the former wall-controller arrangement and must not be used as the current order total. McMaster shipping remains unconfirmed by the user's instruction. The selected plug-in supply has a larger rating to cover documented hot-room derating; the motor remains fused at5A.

## Earlier price evidence

User chose an estimate rather than JLCPCB sign-in. This is not an assembly or delivered quote. Nothing purchased.

| Scope | USD |
|---|---:|
| All stock merchandise, including pulley pickup,extra wire,epoxy | **418.08** |
| Five bare PCBs,two top-side SMT assembled:estimated lot | **53–93** |
| Stock plus PCB lot before freight/tax,custom metal/printing | **471.08–511.08** |

The pickup adds$29.66 over M5.0:Hall$1.01,magnet10-pack$11.70,bypass$0.79,epoxy$6.98,extra wire$9.00,and net$0.18 hardware. Eight magnets are used;two spare. Same DigiKey/McMaster/BelMetric orders;epoxy local Home Depot pickup. No extra shipping vendor. Installed-consumed cost is not confused with cash purchase.

The49SMT placements/23SKUs are bought assembled by JLC;do not source each separately. User installs stockXIAO,Pololu driver,RECOM and terminals. One module set is included;second assembled carrier is a spare.

## PCB estimate

Current uploaded55x100mm Gerber displayed$4bareboardlot. [JLC fee schedule](https://jlcpcb.com/help/article/pcb-assembly-price):Economicsetup$8.18,stencil$1.53,placementconfirmation$0.45. Component/attrition allowance$12–24,extended feeders$24.56–49.12,placement/process$2–5 gives rounded**$53–93lot**. Factory matching/placement approval,inventory and feeder classifications remain order-time checks;automatic substitutions not approved.

JLC displayed$31.49 country-levelDHLDDP,not a94131checkoutquote. Planning PCB+provisional freight is$85–125. Other vendor freight,tax and actual duty remain additional. McMastershipping intentionally unconfirmed. No stale M4tariffs reused as verified. Remaining stock prices retain their dated ledger evidence;white spool color price and sensor capacitor are carried catalog prices,not new checkout quotes.

[Full buying list](../archive/procurement/2026-10-25/BUYING_LIST.md) · [CSV](../archive/procurement/2026-10-25/buying_list.csv) · [Ledger](../archive/procurement/2026-10-25/purchase_ledger.json).

Custom SendCutSend metalwork,ASAprinting and owned/notowned tools/solder/heatshrink/thermal attachment are additional. No extra Google hub,Ethernet orPoE parts. SameC6runs Matter over Wi-Fi with BLE provisioning;Thread range no longer determines reachability.

M5.2 uses eight magnets from the same purchased ten-pack,so stockmerchandise remains$418.08. Only the small capsule print quantity and epoxy usage increase;printing remains outside the stock subtotal.
