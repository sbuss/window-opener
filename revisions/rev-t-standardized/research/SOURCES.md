# Rev T supplier checks — 16 October 2026

Retained stock interfaces/prices come from the preserved
[procurement ledger](../../../procurement/2026-10-16/purchase_ledger.json).
New/change-specific sources:

- [goBILDA1614-0016-0006](https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/)
  explicitly permits face mounting on its threaded/thru16mm pattern. Supplier
  STEP already archived in rev-q-machined/research/q16/vendor;T retains it.
  Two diagonally opposed factory M4 face threads are used;custom plate has
  no precision bearing seat. Contact/grip/life are not vendor-qualified here.
- [Stock6mm rear spacer1521-0008-0060](https://www.gobilda.com/1521-series-6mm-id-spacer-8mm-od-6mm-length-4-pack/),
  $2.99/four. Same steel/zinc family,6ID/8OD/6long;replaces4mm rear spacer.
- [JWWinco GN237 drawing](https://live-catalog.jwwinco.com/pdf/winco/us/237.pdf?dispositiontype=attachment)
  gives30×30,18×18 pattern,4.3mm clearance holes,3mm pin,4mm leaf and4.3mm
  axis offset. [Manufacturer load table](https://www.jwwinco.mx/fileadmin/user_upload_jwwinco/scharniere_metall.pdf)
  gives1000N radial at0°,800N at90°,500N axial for30mm aluminum. These are
  component test figures,not a combined installed moment/hot-service rating.
- [Exact hinge purchase listing](https://www.digikey.com/en/products/detail/j-w-winco/237-AL-30-30-A-EL/16023593)
  $14.08,marketplace fulfillment by Winco,separate delivery fee. This does
  not consolidate with DigiKey's own electrical basket. Compare direct
  Winco's configured cart before buying;no cart or order made.
- [BelMetric M4 flat heads](https://belmetric.com/m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/)
  exact **SF4X20SS**,DIN7991,A2-50,$0.18each. Exact variant JSON saved here.
  Do not silently substitute a larger-head ISO10642 part into the stock hinge.
- [BelMetric wide washers](https://belmetric.com/fender-washer-a2-stainless-din-9021/)
  exact **WFE4X12SS**,4.3ID/12OD/1thick,$0.10each. Exact variant JSON saved here.
- [SendCutSend5052 capabilities](https://sendcutsend.com/materials/5052-aluminum/)
  includes0.187-inch5052,bending and countersinking.
  [Countersink/bend guidance](https://sendcutsend.com/blog/countersink-design-best-practices/)
  says countersinking precedes bending and majors must clear the die zone.
  T's bend check includes both counterbore major circles,not just minor holes.
  [Bend distortion guide](https://sendcutsend.com/guidelines/bend-deformation/)
  requires half-die clearance and adequate tooling support. Actual five-bend
  sequence/quote remains supplier acceptance,not established by this research.

The internal stop sleeve remains the existing20mm RAF part;an additional
supplier consolidation was investigated but no exact short-quantity same-vendor
replacement was verified. It is not substituted on a guessed listing.
