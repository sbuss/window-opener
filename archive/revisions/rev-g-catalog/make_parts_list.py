"""Generate the linked catalog list and purchase-pack arithmetic. No orders are placed."""
from pathlib import Path
import csv,json,math
ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parents[1];rows=[]
def add(id,group,part,sku,qty,pack,price,url,note,basis='Catalog USD, checked 2026-09-12'):
 rows.append(dict(id=id,group=group,part=part,sku=sku,quantity_needed=qty,quantity_per_pack=pack,packs_to_buy=math.ceil(qty/pack),price_per_pack_usd=price,line_total_usd=round(math.ceil(qty/pack)*price,2),url=url,fit_note=note,price_basis=basis))
def sc(slug):return json.loads((ROOT/'research'/(slug+'.json')).read_text())['url']
add('M01','Drive','GM37 12 V 18.5 rpm gearmotor with encoder','37SG-3530-270K-EN 12V',1,1,15.58,'https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm','6 x 21.5 mm shaft; 37 x 26.5 mm gearbox, same modeled envelope. Supplier rated 14 rpm / 1.353 Nm / 0.48 A; stall 1.6 A. Selected for estimated 5 lbf pull, about 2.2x rated torque reserve. Family shaft offset 7 mm retained; actual wire exit/traction need trial; encoder unused.')
add('M02','Drive','2 inch black 60A Stealth wheel','am-3156_blk',1,1,7.20,'https://andymark.com/products/stealth-and-sushi-wheels?variant=44493373898924','Choose BLACK, 2 inch, 8 mm Nub bore. Width 25.4 mm spans 22.225 mm pulley rims. It does not enter the groove. Traction/contact remain a bench test.')
add('M03','Drive','6 mm D-bore single-boss HD Nub','am-4308',1,1,2.00,sc('nub'),'Correct 16 mm bolt-circle wheel adapter. Includes its set screw; do not substitute a 16 mm square-pattern hub.')
for r in [
('M04','96 mm full-height U-channel','1120-0003-0096',1,1,6.99,'moving_channel','Fixed to tube using two bands; channel open downward.'),
('M05','192 mm low-side U-channel','1121-0007-0192',1,1,9.99,'lowchannel192','Moving motor tray. The full-height version collides with the tire.'),
('M06','38 mm steel hinge','2902-0005-0038',2,1,7.99,'hinge','Two hinges share one axis. Steel leaves tapped M4; catalog geometry checked, structural rating not supplied.'),
('M07','40 x 40 mm aluminum grid plate','1116-0040-0040',2,1,2.29,'grid40','Two stock plates support hinges on low-side channel.'),
('M08','37 mm clamping motor mount','1400-0032-0037',2,1,8.99,'motor_clamp','Two mounts on gearbox, pinch screws toward spring side. Four 10 mm risers match eccentric motor shaft height.'),
('M09','6 mm pillow block / bearing post','1602-0032-0006',2,1,7.99,'bearing6','One each side of wheel, supported on 3 mm risers.'),
('M10','6 mm D-shaft, 100 mm long','2101-0006-0100',1,1,4.29,'shaft100','Uncut stock length; 6 mm round bearings accept its D profile.'),
('M11','6 mm to 6 mm flexible clamp coupling','4002-0006-0006',1,1,6.99,'coupler6','12.5 mm motor insertion, 11 mm roller shaft insertion, 1.5 mm gap between shaft ends.'),
('M12','6 mm shaft clamping collar','2910-0919-0006',2,1,4.49,'collar6','Integral standoff faces bearing inner ring. Front collar needs listed 2 mm spacer.'),
('M13','8 mm OD extension spring, 48–80 mm eye spacing','2915-0001-0002',1,1,5.49,'spring8','Trial spring only: installed length about 67.4 mm, released about 74.9 mm. Published maximum load is not a spring rate; measure preload before use.'),
('H01','M4 ID spacer, 6 mm OD, 10 mm long','1502-0006-0100',4,4,2.29,'spacer10','Four motor-mount risers.'),
('H02','M4 ID spacer, 6 mm OD, 3 mm long','1502-0006-0030',10,4,1.79,'spacer3','Four bearing risers, four moving hinge spacers, two spring-eye spacers. Buy three packs.'),
('H03','M4 ID spacer, 6 mm OD, 6 mm long','1502-0006-0060',4,4,1.99,'spacer6','Fixed hinge spacing.'),
('H04','4 mm ID / 7 mm OD / 0.50 mm shim','2807-0407-0500',4,12,2.29,'shim05','One beside each moving hinge spacer to compensate for 2.5 mm grid-plate thickness.'),
('H05','6 mm ID / 8 mm OD / 2 mm shaft spacer','1521-0008-0020',1,4,2.29,'spacer6id2','Front bearing inner ring to collar, clears retaining shoulder.'),
('H06','M4 socket-head screw, 9 mm','2800-0004-0009',4,25,3.29,'screw9','Moving plate/hinge: 2.5 +3 +0.5 +3 mm thread engagement.'),
('H07','M4 socket-head screw, 12 mm','2800-0004-0012',12,25,3.59,'screw12','4 bearing, 4 fixed hinge, 4 grid-plate bolts. Verify thread bottoming when assembling.'),
('H08','M4 socket-head screw, 16 mm','2800-0004-0016',6,25,3.79,'screw16','2 spring anchors. Same bag provides 4 bolts for the separate limit stations.'),
('H09','M4 socket-head screw, 18 mm','2800-0004-0018',4,25,3.89,'screw18','Motor clamp feet: 2.5 mm channel +10 mm spacer +5.5 mm thread engagement.'),
('H10','M4 flat washer, 8 mm OD / 1 mm thick','2801-0004-0008',12,25,1.99,'washer4','4 under plate nuts and 4 capturing spring eyes. Same bag provides 4 limit-station washers.'),
('H11','M4 nylon-insert locknut','2812-0004-0007',10,25,2.99,'nylock4','4 plate nuts, 2 spring anchors; same bag provides 4 limit-station nuts.'),
('H12','6-32 socket-head screw, 1-1/4 inch','632128',4,25,4.79,'screw632','25.4 mm wheel +6.35 mm aluminum Nub engagement. No separate nut. Avoid overtightening plastic hub.')]:
 id,part,sku,qty,pack,price,slug,note=r;add(id,'Drive',part,sku,qty,pack,price,sc(slug),note)
