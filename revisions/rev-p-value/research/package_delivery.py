"""Build printable review drawings, a linked BOM and deterministic cutting ZIP."""
from pathlib import Path
import csv,json,math,html,zipfile,hashlib
R=Path(__file__).resolve().parents[1];esc=html.escape
parts=json.loads((R/'cut-files/manifest.json').read_text())['parts']
rows=json.loads((R/'research/bom.json').read_text())
style='body{font:16px system-ui;color:#203b43;background:#f7f6f0;margin:32px auto;max-width:1250px;padding:0 24px}a{color:#146a7b}h1{font-size:30px}h2{font-size:22px}p{line-height:1.55}table{border-collapse:collapse;width:100%;background:white}th,td{text-align:left;vertical-align:top;border-bottom:1px solid #ccd4d3;padding:12px}th{background:#e4eae7}small{color:#53696f}input{padding:12px;font:inherit;width:100%;margin:12px 0}.card{background:white;padding:25px;margin:25px 0;border:1px solid #ccd4d3;break-inside:avoid}svg{max-width:100%;height:440px}.hold{border-left:4px solid #ae7838;padding:12px;background:#fff6e8}@media print{body{margin:0;font-size:12px}input,nav{display:none}.card{break-after:page;border:0}a{color:inherit}svg{height:420px}}'
head=lambda title:f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{esc(title)}</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{style}</style>'
s=head('Rev P parts list')+'<h1>Rev P · shopping list</h1><p>Mechanical hardware, flat-cut panels, basic controls and optional smart-home additions.</p><nav><a href="output/comparison.html">3D comparison</a> · <a href="sendcutsend/Rev_P_SendCutSend.zip">Cut-file ZIP</a> · <a href="PARTS_LIST.csv">CSV</a> · <a href="ASSEMBLY.md">Assembly</a></nav><p class="hold">P3 supplier audit: full fabrication order on hold. Replace discontinued C01 with a stock clamp and resolve pivot retention, bearing bolt depth and motor protection. Field endpoint mounts remain unresolved. Exact links and selectors are labeled; prices are partial observations.</p><label>Filter parts<input id="search" placeholder="Try spring, M4, controls, or a supplier"></label><table><thead><tr><th>Item</th><th>Need / buy</th><th>Purchase</th><th>Notes</th></tr></thead><tbody>'
for r in rows:
 price=f"<br>${r['pack_price_usd']:.2f} / pack observed" if r['pack_price_usd']!='' else ''
 purchase=f"{r['packs']} × {r['pack_size']} pack" if r['pack_size']!='' else 'Pack quantity: check seller'
 s+=f"<tr><td><b>{esc(r['id'])} · {esc(r['item'])}</b><br><small>{esc(r['group'])}</small></td><td>{r['quantity']} needed<br>{purchase}{price}</td><td><a href=\"{esc(r['url'],quote=True)}\" target=\"_blank\" rel=\"noopener\">{esc(r['sku'])}</a><br><small>{esc(r['link_type'])}</small></td><td>{esc(r['notes'])}</td></tr>"
s+='</tbody></table><p>Price observations2026-10-14. Stock, minimum pack quantities, tax and shipping must be checked at purchase. No supplier order or upload has been made. Reuse owned hardware and consolidate suppliers to save shipping.</p><script>document.getElementById("search").addEventListener("input",e=>{let q=e.target.value.toLowerCase();document.querySelectorAll("tbody tr").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))});</script></html>'
(R/'PARTS_LIST.html').write_text(s)
def svg(m):
 lines=(R/'cut-files'/m['dxf']).read_text().splitlines();pairs=list(zip(map(int,lines[::2]),lines[1::2]));ents=[];cur=None
 for code,val in pairs:
  if code==0:
   if cur:ents.append(cur)
   cur={'t':val,'v':{}} if val in ('LINE','CIRCLE','ARC') else None
  elif cur:cur['v'][code]=val
 w,h=m['bounds_mm'];pad=max(w,h)*.12;stroke=max(w,h)/450
 out=f'<svg viewBox="{-pad} {-pad} {w+2*pad} {h+2*pad}" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#254b59" stroke-width="{stroke}" transform="translate(0,{h}) scale(1,-1)">'
 for e in ents:
  v=e['v'];x=float(v[10]);y=float(v[20])
  if e['t']=='LINE':out+=f'<line x1="{x}" y1="{y}" x2="{v[11]}" y2="{v[21]}"/>'
  elif e['t']=='CIRCLE':out+=f'<circle cx="{x}" cy="{y}" r="{v[40]}"/>'
  else:
   r=float(v[40]);a=math.radians(float(v[50]));span=math.radians((float(v[51])-float(v[50]))%360);pts=[(x+r*math.cos(a+span*i/100),y+r*math.sin(a+span*i/100)) for i in range(101)]
   out+='<polyline points="'+' '.join(f'{a},{b}' for a,b in pts)+'"/>'
 return out+'</g></svg>'
