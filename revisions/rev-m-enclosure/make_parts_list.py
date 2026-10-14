from pathlib import Path
import csv,json,collections
R=Path(__file__).resolve().parent
parts=json.loads((R/'output/model_data.json').read_text())['parts'];counts=collections.Counter(p['sku'] for p in parts)
rows=[]
for q in csv.DictReader((R.parent/'rev-l-hybrid/parts_list.csv').open()):
 if q['id'].startswith('L01_') or q['id'].startswith('L02_') or q['id'].startswith('L03_') or q['id']=='L06':continue
 if q['id'].startswith('L11_'):q['quantity']=counts['M4 x '+q['id'].split('_')[1]]
 if q['id']=='L12':q['quantity']=counts['M4 DIN934 plain nut']
 if q['id']=='L14':q['quantity']=16
 if q['id']=='L09':q['status']='Pivot insertion approximately9.85mm, spring13.33mm using assumed35mm boss radius. Check female thread depth, bottoming and free shaft running fit.'
 if q['id']=='M09':q['status']='Stock posts and stock3mm spacers, not custom standoffs. Manufacturer specifies high-carbon steel bearings: humidity/corrosion service remains unqualified.'
 rows.append(q)
def add(id,part,sku,qty,url,status):rows.append(dict(id=id,part=part,sku=sku,quantity=qty,url=url,status=status))
add('E07','Stock 3/8 inch two-post pivot clamping mount','1400-0032-0375',2,'https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-3-8-bore/','Original manufacturer STEP. $7.99 each displayed2026-10-14. Replaces L face hubs; mounts directly to enclosure wall. M4x10 engagement nominal6.825mm; verify receiving depth.')
add('E08','M4 standard washer, approximately9mm OD x1mm','selection pending',4,'https://www.mcmaster.com/washers/for-screw-size~m4/','Selection link; exact material and thickness must be selected to match9mm OD x1mm CAD envelope. Used on removable roof. SKU is not purchase-verified.')
for m in json.loads((R/'cut-files/manifest.json').read_text())['parts']:
 add('CUT_'+m['id'],m['id'].replace('_',' ')+f" / {m['thickness_mm']}mm {m['material']}",m['id'],m['quantity'],'https://app.sendcutsend.com/','Prototype file; obtain supplier preflight and quote. Roof needs two opposite45 degree bends; all other panels flat.')
# Installation allowances have source links but are deliberately not fictitious finalized SKUs.
add('E09','Cable edge protection / grommet trim, cut to fit','selection pending',1,'https://www.mcmaster.com/grommet-edging/','Rear14mm top-open cable notch in3.175mm sheet. Select compatible edge thickness, cable size, heat and UV rating; not modeled.')
add('E10','Cable strain-relief clip and fastener kit','selection pending',1,'https://www.mcmaster.com/cable-clamps/','Final cable diameter and clip position must be confirmed; provide service loop for full housing swivel and8 degree release. Not modeled.')
with (R/'parts_list.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['id','part','sku','quantity','url','status']);w.writeheader();w.writerows(rows)
text='# Rev M enclosure mechanical parts list\n\nSix custom enclosure panels; all clamps, pivot mounts, axle and bearing supports remain stock. Counts of modeled screws/nuts come from the CAD. **Prototype, not an order-ready kit:** clamp availability/grip, spring force, running fits, bending preflight, corrosion suitability and cable accessories remain open. Source links are provided for every row; selection links are explicitly distinguished from exact purchasable SKUs. Controls and end limits remain the earlier separate specification.\n\n| Item | Qty | Source and status |\n|---|---:|---|\n'
for q in rows:text+=f"| {q['part']} ({q['sku']}) | {q['quantity']} | [Source]({q['url']}). {q['status']} |\n"
text+='\nNo complete cost or lowest-price claim: custom panels need a supplier quote, and stock/pack prices plus shipping need a purchasing audit. No purchases or uploads made.\n'
(R/'PARTS_LIST.md').write_text(text)
