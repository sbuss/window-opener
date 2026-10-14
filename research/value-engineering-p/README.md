# Value engineering — study P

2026-10-14. Baseline: Rev O, commit 9a7f19f. This is a cost and architecture review, not a replacement CAD release. Rev O, its BOM and its cutting ZIP remain unchanged. No new cutting files are authorized for fabrication by this study.

## Recommendation

Keep the inexpensive motor, rubber tire, supported wheel shaft, both housing clamps, reversible driver and physical endpoint limits. The strongest redesign candidate is **two ordinary retained-pin hinges with two extension springs inside the enclosure**, replacing the elaborate precision pivot/torsion-spring assembly. Simplify the sheet-metal cover after that layout is established. Reduce purchase quantities for electronics mounting hardware immediately at procurement review.

Do not claim a new $200 or $300 total: the preceding $400–600 estimate was a rough allowance, not a priced baseline. A saving against an allowance is not an achieved saving. Exact delivered comparison needs the remaining prices, new plate quote, fasteners and shipping.

## Changes ranked by value

| Change | Evidence / benefit | Status |
|---|---|---|
| Small PCB mounting packs instead of 380-piece assortment | Adafruit3299 $16.95 versus two5248 kits at $1.50 each: $13.95 purchase reduction, eight mounting sets | Preferred procurement option for manual circuit; check male thread through box wall, component lead clearance and mounting-point count. No motor CAD change |
| Stock hinges + hidden extension springs | Candidate hinge pair $5.47 plus two $5.49 springs = $16.45. Eliminates bespoke pivot shafts/bushings/mandrels and four reamed holes | Highest-priority mechanical redesign; not drop-in or load-qualified |
| Folded sheet-metal tray/end panels | Could replace O03+O06+O07 with one bent tray, deleting two loose plates and four end-joint bolts/nuts | Concept only; new material, bend reliefs, geometry and stiffness checks required; savings depend on quote |
| Reuse a suitable owned12V supply | Avoids the listed $24.95 supply purchase | Conditional on ownership and rating; already permitted by O, not additional savings against a reuse baseline |
| Consolidate supplier orders | Candidate springs come from existing ServoCity order; may remove Lee and igus orders if hinge conversion succeeds | Freight savings unquoted; no assumed dollar credit |
| Standardize screw lengths | Five socket-head lengths are only five inexpensive packs | Low priority. Do not redesign around a few dollars or bottom longer screws in stock threaded mounts |

## Mechanical candidate, with actual purchase references

