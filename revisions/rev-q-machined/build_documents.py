"""Q6 documents derived from preserved Q4 BOM and current measured CAD reports."""
from pathlib import Path
import json,csv,math,html,zipfile
R=Path(__file__).resolve().parent
M=json.loads((R/'output/comparison_metrics.json').read_text())
rows=json.loads((R/'reference/q4_bom.json').read_text())
removed={'D08','F12','P01','P06','F33','F34'}
rows=[r for r in rows if r['id'] not in removed and r['group']!='CNC study']
by={r['id']:r for r in rows}
def update(k,**kw):by[k].update(kw)
update('D05',item='Sealed flanged bearing, 6 x 19 x 6 mm',sku='SMB F626-2RS',url='https://www.smbbearings.com/products/flanged-miniature-bearings.html',pack_size=1,packs=2,pack_price_usd='',link_type='Supplier catalog / quote required',notes='Two bearings in integral body bore, both behind wheel. Supplier datasheet: flange 22 x 1.5 mm, included in 6 mm width; static 89 kgf. Centres Z=-36.7/-24.7 (12 mm spacing). Chrome steel with rubber contact seals. SMB price unquoted. AMPEC F626-2RS at Bearings Direct is a US $4.38 each candidate; confirm its flange and abutment dimensions before substitution. See audit/FIT_AUDIT.md.')
update('D06',item='6mm D-shaft, 60mm',sku='2101-0006-0060',url='https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/',pack_price_usd='',notes='Stock 60 mm, Z=-52.85..7.15. No cutting. 11 mm coupling insertion, full 10 mm wheel hub engagement. Supplier stainless grade/strength not specified; cantilever stress/fatigue is an unresolved release gate. Price not retrieved in this audit.')
update('D07',notes='Retained 25 mm flexible coupling. Moved 12.35 mm back from Q4 to accommodate two rear bearings. Motor/axle insertions 12.5/11 mm, shaft-end gap 1.5 mm. Coupling opposes wheel hub as axial stop through two 2 mm spacers; set 0.10-0.20 mm free axial float, 0.15 mm modeled. Grip/torque and thermal endplay require qualification.')
update('P02',quantity=2,packs=1,notes='Two stock 2 mm spacers, one outside each bearing, contact inner rings only. Rear spacer reused, one front spacer added; available in same four-pack. No separate shaft collars.')
update('P07',item='6 x 10mm low-head shoulder screw, M5 thread',sku='90323A335',url='https://www.mcmaster.com/90323A335/',pack_price_usd='',notes='Catalog checked 2026-10-14: 6 mm shoulder diameter, 10 mm shoulder, M5 x0.8 x6 mm thread, 10 mm head diameter x3 mm high. Head faces wheel; threads into fixed bridge. 6 mm nominal engagement and 0.30 mm bushing endplay. Replaces 20 mm shoulder, nut, washer, shim and 8 mm spacer. Use removable low-strength threadlocker; qualify torque/runout and loosening resistance.')
update('P08',quantity=2,packs=2,notes='Two QFM-0608-03 moving-side flanged bushings only. Fixed-side bushings removed: shoulder screws seat in machined fixed-bridge registers. Finish the body\'s two pivot pilots to 8H7. Bushing 3 mm overall includes 1 mm flange; 2 mm cylindrical support length.')
update('E15',notes='Two stock LAPP53111200 M12x1.5 glands. Q6 motor entry is tapped M12x1.5 in the8mm rear wall atX=-12.5,Y=-104.5; no internal nut at motor. Other gland fits separate control box. Catalog8mm thread/30mm overall; model17mm envelope. Check cable OD3.5–7mm and wire bend routing.')
update('E22',quantity=1,packs=1,notes='One M12 gland nut for separate electronics box only. Q6 motor housing uses tapped cable entry; second nut removed.')
update('T01',notes='Finish two body pivot pilots to 8H7 with alignment/fixturing, or order finished bores from machinist. The 19H7 wheel-bearing bore is a separate shop operation, not this reamer.')
update('F18',notes='Two M4x18 motor-clamp bolts at Z=-85.85. 4 mm floor grip +10 mm integral pedestal gives 4 mm nominal thread engagement. Bearing mounting bolts eliminated.')
update('P09',notes=f"Candidate spring retained; conditional gravity-adjusted reference {M['conditional_spring_force_each_N']:.2f} N per spring. Uses approximate CAD mass/envelopes, not weighing or measured load. Force/extension curve, preload, fatigue and humidity corrosion require testing.")
# Add a stock dust plug rather than a fourth machined part.
rows.append(dict(id='E30',group='Enclosure',item='1 inch snap-in access-hole plug, black nylon',quantity=1,sku='Heyco 2713 / DP1000',pack_size=1,packs=1,pack_price_usd=.16,url='https://www.digikey.com/en/products/detail/heyco-products-corporation/2713/15906727',link_type='Exact product',notes='25.4 mm hole, manufacturer head 30.6 mm, 11.5 mm overall height; panel up to 3.2 mm. Body uses 2 mm local land. CAD uses a conservative 13.5 mm envelope, not detailed snap fingers. 85 C standard nylon rating; no UV or ingress certification claimed. Price $0.16 each observed 2026-10-14, before freight/tax. Remove for machining/inspection access.'))
for p in json.loads((R/'machining/manifest.json').read_text())['parts']:
 rows.append(dict(id=p['id'],group='CNC study',item=p['id'],quantity=1,sku=p['id'],pack_size=1,packs=1,pack_price_usd='',url='https://sendcutsend.com/services/cnc-machining/',link_type='Service / unquoted custom geometry',notes=f"6061-T6; machining/{p['quote_step']}. {p['secondary_operation']}. Read MANUFACTURING.md; not released for ordering."))
