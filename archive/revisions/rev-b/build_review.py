"""Render a same-scale comparison and a self-contained interactive Rev B review."""
import json,math,html,csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[1]
B=json.loads((ROOT/'output/model_mesh.json').read_text())
A=json.loads((PROJECT/'output/model_mesh.json').read_text())
report=json.loads((ROOT/'output/geometry_check.json').read_text())
def bounds(parts):
    v=[v for p in parts for v in p['vertices']]
    return [max(p[i] for p in v)-min(p[i] for p in v) for i in range(3)]
aa=bounds([q for q in A if q['group'] not in ('existing','limits')])
bb=[report['installed_addon_bounds'][k] for k in ('width_x_mm','height_y_mm','depth_z_mm')]
stats={'rev_a_mm':[round(v,1) for v in aa],'rev_b_mm':bb,'width_reduction_pct':round(100*(1-bb[0]/aa[0])),
       'depth_reduction_pct':round(100*(1-bb[2]/aa[2])),
       'bounding_box_reduction_pct':round(100*(1-math.prod(bb)/math.prod(aa))),
       'scope':'Modeled add-on including mounts/cover; excludes existing operator, remote electronics and field-located limit switches. Site adapter geometry remains provisional.'}
(ROOT/'output/comparison.json').write_text(json.dumps(stats,indent=2)+'\n')

def visible(parts,revision,cover=True):
    if revision=='A':return [m for m in parts if m['group'] not in ('guard','limits') and (m['group']!='existing' or 'pulley' in m['name'])]
    return [m for m in parts if m['group']!='context' and (cover or m['group'] not in ('shell','cosmetic'))]
def rot(p):
    x,y,z=p;ay=-.65;ax=.23
    u=math.cos(ay)*x+math.sin(ay)*z;d=-math.sin(ay)*x+math.cos(ay)*z
    return u,math.cos(ax)*y-math.sin(ax)*d,math.sin(ax)*y+math.cos(ax)*d
def draw_model(d,parts,box,scale=None):
    vv=[rot(v) for m in parts for v in m['vertices']]
    lo=[min(p[i] for p in vv) for i in (0,1)];hi=[max(p[i] for p in vv) for i in (0,1)]
    sc=scale or min((box[2]-box[0])/(hi[0]-lo[0]),(box[3]-box[1])/(hi[1]-lo[1]))
    cx=(lo[0]+hi[0])/2;cy=(lo[1]+hi[1])/2;faces=[]
    for m in parts:
        v=[rot(p) for p in m['vertices']]
        for f in m['faces']:
            a,b,c=[v[i] for i in f];u=[b[i]-a[i] for i in range(3)];q=[c[i]-a[i] for i in range(3)]
            n=[u[1]*q[2]-u[2]*q[1],u[2]*q[0]-u[0]*q[2],u[0]*q[1]-u[1]*q[0]];norm=math.sqrt(sum(x*x for x in n)) or 1
            sh=.65+.35*abs((n[0]*-.35+n[1]*.6+n[2]*.72)/norm)
            col=tuple(int(min(255,x*255*sh)) for x in m['color'])
            pp=[((box[0]+box[2])/2+(p[0]-cx)*sc,(box[1]+box[3])/2-(p[1]-cy)*sc) for p in (a,b,c)]
            faces.append((sum(p[2] for p in (a,b,c))/3,pp,col))
    for _,pp,col in sorted(faces,key=lambda q:q[0]):d.polygon(pp,fill=col)
    return sc
font='/System/Library/Fonts/Supplemental/Arial.ttf'
f1=ImageFont.truetype(font,43);f2=ImageFont.truetype(font,26);f3=ImageFont.truetype(font,20)
im=Image.new('RGB',(1800,1150),'#eeeee8');d=ImageDraw.Draw(im)
d.text((65,42),'TRANSOM / A QUIETER SHAPE',fill='#273b3e',font=f1)
d.text((66,106),'REV B    Rounded cover · compact bearings · concealed spring · same motor',fill='#657274',font=f2)
for x in (45,925):d.rounded_rectangle((x,174,x+830,964),radius=20,fill='#fafaf7')
sc=2.40
draw_model(d,visible(A,'A'),(75,265,845,890),sc)
draw_model(d,visible(B,'B'),(955,265,1725,890),sc)
d.text((80,200),'REV A / OPEN FRAME',fill='#536669',font=f2)
d.text((960,200),'REV B / COMPACT COVER',fill='#273b3e',font=f2)
d.text((80,915),'153 × 210 × 220 mm',fill='#657274',font=f2)
d.text((960,915),'99 × 176 × 179 mm',fill='#273b3e',font=f2)
d.text((65,1002),f"{stats['width_reduction_pct']}% narrower   /   {stats['depth_reduction_pct']}% shallower   /   {stats['bounding_box_reduction_pct']}% smaller bounding box",fill='#273b3e',font=f2)
d.text((65,1050),'Same image scale. Dimensions include provisional mounting hardware; existing pulley excluded from measurements.',fill='#657274',font=f3)
d.text((65,1081),'Design study only: mounting, bearing fits, enclosure and spring preload still need a physical test.',fill='#657274',font=f3)
im.save(ROOT/'output/comparison.png')
im=Image.new('RGB',(1400,1100),'#eeeee8');d=ImageDraw.Draw(im)
d.text((55,36),'REV B / INSIDE THE COVER',fill='#273b3e',font=f1)
d.text((56,94),'The metal chassis carries the load. The cover keeps the mechanism tidy.',fill='#657274',font=f2)
draw_model(d,visible(B,'B',False),(120,180,1280,990))
im.save(ROOT/'output/inside.png')

