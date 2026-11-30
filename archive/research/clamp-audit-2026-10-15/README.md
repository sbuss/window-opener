# Selected stock clamp — 2026-10-15

Select **Walraven BISMAT Flash CR3379028**, quantity 1, as the current catalog replacement for obsolete nVent 454005. This is a stock zinc-plated, EPDM-lined metal-pipe clamp. The inferred housing diameter, 86/pi = 27.37465 mm, lies in its published 25–28 mm range. Verify the actual housing diameter and roundness before installation.

Current Q7 uses one rear clamp plus a separate front casting capture. The stud option discussed below is an adjustable fallback; the current nominal CAD uses a1/2inch bolt with controlled grip and incoming depth acceptance. See Q7_INTERFACE_CONTROL.md. Exact Walraven EPDM service-temperature data remains unestablished; do not borrow another brand's liner rating.

US buying page: [The Granite Group, WALCR3379028](https://www.thegranitegroup.com/product/WALCR3379028). On the audit date it offered quantity/Add to Cart and **Ships Direct**. No public firm price, inventory count, delivery date, or completed checkout was obtained. The manufacturer catalog lists packs of 50; the retailer product page exposes quantity entry but does not establish a minimum order. This is an active US ordering route, not a claim of warehouse stock or guaranteed delivery.

## Manufacturer dimensions

Primary sources are the current [US product page](https://www.walraven.com/us/products/bismat-flash/), [US catalog page, EN-USA 03/2025](https://files.walraven.com/repository/rnd/documents/EN-US/BISMAT%C2%AE%20Flash%20%28USA%29%20-%20A%2005%20200%20%28EN-US%29.pdf), and [dimensioned US submittal](https://files.walraven.com/repository/rnd/documents/BISMAT-Flash-Clamp-Spec-Sheet-USA.pdf). Original PDFs are saved here. The full-page permanent audit image is `walraven_flash_dimension_sheet.png`; it was visually inspected, not dimensioned by scaling pixels. The separate `walraven_flash_dimensions_preview.png` is a temporary local preview and should not be committed.

| Property | Published value | Interpretation |
|---|---:|---|
| Article | CR3379028 | US article; do not substitute metric 3373028/3374028 |
| Pipe range D | 25–28 mm | Includes inferred 27.375 mm housing |
| Mounting connection G | 3/8 in | Female nut; UNC identification below |
| B | 2.3 in = 58.42 mm | Full hinge-to-closure width; axis offset within this width is not dimensioned |
| H | 1.7 in = 43.18 mm | Outer nut face to opposite outside ring |
| h | 1.00 in = 25.4 mm | **Pipe axis to outer mounting-nut face**, established by the drawing arrows |
| Band b × s | 20 × 1.25 mm | 2025 catalog; old submittal rounds width to 0.79 in |
| Closing screw | M6 | One screw with hinge/quick closure |
| Fa,z | 180 lbf | Catalog pipe-hanger load, not an opener torque/slip rating |

The source does not state dimensional tolerances. The drawing is generic and must not be scaled to infer unlisted boss dimensions. A 58.42 mm box centered on the pipe axis is not a proven lateral bound because B has no dimensioned axis offset. If no physical sample is available, reserve the entire published width to either side of the axis when checking neighboring parts; reduce it only after measuring the sample. The known radial extent is 25.4 mm toward the mount and H-h = 17.78 mm on the opposite side, nominally.

## Thread identity and mounting remedy

The [Walraven Spain EPD index](https://www.walraven.com/es/sostenibilidad/environmental-product-declarations/) maps exact article CR3379028 to the following description (retrieved by web search 2026-10-15):

> Walraven BISMAT Flash Abrazadera zn EPDM 25-28mm UNC 3/8" IPS 3/4" CTS

The linked manufacturer EPD 1.1.00931.2025 is archived as `walraven_epd_00931_2025.pdf`; its covered-product list includes the 25–28 mm UNC 3/8 version. **3/8 UNC denotes 3/8-16 UNC**; the 16 TPI value is the standard interpretation of that designation, not a separately printed pitch in the US dimension sheet. The South African/UK EPD indices also contain a conflicting duplicate M8 description against this US article, so use the US catalog G=3/8 row plus the explicit UNC description; physically confirm a 3/8-16 stud turns freely before assembly.

Neither US sheet specifies boss hex size, boss length, full usable thread depth, blind/open termination, or mounting torque. No primary CAD for this exact US article was obtained. One focused check followed the US product page's BIM link to `https://bim.walraven.com/538_US/en_GB/library/categories`, which resolved to `/Walraven/US/en_GB/library/categories`. Exact article and Flash searches exposed no product card; the pipe-fixing category opened HD1501 data. This establishes only that no exact model was obtained in this check, not that Walraven has no model anywhere. Do not model an exact boss diameter or promise a particular minimum engagement from these sheets.

Use an open flat bridge seat without a fitted boss pocket. The existing 35 mm axis-to-seat assumption changes to nominal 25.4 mm; preserving that old location requires a nominal 9.6 mm separate standoff. Use a 3/8-16 headless stud with an external jam nut at the clamp and nuts/washers at the bridge. Set its insertion with the clamp open and a depth gauge; record full-thread engagement, termination, and at least 1 mm tip clearance to the strap/liner/housing. This makes bridge tightening independent of a blind bolt bottom. It does **not** make unknown engagement acceptable: inspect and approve sufficient engagement before fabrication/operation. Do not drill through or modify the stock clamp to create a presumed through connection.

The existing 5/8 in bolt through a 1/8 in bridge proposes 12.7 mm insertion. Face-to-bare-housing distance is only 25.4 - 27.37465/2 = 11.7127 mm before accounting for band and liner. Thus that fixed bolt cannot be carried over blindly. A revised 1/2 in bolt through a 1/4 in bridge proposes 6.35 mm insertion (4 turns). That removes the earlier housing collision in the nominal geometry but is still only a candidate for sample verification, not a manufacturer-qualified depth or engagement rating. A fixed bolt remains acceptable only after measuring the actual nut and stack; an adjustable stud avoids committing the stack to this uncertain depth.

## Remaining physical checks

- Measure actual housing OD, ovality, clamp boss and lateral offset; inspect thread depth before finalizing spacer/fastener length.
- Verify closure and tool access at both Z stations, -145 and -40 mm. Band width is 20 mm; hinge/closure placement matters.
- Bench-test clamp grip under the mechanism's expected torque and load with a restrained housing. The liner is intended to minimize compression and isolate vibration; the 180 lbf hanger rating does not prove resistance to twisting or slipping on this mechanism.

The catalog/procurement choice is closed. Purchase quantity/minimum and delivery remain supplier checkout facts, and physical fit/grip/engagement remain acceptance checks rather than established mechanism performance.

## Other downloaded candidates

The nVent source record records the manufacturer's discontinued status. A live Voomi listing was not accepted as proof of a current manufacturer part. `walraven_dims.pdf` is Bifix 5000 G2, not the selected Flash clamp. `s5_canduit_cut_sheet.pdf` is a rejected alternate whose stud and full geometry were unresolved. They are retained as research provenance; none supersedes CR3379028.

No CAD, BOM, native model, or Git history was changed in this subtask.
