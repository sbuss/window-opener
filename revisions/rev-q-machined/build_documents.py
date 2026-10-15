"""Derive a complete Q purchasing list, comparison notes and machining-review archive."""
from pathlib import Path
import json,csv,math,html,zipfile,hashlib
R=Path(__file__).resolve().parent;PR=R.parents[1]
M=json.loads((R/'output/comparison_metrics.json').read_text())
rows=json.loads((PR/'revisions/rev-p-value/research/bom.json').read_text())
removed={'D09','D10','F16','F20','F25','F31','V01','B25'}
rows=[r for r in rows if r['id'] not in removed and r['group']!='SendCutSend']
by={r['id']:r for r in rows}
def note(k,text):by[k]['notes']=text
for k,n in [('F18',2),('F30',10),('F32',8),('V02',2),('V03',2),('B30',2),('D08',1)]:
 by[k]['quantity']=n
 if isinstance(by[k]['pack_size'],int):by[k]['packs']=math.ceil(n/by[k]['pack_size'])
note('V02','Two 11 mm fixed-eye spacers: front and rear. Both springs sit on the wheel side of their mounting ears.')
note('V03','Two 5 mm moving-eye spacers: front and rear. Replaces the old rear 6 mm spacer.')
note('B20','Two M4x20 moving spring-eye pins, one at each station. Retain supplier property-class/head-envelope requirements.')
note('B30','Two M4x30 fixed spring-eye pins, one at each station. Replaces the old rear M4x20 fixed pin and M4x25 moving pin arrangement.')
note('D05','Both stock bearing posts retained at48mm spacing. Front post rotated180 degrees about vertical; its projecting inner race faces the front collar. 24mm shaft height plus3mm integral pedestal; no separate riser. Bearings are carbon steel; inspect for humidity corrosion.')
note('F12','Four bearing bolts. Q has 5 mm uncounterbored floor grip + 3 mm integral pedestal; M4x12 gives 4 mm nominal engagement, replacing the marginal P3 bottoming reserve. Verify purchased tolerances/runout.')
note('F18','Two motor-clamp bolts. Q4 has 4 mm floor grip + 10 mm integral pedestal; M4x18 gives 4 mm nominal engagement. No loose spacers.')
by['F18']['pack_price_usd']=3.89
by['D06'].update(item='6mm D-shaft, 80mm',sku='2101-0006-0080',url='https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-80mm-length/',pack_price_usd=3.79,notes='Stock80mm length; no cutting. Q4 nominal Z=-40.5..39.5,11mm coupling engagement and2.5mm projection beyond front collar. Page checked2026-10-14.')
note('D08','One front collar only. Front bearing block is reversed so its projecting inner ring faces the collar. Rear location is provided by the coupling wheel-side hub and2mm spacer. Do not preload bearings or coupling.')
note('D07','Retained25mm flexible coupling, moved14.5mm toward wheel. Its wheel-side hub also acts as the rear shaft stop through2mm inner-ring spacer. Motor/axle insertions12.5/11mm, shaft-end gap1.5mm. Axial grip/endplay and published torque capacity remain to qualify.')
note('P02','One2mm spacer relocated from front to rear bearing, between coupling and projecting inner ring. Do not contact bearing outer ring or preload shaft.')
note('F30','Eight extension-spring anchor nuts plus two release-stop nuts. Structural and cover joint nuts eliminated. Retain removable threadlocker where specified.')
note('F32','Eight spring-eye retainer washers; former four fixed-ear joint washers eliminated. 9 mm OD, 0.8 mm nominal; CAD uses 1 mm envelope.')
note('P08','Four stock flanged bushings retained. Finish the four 7.8 mm pilots in Q01/Q03 to 8 H7; generic machining tolerance is insufficient. Supplier size selector remains required.')
note('T01','Finish Q01/Q03 pivot pilots to 8 H7 with suitable alignment/fixturing. A shop can quote finished-reference STEP files instead. Tool selector is not a proven hand-reaming sequence.')
note('P09',f"Retained candidate, not a calibrated selection. Q conditional target is {M['conditional_spring_force_each_N']:.2f} N per spring / {M['conditional_spring_torque_Nmm']/1000:.3f} Nm combined, using prior load assumptions and CAD mass change. Published force/extension curve is absent; check force at operating span, fatigue and humidity corrosion.")
by['C02']['notes']+=' Q03 22 mm counterbore retains 3.175 mm grip and 12.7 mm nominal insertion. CAD uses a conservative 17 mm diameter x7 mm head envelope; still conditional on actual clamp and socket access.'
by['E15']['notes']='Q rear wall is 8 mm thick. 15 mm gland thread less 8 mm wall and about 5 mm nut leaves only 2 mm nominal reserve before seals/runout. 12.5 mm clearance hole retained; body, nut/tool and cable bend envelopes are not modeled. Verify or change gland/spotface before release. Second gland remains at controller.'
rows.append(dict(id='F40',group='Fasteners',item='M4x0.7 x10 DIN7991 flat-head socket screw',quantity=4,sku='K.L. Jack .4C10KFC/10',pack_size=100,packs=1,pack_price_usd=6.0,url='https://www.kljack.com/products/-4c10kfc-10/',link_type='Exact catalog candidate',notes='Four cover screws; nominal 7 mm engagement into 8 mm taps. Catalog confirms DIN7991, class10.9, black oxide, 100-pack $6 on 2026-10-14. CAD uses nominal 8 mm head/90-degree countersink. Confirm head tolerances and select a documented corrosion-resistant finish before humid installation; this candidate is not corrosion-qualified.'))
for p in json.loads((R/'machining/manifest.json').read_text())['parts']:
 rows.append(dict(id=p['id'],group='CNC study',item=p['id'],quantity=1,sku=p['id'],pack_size=1,packs=1,pack_price_usd='',url='https://sendcutsend.com/services/cnc-machining/',link_type='Service / unquoted custom geometry',notes=f"6061-T6; machining/{p['quote_step']}. {p['secondary_operation']}. Not an order release; read MANUFACTURING.md."))