add('M14','Drive','SAE 44 full-316 stainless worm-band clamp','Ideal-Tridon 6744-6 / TRI-67-6-HG-44',2,1,2.50,sc('bandclamps'),'32–82 mm diameter range; 12.7 mm band. Modeled wrap perimeter 220.5 mm (~70.2 mm equivalent circle), around BOTH tube and channel. Routing and screw case are envelopes; grip/bending need a trial. Do not choose by tube diameter alone.')
add('L01','Endpoint hardware','Stock plastic micro-switch mounting kit','1207-0032-0001',2,2,4.99,sc('limitmount'),'Includes two small screws per mount; nominal 9.5 mm pitch and 6.4 mm switch body fit checked against SS-01GL2 envelope. Installed endpoint position is not finalized.')
add('L02','Endpoint hardware','40 x 40 mm stock grid plate','1116-0040-0040',2,1,2.29,sc('grid40'),'One per limit station. M4 bolts/nuts/washers from drive bags. Frame attachment and lever strike points require real open/closed poses; no custom metal plate needed.')
# Previously checked electrical items retained with a revised no-fabrication integration note.
old=list(csv.DictReader((PROJECT/'parts_list.csv').open()))
for r in old:
 if r['id'].startswith(('E','S')):
  group='Control' if r['id'].startswith('E') else 'Automation add-on'
  note=r['notes']
  if r['id']=='E03':note='Gold low-level contacts, COM/NC interrupt corresponding driver logic input. Stock L01/L02 mount replaces earlier fabricated switch bracket. See separate fit CAD.'
  if r['id']=='E06':note='Allowance for 2 A fuse/holder, >=12 V DC 3 A master switch, wire, terminal blocks, jack, strain relief, 1k pulldowns and suppression capacitors. Select final cable lengths and enclosure connectors on site.'
  if r['id']=='E07':note='Reusable or catalog plastic enclosure. Button holes in plastic are allowed; no custom fabricated metal. Exact box and cable entries not selected.'
  if r['id']=='S02':note='Also needed for the specified local overload trip. INA219 measures only motor-driver branch; firmware is still required. It provides no independent cutoff.'
  add(r['id'],group,r['part'],r['id'],int(r['quantity']),1,float(r['unit_usd']),r['url'],note,r['price_basis']+'; checked '+r['checked'])