s=head('Rev P part drawings')+'<h1>Rev P · cutting references</h1><p>All dimensions in millimeters. Views scale to page; do not measure from the screen or print. DXF is the1:1 cutting master. All plates flat; no bend operations.</p><p class="hold">P3 audit: do not order the full plate set yet. Clamp connection and pivot retention remain open. Four7.8mm pilots require finish-reaming to8H7; ordinary CNC tolerance is not a substitute for that fit.</p>'
for m in parts:
 note='Laser pilot7.8mm → finish-ream8H7; one per part. Do not enlarge the other holes.' if m['id'].startswith(('P02','P04')) else 'Cut all contours. Deburr by hand; no coating before fit test.'
 if m['id'].startswith('P09'):note='Optional coupon:4.5 /7.8 /10 /6.4mm holes,3.675mm slot, M4 nut-pocket sample. Ream7.8mm test hole to8H7.'
 w,h=m['bounds_mm'];s+=f'<section class="card"><h2>{m["id"]} · quantity{m["quantity"]}</h2><p>{esc(m["material"])} · thickness{m["thickness_mm"]}mm · bounding size{w:.3f} ×{h:.3f}mm</p>{svg(m)}<p>{note}</p><p>Revision P3 · retained prototype profiles · NOT released for full fabrication · source:cut-files/{m["dxf"]}</p></section>'
s+='</html>';(R/'DRAWINGS.html').write_text(s)
fields=['id','quantity','material','thickness_mm','width_mm','height_mm','dxf','secondary_operation']
with (R/'sendcutsend/order_manifest.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
 for m in parts:wr.writerow({k:v for k,v in dict(id=m['id'],quantity=m['quantity'],material=m['material'],thickness_mm=m['thickness_mm'],width_mm=round(m['bounds_mm'][0],4),height_mm=round(m['bounds_mm'][1],4),dxf=m['dxf'],secondary_operation='Finish-ream one7.8mm pilot to8H7' if m['id'].startswith(('P02','P04')) else 'Hand deburr').items()})
# Reproducible ZIP timestamps and no recovery/temp files.
files=[(R/'cut-files/README.md','READ_FIRST.md'),(R/'sendcutsend/order_manifest.csv','order_manifest.csv'),(R/'DRAWINGS.html','REFERENCE_DRAWINGS.html')]
for m in parts:
 folder='00_fit_coupon_first' if m['id'].startswith('P09') else ('10_6061_0.125in' if m['thickness_mm']==3.175 else '20_5052_0.063in')
 files.append((R/'cut-files'/m['dxf'],folder+'/'+m['dxf']))
with zipfile.ZipFile(R/'sendcutsend/Rev_P_SendCutSend.zip','w',zipfile.ZIP_DEFLATED) as z:
 for path,name in files:
  info=zipfile.ZipInfo(name,date_time=(2026,10,14,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,path.read_bytes())
checks={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'cut-files').glob('*')) if p.suffix in ('.dxf','.step')}
checks['sendcutsend/Rev_P_SendCutSend.zip']=hashlib.sha256((R/'sendcutsend/Rev_P_SendCutSend.zip').read_bytes()).hexdigest()
(R/'sendcutsend/SHA256SUMS.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Packaged',len(parts),'DXF masters, drawings, linked BOM and upload manifest.')