assert len({r['id'] for r in rows})==len(rows) and all(r['url'].startswith('https://') for r in rows)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='Rev Q6 design study; not an order release. Fit audit dated2026-10-15; supplier dimensions and unresolved tolerance gates are documented in audit/FIT_AUDIT.md. Other prices remain historical. Stock pipe clamp C01/C02, cantilever shaft strength/fatigue, spring calibration, protection controls and field-limit mounts remain open. No delivered project total or CNC quote is available.'
md=['# Rev Q6 parts list','',intro,'','| ID | Qty | Part / purchase link | SKU | Fit / purchase notes |','|---|---:|---|---|---|']
for r in rows:md.append(f"| {r['id']} | {r['quantity']} | [{r['item']}]({r['url']}) | {r['sku']} | {r['notes'].replace('|','/')} |")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
table=''.join('<tr>'+''.join('<td>'+x+'</td>' for x in [html.escape(r['id']),str(r['quantity']),f'<a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a>',html.escape(r['sku']),html.escape(r['notes'])])+'</tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Rev Q6 parts</title><style>body{font:16px system-ui;max-width:1400px;margin:40px auto;background:#f7f6f0;color:#21343e}td,th{padding:12px;text-align:left;border-bottom:1px solid #ccc;vertical-align:top}a{color:#266173}</style><h1>Rev Q6 parts list</h1><p>'+intro+'</p><p><a href="comparison.html">Back to comparison</a> · <a href="bom.csv">CSV</a></p><table><thead><tr><th>ID</th><th>Qty</th><th>Part</th><th>SKU</th><th>Notes</th></tr></thead><tbody>'+table+'</tbody></table>')
(R/'PARTS_CHANGES.md').write_text('''# Changes from preserved Q4

- Two purchased bearing-post assemblies become two sealed F626-2RS bearings seated directly in Q01. Remove all four M4 bearing screws and four integral mounting pedestals.
- Both bearings are behind the wheel; the outer bearing support is gone. Their centres are 12 mm apart and the wheel centre overhang is 24.7 mm. This increases bending and bearing reaction loads; see the conditional calculations.
- Stock shaft changes 80 → 60 mm. Remove the front shaft collar and its included screw. The existing wheel hub provides one axial stop; coupling provides the other. Add one 2 mm inner-ring spacer from the existing four-pack.
- Two 20 mm shoulder screws become 10 mm shoulder screws, inserted from the wheel side into threaded fixed-bridge bosses. Remove two 8 mm spacers, two shims, two washers, two nyloc nuts and two fixed-side bushings. Moving-side bushings remain.
- Add one stock nylon access plug. It covers the straight tool-access bore in the nose; no fourth custom machined part.
- Q6 relative to Q5: tap/relocate the motor cable entry, remove its internal gland nut, add the previously omitted gland envelope, and extend contact-side stop travel2degrees. See audit/FIT_AUDIT.md.
- Three custom machined parts remain. Native component groups fall 105 → 93. This counts modeled subassemblies, not individual bearing balls/seals or every hidden vendor component.

Q4 is preserved in reference/q4.FCStd, reference/q4_model_data.json, reference/q4_bom.json and Git tag rev-q4-compact-drivetrain. No prior milestone is overwritten in Git.
''')
change=M['q4_to_q5'];new=M['new_custom_mass_g'];old=new+change['custom_mass_removed_g']
(R/'README.md').write_text(f'''# Rev Q6 — enclosure-integrated wheel bearings

Two sealed flanged bearings now seat directly in one integral boss in the enclosure. Both are on the motor side of the wheel. The axle projects beyond them; there is no outer bearing post. Short shoulder screws seat in the fixed bridge, removing the former external pivot spacer/nut stacks.

[Interactive Q4/Q6 comparison](http://127.0.0.1:8775/output/comparison.html) · [Q6 only](output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [Assembly STEP](cad/transom_machined_rev_q.step) · [Parts list](PARTS_LIST.md) · [Dated purchase budget](PRICING.md) · [Machining notes](MANUFACTURING.md) · [Research](audit/FIT_AUDIT.md)

| Metric | Preserved Q4 | Q6 |
|---|---:|---:|
| Nominal housing length × width | 215.5 × 71 mm | 192.5 × 71 mm |
| Custom finished aluminum mass | {old:.1f} g | {new:.1f} g |
| Pivot shoulder length | 20 mm | 10 mm |
| Stock axle length | 80 mm | 60 mm |
| Modeled component groups | 105 | 93 |
| Custom machined pieces | 3 | 3 |

The housing is 23 mm shorter and uses {change['custom_mass_removed_g']:.1f} g ({100*change['custom_mass_removed_g']/old:.1f}%) less custom aluminum. These are CAD values, not measured weight or a CNC price quote. The motor moves 12.35 mm rearward from Q4 to accommodate the bearing pair; the shorter nose more than offsets this in overall housing length. The rear enclosure boundary stays fixed. Width, floor/side wall thickness and stock pipe-clamp positions are retained.

## Q6 fit corrections

The stock cable gland now screws into an M12x1.5 tapped rear entry, eliminating its inaccessible internal nut. The entry moved to X=-12.5,Y=-104.5; its conservative envelope clears the motor by6.59mm. Both contact-side stop slots gain2degrees of inward travel to accommodate the inferred pulley diameter range. See [fit audit](audit/FIT_AUDIT.md), [machine-readable checks](output/fit_audit.json), and [Rev B electronics work](../../controls/rev-b/BOARD_DESIGN.md). Q5 is preserved at tag `rev-q5-integral-bearings`; PRICING.md remains a historical Q5 budget, not a Q6/control-board quote.

## Actual support and retention

Wheel load passes through the shaft, two bearings, integral saddle, enclosure floor/walls and two sidewall pivots/springs into the fixed bridge and pipe clamps. The flexible coupling transmits motor torque and supplies one light axial stop; it is not a radial wheel support. Bearing flanges face outward and seat against opposite saddle faces. The wheel hub and coupling capture the shaft/bearing stack through 2 mm inner-ring spacers. Set 0.10–0.20 mm measured endplay; do not preload the bearing pair or coupling.

The 19H7 through-bore is accessible from a 25.4 mm nose port with drivetrain removed. A stock Heyco plug closes the port. Its snap fingers are represented by a conservative envelope, not exact manufacturer CAD. The two integral pivot bosses have M5 taps and shoulder registers. The screw heads remain accessible from the wheel side; 17 mm withdrawal frees each screw. Their shoulders bottom against the stationary bridge, leaving 0.30 mm nominal freedom at the moving bushings.

## Validation and limits

[Assembly/export/motion checks](output/verification.json), [support checks](output/support_checks.json), [drivetrain checks](output/drivetrain_checks.json), [mass/service checks](output/comparison_metrics.json), and [delivery integrity](output/delivery_checks.json) are tied to the saved native SHA. Geometry checks do not establish physical strength.

The overhung wheel is the key tradeoff. The conservative 5 mm circular-core shaft screen gives about 302 MPa bending and 0.192 mm wheel-centre deflection at an assumed 150 N radial load; including 1.35 Nm torque gives about 317 MPa equivalent stress. At 50 N, those become about 101 MPa bending and 0.064 mm deflection (138 MPa equivalent with the same torque). The actual 6 mm D section is larger, but stainless alloy/yield/fatigue strength is unspecified. **No load capacity or fatigue life is established. Before fabrication release, qualify the shaft at the measured spring/contact load or revise its material/diameter.** The 150 N case is a sensitivity screen, not an operating rating.

The benchmark bearings have a published static rating; the load split is checked, but bearing flange strength, installed fits, temperature-dependent clearance, boss/root fatigue and axial clamp grip remain unqualified. C01 is still an obsolete stock-clamp placeholder and must be replaced by a dimensioned purchasable clamp. Existing control/jam/runtime/end-limit, spring-calibration, cable-gland and surrounding-site measurement gates remain. This revision is a complete comparative CAD/BOM package, **not a fabrication release**.

## Purchasing and cost

Every BOM row has a supplier or service link. Selected SMB bearings are quote-only; the US AMPEC alternative is listed in the research notes with its remaining flange-fit confirmation. The plug was listed at $0.16 each before shipping/tax. There is no new delivered total and no claimed CNC savings: precise bearing boring and additional setups may offset material savings. The matching STEP archive is for supplier review, not checkout.
''')
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ('Q01_body.step','Q02_cover.step','Q03_bridge.step','manifest.json'):z.write(R/'machining'/n,n)
 z.write(R/'MANUFACTURING.md','READ_BEFORE_QUOTING.md')
 z.write(R/'audit/FIT_AUDIT.md','FIT_AUDIT.md')
print('Q6 BOM rows',len(rows),'mass',new)