- [Everbilt29197, two2-inch stainless non-removable-pin hinges](https://www.homedepot.com/p/Everbilt-2-Pack-2-in-Stainless-Steel-Non-Removable-Pin-Narrow-Butt-Door-Hinge-29197/314151585): $5.47 pair observed. This listing does not establish capacity or backlash in our load direction. Their supplied wood screws are not suitable substitutes for bolted metal joints. Hole pattern, leaf thickness and machine screw fit require checking.
- [ServoCity2915-0001-0002 extension spring](https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/): $5.49 each; 8mm OD,48–80mm eye-center range,8kg maximum catalog load. Two springs, one near each hinge, distribute preload along the carriage. Steel humidity durability is a tradeoff against the current stainless springs. Include retained eyes, preload adjustment and an independent release stop.

Candidate force screen: original total preload torque is1.7136Nm. With an approximately45mm effective lever, each of two springs needs about19N at engagement. A planar example using moving anchor(0,−58) and fixed anchor(−43,−23), relative to the original hinge, gives55.44–61.60mm spring length through0–8° release and43.11–44.98mm moment arm. These lengths lie inside the catalog48–80mm range. This checks a geometric possibility, not actual delivered spring force: initial tension, stiffness and tolerances are not published in the fetched listing. An adjustable anchor must produce the target force without exceeding rated length/load. The calculated upper stiffness bound is9.65N/mm if the nominal force is adjusted to19.05N; no measured rate is assumed.

The anchors/hinges have NOT been placed in the full CAD. Collision, site sweep, hinge play, fastener shear, mounting-plate bending and hinge reaction capacity remain unverified. Original Rev O predicts roughly154N front-pivot reaction; a cupboard-hinge door-weight claim does not prove this load case. Keep separated support stations and a stiff carriage to avoid roller yaw; two springs alone do not prevent rocking. Reject the conversion if those checks fail.

The price screen removes P01, one P02 pack (one remains for the wheel), P03, P04, P06 and P09: **$49.18 of priced purchases**, versus **$16.45 candidate hinges/springs**, a **$32.73 gross difference**. It additionally removes two shoulder screws, four bushings, M5 pivot nuts/washers and reaming, whose prices were not available. New machine fasteners, anchors and plate changes must be subtracted before calling this a net saving. Existing independent release-stop hardware is retained provisionally. See [screen.json](screen.json) and [reproducible calculation](analyze.py).

## Enclosure manufacturing

The current shroud has five installed cover pieces: two skins, front, rear and nose. It protects from sunshine/coarse debris, not rain. There is scope to consolidate this structure, but bends are not automatically cheaper than flat cutting.

A promising first comparison is a lengthwise folded tray: combine floor/front/rear, retaining the two removable side skins and nose until a better hood is checked. The original floor is about236mm long, and end rises about73/41mm, so its broad proportions can meet the vendor's2:1 base-to-flange rule. Bend setbacks, sloping edges, nearby holes and access still need detailing. Use a bendable alloy such as5052, not an unreviewed bend of the current6061 parts; recheck stiffness and hole placement.

A narrow U-shaped hood across the approximately67mm width with80mm side drops would violate SendCutSend's published2:1 rule. Do not create that attractive but unmanufacturable shortcut. Vendor guidance also specifies bend radii/K factors and feature clearance; get a flat versus bent quote after producing valid alternatives. [Current bending guidelines](https://sendcutsend.com/services/cnc-bending/).

## Things to retain

- Motor is already $15.58 in O. A cheaper motor risks losing torque at the estimated5lbf pull.
- Retain the two wheel bearing supports and coupling. The motor's permitted radial/overhung load has not been established for the tire's approximately71–96N preload; moving the tire directly onto its shaft is not a qualified saving.
- Retain both housing clamps. Their grip is still a physical fit requirement.
- Retain physical direction limits, fuse, disconnect and strain relief. Cheap switching-only motor modules are not automatically equivalent.
- Retain the $7.50 DRV8871 and $0.95 buttons. Removing the H-bridge/buck could require DC inductive-rated reversing switches and different limits, with little proven saving and a harder smart-home upgrade.
- Smart components are already optional; postponing them is not a reduction to the previously quoted manual-build estimate.

## Pricing references

Observed2026-10-14, before tax/freight, stock not guaranteed:

- [Large mount assortment3299: $16.95](https://www.adafruit.com/product/3299)
- [Small mount pack5248: $1.50, four sets](https://www.adafruit.com/product/5248)
- [M4x25 screws: $4.19/25pack](https://www.servocity.com/2800-series-zinc-plated-steel-socket-head-screw-m4-x-0-7mm-25mm-length-25-pack/)
- [1521-0008-0020: $2.29/4pack](https://www.servocity.com/1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/)
- [Driver3190: $7.50](https://www.adafruit.com/product/3190)
- [Button1505: $0.95](https://www.adafruit.com/product/1505)
- [Supply352: $24.95, listed out of stock when checked](https://www.adafruit.com/product/352)
- Remaining removed-part observations come from the preserved [Rev O BOM](../../revisions/rev-o-fabrication/PARTS_LIST.md).

Small self-closing hinges were also checked: [SugatsuneHG-SH](https://global.sugatsune.com/global/en/tech/products/21671_t?category=100218) supplies about0.065–0.147Nm each at90°, substantially below the original0.857Nm per spring station. Do not substitute those miniature spring hinges based only on appearance. The cheaper [ServoCity compression pair](https://www.servocity.com/compression-spring-6mm-id-x-8mm-od-2-3kg-max-load-16-25mm-length-2-pack/) has only9mm listed working travel; preload plus release stroke must both fit. Extension springs offer a more useful adjustment range for this candidate.