with (ROOT/'parts_list.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
sums={g:round(sum(r['line_total_usd'] for r in rows if r['group']==g),2) for g in dict.fromkeys(r['group'] for r in rows)}
(ROOT/'output/cost_summary.json').write_text(json.dumps(sums,indent=2)+'\n')
manual=round(sums['Drive']+sums['Endpoint hardware']+sums['Control'],2)
allin=round(manual+sums['Automation add-on'],2)
text=f'''# Rev G — catalog parts and fit status

The motor module uses purchased parts only: no metal cutting/drilling, custom shaft, printed tire carrier, or fabricated housing collar. Original vendor STEP files are retained in `cad/vendor/`. The two limit stations are checked as separate assemblies; their final positions and fastening to the window structure are still open.

**Drive module: ${sums['Drive']:.2f}.** Two stock endpoint mounting stations add **${sums['Endpoint hardware']:.2f}**. Basic electrical parts/allowances add **${sums['Control']:.2f}**: **${manual:.2f} before shipping and tax**, including full fastener packs. Adding controller/current/temperature hardware brings the listed budget to **${allin:.2f}**. Firmware and installation are not included; the manual circuit alone has no jam timeout. Reusing a suitable regulated 12 V supply saves $24.95. Reusing an existing Home Assistant room sensor saves $5.95.

These are economical documented candidates, not a claim of the lowest delivered price. The motor is a RobotShop marketplace item fulfilled by E-S Motor; do not assume RobotShop free shipping covers it. Most mechanics share one ServoCity order; wheel and Nub share one AndyMark order. Compare clamp freight with a local equivalent meeting the stated band range/width. Do not spend more merely to reach free-shipping thresholds. Listed electrical miscellaneous/box prices are allowances, not exact completed baskets.

**Ordering hold points:** rope pull is estimated at 5 lbf, with its actual peak unmeasured; the spring's required tension and band grip are unproven; the broad tire must seat on the real rims without walking off; actual end-limit positions/frame screws and guard/catch are not finalized. Buy the trial wheel/mount components knowing this is a bench-fit revision. Do not treat the complete list as installation-ready.

'''
for g in sums:
 text+='## '+g+f" — ${sums[g]:.2f}\n\n| ID / part | Need / buy | SKU | Pack price / total | Fit note |\n|---|---|---|---|---|\n"
 for r in rows:
  if r['group']!=g:continue
  text+=f"| {r['id']} · [{r['part']}]({r['url']}) | {r['quantity_needed']} / {r['packs_to_buy']} × {r['quantity_per_pack']} | {r['sku']} | ${r['price_per_pack_usd']:.2f} / **${r['line_total_usd']:.2f}** | {r['fit_note']} |\n"
 text+='\n'
text+='''## Why these particular interfaces

- The tire is 25.4 mm wide and the pulley is 22.225 mm wide, leaving 1.5875 mm nominal overhang per side. The 6.35–9.525 mm rope groove is much narrower than the tire: contact is on the two outer rims. The real rounded lip profile and tread shoulder reduce the usable alignment margin; a static CAD overlap is not traction proof.
- Wheel and Nub use a **16 mm bolt circle**. A goBILDA **16 mm square** hub does not match. The Nub is clocked 45° relative to its supplier datum; its 6 mm D bore matches the stock shaft. The 6 mm shaft also fits the round 6 mm bearings.
- Low-side channel is essential for the 50.8 mm wheel. The roller center is 27 mm above its tray, on 24 mm-high bearing posts plus 3 mm spacers. The selected motor shaft is 7 mm off the gearbox center, so its mounts need 10 mm spacers.
- Fixed hinge spacers are 6 mm. Moving hinge spacers are 3 mm plus 0.5 mm shims outside 2.5 mm grid plates. These are catalog dimensions; no spacer cutting is needed.
- The two bands wrap the full fixed channel and existing tube. The equivalent diameter is only a length screen; a noncircular clamp's load capacity cannot be inferred from its nominal hose size.

See [assembly and limitations](README.md), [motion review](output/motion_review.html), [machine-readable prices](parts_list.csv), and [saved verification](output/verification.json). The former root parts list describes Rev A and is superseded for mechanics by this list.
'''
(ROOT/'PARTS_LIST.md').write_text(text)
print(sums,'basic',manual,'with automation',allin)