assert len({r['id'] for r in rows})==len(rows) and all(r['url'].startswith('https://') for r in rows)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='Rev Q4 machining study; not an order-ready list. All retained prices and availability observations are inherited from the P3 audit unless explicitly dated otherwise. An exact product link is not a dimensional or stock guarantee. C01/C02, pivot retention, spring calibration, controls and field-limit mounting remain on hold. No delivered project total or CNC quote is available.'
md=['# Rev Q4 parts list','',intro,'','| ID | Qty | Part / purchase link | SKU | Fit / purchase notes |','|---|---:|---|---|---|']
for r in rows:md.append(f"| {r['id']} | {r['quantity']} | [{r['item']}]({r['url']}) | {r['sku']} | {r['notes'].replace('|','/')} |")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
table=''.join('<tr>'+''.join('<td>'+x+'</td>' for x in [html.escape(r['id']),str(r['quantity']),f'<a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a>',html.escape(r['sku']),html.escape(r['notes'])])+'</tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Rev Q4 parts</title><style>body{font:16px system-ui;max-width:1400px;margin:40px auto;background:#f7f6f0;color:#21343e}td,th{padding:12px;text-align:left;border-bottom:1px solid #ccc;vertical-align:top}a{color:#266173}</style><h1>Rev Q4 parts list</h1><p>'+intro+'</p><p><a href="comparison.html">Back to comparison</a> · <a href="bom.csv">CSV</a></p><table><thead><tr><th>ID</th><th>Qty</th><th>Part</th><th>SKU</th><th>Notes</th></tr></thead><tbody>'+table+'</tbody></table>')
changes='''# Changes from the preserved Rev P3 parts list

Eleven custom flat structural/enclosure pieces become three machined parts: Q01 tub, Q02 service cover and Q03 fixed bridge. The optional old fit coupon is not included in either installed-piece count.

- Remove D09/D10: two motor spacers and four bearing risers. Their heights are integrated in Q01.
- Remove F16/F20/F25/F31. Retain F18 M4×18 motor screws, quantity two.
- Retain F12 M4×12, quantity four, with revised floor grip giving 4 mm nominal bearing-thread engagement.
- F30 nuts: 28 → 10. F32 washers: 12 → 8; four F31 washers also disappear.
- Add F40: four M4×10 flat-head cover screws, into tapped body bosses.
- Keep stock motor clamp, two bearing posts,25mm flexible coupling, wheel/hub, pivot bushings and springs. Replace100mm shaft with stock80mm; remove one clamping collar; relocate the existing2mm spacer to the rear. Pipe clamps remain stock candidates, not newly fabricated clamps.

Q3 removed B25 and V01; B30, V02 and V03 become quantity two. Both spring stations now use the front-style anchor stack. Net reduction from P3: 14 assembly screws, 18 nuts, eight washers and five separate spacers. Q4 additionally removes the rear collar and its included clamp screw (two modeled solids); no replacement fastener is added. This is a part-count comparison, not a strength or price claim.

The full Q list is in [PARTS_LIST.md](PARTS_LIST.md), [browser table](output/parts_list.html), [CSV](output/bom.csv) and [JSON](output/bom.json). The inherited open purchasing/fit issues are carried forward explicitly. The new body also changes the cable-gland wall from 3.175 to 8 mm; that stack must be checked.
'''
(R/'PARTS_CHANGES.md').write_text(changes)
old=M['old_custom_mass_g'];new=M['new_custom_mass_g'];ob=M['old_custom_bounds'];nb=M['new_custom_bounds']
size=lambda d:' × '.join(f'{d[k]:.1f}' for k in ('x_mm','y_mm','z_mm'))
readme=f'''# Rev Q4 — machined housing comparison

The moving body combines the tray, side walls, compact pivot supports and motor/bearing pedestals into one 6061 part. A separate fixed bridge attaches to stock pipe clamps; a stepped cover closes the top with four screws. The purchased motor clamp and bearing posts remain. Rev P3 is preserved unchanged. Q4 retains Q1’s 2 mm radius around the body’s outside bottom perimeter, the 0.5 mm radius on the cover’s exposed upper perimeter, and 1 mm radii on the bridge perimeter. Internal floor junctions and functional seating faces remain flat; the original Q milestone is preserved as `rev-q-machined-study`.

[Interactive Q3/Q4 comparison](http://127.0.0.1:8775/output/comparison.html) · [new model only](http://127.0.0.1:8775/output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [assembly STEP](cad/transom_machined_rev_q.step) · [parts list](PARTS_LIST.md) · [machining notes](MANUFACTURING.md)

| Comparison | P3 flat panels | Q machined |
|---|---:|---:|
| Custom installed pieces | 11 | 3 |
| Calculated custom-part mass | {old/1000:.3f} kg | {new/1000:.3f} kg |
| Custom-part envelope, X × Y × Z | {size(ob)} mm | {size(nb)} mm |
| Modeled component groups | 159 | 105 |

Q4 eliminates 14 net assembly screws, 18 nuts, eight washers and five net loose spacers versus P3. Six drivetrain spacers remain integrated into the body; the revised rear spring adds one anchor spacer. The reported CAD bounds are {nb['x_mm']-ob['x_mm']:.1f} mm wider, {ob['y_mm']-nb['y_mm']:.1f} mm shallower and {ob['z_mm']-nb['z_mm']:.1f} mm shorter than P3; it is not uniformly smaller. Curved-face bounding boxes can be conservative. These dimensions exclude retained projecting hardware and are not an installed swept envelope.

## Compact drivetrain revision

| Dimension / count | Q3 | Q4 |
|---|---:|---:|
| Nominal body length |230 mm|215.5 mm|
| Nominal body width |77 mm|71 mm|
| Floor / side-wall thickness |8 /8 mm|5 /5 mm|
| Stock wheel shaft length |100 mm|80 mm|
| Shaft collars |2|1|
| Flexible coupling length |25 mm|25 mm|

The motor and coupling move14.5mm toward the wheel. The coupling's wheel-side hub takes over the rear collar's axial-location role through the existing2mm spacer. The front bearing is reversed so its protruding inner ring meets the remaining front collar directly. Both bearings remain48mm apart, and the wheel's load path stays through them rather than the gearbox bearings. No smaller bearings, custom shaft or rigid coupling is introduced. Motor/shaft insertion remains12.5/11mm with1.5mm shaft-end gap; front shaft projection beyond the collar is2.5mm nominal.

The rear hinge/spring station moves forward14.5mm. The pipe clamps remain in their old positions because moving the rear clamp forward hits the modeled housing swivel bosses. A larger open socket recess in the fixed bridge and a simple R2 relief in the moving ear clear the stationary rear bolt. Width drops6mm by bringing in both outside side walls while retaining the61mm internal pocket width. End walls remain8mm nominal. The motor moves with its mounting pedestals; rear cover screw stations move forward and all cover screws move inwards with the walls. This is a complete CAD/BOM change, not merely a shortened display mesh.

Compared with Q3, custom aluminum falls by {M['q3_to_q4']['custom_mass_removed_g']:.1f}g, to {new/1000:.3f}kg. Q3 is preserved at `rev-q3-compact-rear-spring` and in the comparison's left panel. The physical shaft-stop arrangement needs an assembly/endplay check: locate with the coupling's wheel-side hub, then tighten its motor-side clamp at the flexure's free length. Do not squeeze the two bearing inner rings together or stretch the coupling to take up a gap.

## Cost and alternatives

Shortening and narrowing the housing reduces the minimum stock envelope; thinner walls reduce finished mass. Neither implies a proportional price reduction: CNC setup, pocketing, fixturing and finishing still require a quote. The updated three-part machining package includes all geometric changes.

The verified shaft/collar purchase subset falls **$4.99** before freight/tax:100mm shaft$4.29→80mm shaft$3.79, plus one$4.49 collar eliminated. M4×18 motor screws are a$3.89/25pack; their price difference from the old pack is excluded. Those prices were checked2026-10-14; the remaining BOM prices are inherited audit observations. See [selection evidence](research/Q4_SELECTION.md). No total delivered-project saving or CNC quote is asserted.

A shorter rigid coupler would sacrifice alignment compliance. The checked23mm NBK flexible option is rated0.5Nm, below this motor's1.35Nm rated torque, so it was rejected. The retained25mm coupling still needs torque/slip qualification. Replacing the stock bearing posts with machined bearing seats could remove more bolts, but adds precision bores and bearing-retention features; it has no demonstrated cost advantage here. The implemented change reduces the space around the coupling without buying a premium miniature coupling.

## Loads and service

The tire reaction reaches the floor through two stock bearing posts; motor torque reaches it through the stock motor clamp. Integral side-wall pivot supports transfer these loads through the pivots and springs to the fixed bridge, two stock pipe clamps and original swiveling housing. The cover is not the primary support.

Added moving mass is approximately {M['estimated_moving_mass_change_g']/1000:.3f} kg relative to P3, using modeled materials. Adding that change to the prior assumed 1.2 kg moving mass gives {M['estimated_new_moving_mass_kg']:.3f} kg; this is not measured. The conditional spring target is {M['conditional_spring_force_each_N']:.2f} N each ({M['conditional_spring_torque_Nmm']/1000:.3f} Nm combined). Spring force at the actual extension, traction, housing grip and overload behavior remain untested.

The cover lifts off on the bench after detaching the moving module. Hinge-pin access slots allow the sampled withdrawal path. In the viewer, **Cover OFF** creates a virtual near-wall section; it is not a physical removable wall or proof of in-situ lid removal.

## Validation and limits

Saved reports: [CAD/STEP and motion](output/verification.json), [mounting-seat continuity](output/support_checks.json), [mass and sampled service paths](output/comparison_metrics.json), [drivetrain contacts and conditional floor screen](output/drivetrain_checks.json), and [delivery consistency](output/delivery_checks.json). They record their own scope; CAD validity does not establish machinability, load capacity or physical operation.

Open release conditions include the discontinued/undimensioned pipe-clamp connection, inherited short pivot-thread retention stack, CNC supplier/tooling approval, finished bushing fits, cover screw corrosion finish, cable-gland and wire access, actual site/load/travel, spring calibration, heat/dust performance and protected end-limit/jam/runtime controls. Q resolves the former marginal bearing-bolt insertion by changing the floor grip to give 4 mm nominal engagement; it does not resolve those unrelated issues. No FEA, environmental test, working controls or physical proof is claimed.

See [MANUFACTURING.md](MANUFACTURING.md) before using the individual STEP files. The three-part archive is a **machining review package**, not an approved production order. Previous CAD milestones are retained in Git; this comparison is on `codex/compact-drivetrain-q4`.
'''
(R/'README.md').write_text(readme)
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ('Q01_body.step','Q02_cover.step','Q03_bridge.step','manifest.json'):z.write(R/'machining'/n,n)
 z.write(R/'MANUFACTURING.md','READ_BEFORE_QUOTING.md')
print(f'Wrote {len(rows)} linked BOM rows, comparison, manufacturing-review ZIP.')