# Shopping changes; retain electronics and motor specifications from Rev A.
parts=json.loads((PROJECT/'output/parts_data.json').read_text())
for r in parts['rows']:
    if r['id']=='M05':r.update(part='608 ball bearings 8 x 22 x 7 mm, 1600-0722-0008',quantity=1,unit_usd=3.99,extended_usd=3.99,price_basis='Observed USD / 2 pack',url='https://www.servocity.com/8mm-id-x-22mm-od-non-flanged-ball-bearing-2-pack/',notes='Replaces both large KFL08 housings. Requires reamed metal seats and outer-race retainers; these bearings do not lock the shaft.')
    elif r['id']=='M06':r.update(part='Compression spring candidate, McMaster 9434K135 / 5 pack',unit_usd=15,extended_usd=15,price_basis='Budget allowance; exact price unverified',url='https://www.mcmaster.com/products/precision-compression-springs/',notes='One installed; catalog 31.75 mm free length, 15.24 mm OD, 45 lbf/in. Set preload only after force measurement. Minimum listed length at max load 16.97 mm. Spring steel requires dry/protected installation.')
    elif r['id']=='M07':r.update(part='3 mm aluminum and 2 / 0.6 mm steel offcuts for shaped plates, bracket and retainers',unit_usd=30,extended_usd=30,price_basis='Material allowance; cutting/forming labor excluded',notes='Replaces rectangular stock layout. Metal bearing seats, thin retainers and bent motor bracket need more accurate fabrication than Rev A.',url='https://www.mcmaster.com/products/aluminum-sheets/')
    elif r['id']=='M08':r.update(part='ASA roller, rounded main cover and underside lid',unit_usd=10,extended_usd=10,price_basis='Material-only allowance',notes='Three printed parts, can share one print job if printer volume permits. Finishing, inserts and outsourced print setup can add cost. Case is cosmetic and not a structural bearing carrier.')
    elif r['id']=='M09':r.update(part='Shorter M6 pivot, M4 braces and bracket bolts, M3 bearing retainers, 8 mm collar, cover screws',unit_usd=16,extended_usd=16,price_basis='Budget allowance',notes='Replaces Rev A long-bolt assortment. Final bolt lengths, retaining shims, spring adjuster and positive service latch must be checked against physical stack.')
    elif r['id']=='M10':r.update(part='Short metal spacers and bearing shims',unit_usd=4,extended_usd=4,notes='Nominal M4 bridge spacers 36 mm x2; M6 pivot spacers 36 / 8 / 5 mm; 8 mm shaft inner-race spacer 3.2 mm. Adjust for delivered hardware and end play.')
    elif r['id']=='M11':r.update(part='Site-fit mounting hardware, spring retention and overhead tether',unit_usd=6,extended_usd=6,notes='Case already budgeted with printed parts. Field mounting geometry remains unknown; secure to sound stationary support. Extra guard detailing may be required.')
parts['summary']={g:round(sum(r['extended_usd'] for r in parts['rows'] if r['group']==g),2) for g in ('Core','Smart add-on')}
parts['summary']['all_new_smart_total']=round(sum(parts['summary'].values()),2)
parts['summary']['scope']='DIY materials/components only. Several new fabrication items are allowances. Tax, shipping, finishing, tools and outside fabrication excluded; not a ready-to-order cart.'
(ROOT/'output/parts_data.json').write_text(json.dumps(parts,indent=2)+'\n')
with (ROOT/'parts_list.csv').open('w',newline='') as f:
    cw=csv.DictWriter(f,fieldnames=parts['rows'][0].keys());cw.writeheader();cw.writerows(parts['rows'])

template=(ROOT/'viewer_template.html').read_text()
template=template.replace('__MODEL_B__',json.dumps(B,separators=(',',':'))).replace('__MODEL_A__',json.dumps(A,separators=(',',':'))).replace('__STATS__',json.dumps(stats))
(ROOT/'output/review.html').write_text(template)
print(json.dumps(stats,indent=2));print(json.dumps(parts['summary'],indent=2))
