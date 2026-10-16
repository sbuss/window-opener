"""Build S/R2 comparison from the preserved R2 renderer; no geometry substitutes."""
from pathlib import Path
import json,re,itertools
R=Path(__file__).resolve().parent;OLD=R.parent/'rev-r2-stock-shaft'
D=json.loads((R/'output/model_data.json').read_text());PREV=R.parent/'rev-t2-countersunk';old=json.loads((PREV/'output/model_data.json').read_text())
base=(OLD/'output/motion_review.html').read_text()
start=base.index(';const D=')+len(';const D=');_,length=json.JSONDecoder().raw_decode(base[start:])
base=base[:start]+json.dumps(D,separators=(',',':'))+base[start+length:]
bounds=[]
for data in (old,D):
 for q in data['parts']:
  if q['group'] not in ('housing','adapter','follower','spring','structure','pivot','output','roof'):continue
  lo=[min(v[i] for v in q['vertices']) for i in range(3)];hi=[max(v[i] for v in q['vertices']) for i in range(3)]
  bounds.append(dict(name=q['name'],group=q['group'],vertices=list(itertools.product(*zip(lo,hi)))))
a=base.index('const COMPARE_M=')+len('const COMPARE_M=');b=base.index(';const D=',a)
base=base[:a]+json.dumps(bounds,separators=(',',':'))+base[b:]
a=base.index('function visible(m){');b=base.index('function spring(p,m)',a)
visible="""function visible(m){
 if(!el('plates').checked&&['S_metal_base','Front_capture_plate','Front_capture_keeper','Rear_bent_hanger'].includes(m.name))return false;
 if(!el('cover').checked&&(m.name.startsWith('S_printed_')||(m.name.startsWith('S_lid_')||m.name.startsWith('T_lid_'))))return false;
 if(['axes','glazing','rejected'].includes(m.group))return false;
 if(['structure','pivot','output'].includes(m.group))return el('structure').checked;
 if(m.group==='roof')return el('roof').checked;
 if(m.group==='follower')return el('drive').checked;
 if(m.group==='adapter')return el('adapter').checked;
 return true;}
"""
base=base[:a]+visible+base[b:]
base=base.replace('R2 external hanger','T3 top enclosure screws').replace('R2 · Stock 6 × 60 mm axle · Stock rear hinge · Existing operator swivel retained','T3 · Two top enclosure screws · Solid printed bottom')
base=base.replace('Rear support outside. One front spring.','Metal load base. Printed ASA shell.').replace('Cover on / OFF = virtual section','ASA covers / OFF = exposed metal base')
base=base.replace('The front draw-bolt spring loads the cover beside its sidewall.','The spring bears on the metal base. The covers are removable.')
a=base.index('Two machined parts:body and cover.');b=base.index('</p>',a)
base=base[:a]+'Zero custom CNC parts. Motor,bearing,hinge and spring loads stay in metal. Two printed ASA enclosure halves replace the milled enclosure.150°F is a design target;the actual print and hot operation need commissioning.'+base[b:]
base=base.replace('Compare with preserved Q17','Compare with preserved T2').replace('transom_hanger_rev_r2','transom_hybrid_rev_t3')
base=base.replace('../machining/rev-r2-review.zip','sendcutsend_rev_t3.zip').replace('Manufacturing review ZIP','SendCutSend ZIP')
base=base.replace('<a href="load_checks.json">Load / heat screens</a>','<a href="load_checks.json">Load / heat screens</a> · <a href="asa_print_rev_t3.zip">ASA print ZIP</a> · <a href="../PRINTING.md">Printing</a>')
(R/'output/motion_review.html').write_text(base)
compact='header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}'
(R/'output/new_compare.html').write_text(base.replace('</style>',compact+'</style>'))
op=(PREV/'output/motion_review.html').read_text().replace('</style>',compact+'</style>');op=re.sub(r'href="[^"]*"','href="#"',op)
(R/'output/old_compare.html').write_text(op)
comparison="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>T2 / T3 · Countersunk hardware</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header{padding:22px 28px;border-bottom:1px solid #d3d9d4}h1{font-size:27px;margin:0 0 8px}p{line-height:1.5;margin:8px 0;color:#586e74}main{display:grid;grid-template-columns:1fr 1fr}.panel{min-width:0;border-right:1px solid #d3d9d4}h2{font-size:19px;padding:15px 24px;margin:0}iframe{border:0;width:100%;height:62vh}.controls{display:flex;gap:22px;align-items:center;padding:16px 28px;flex-wrap:wrap}a{color:#277184}footer{padding:0 28px 24px;font-size:14px}button{padding:7px 12px;background:#fff;border:1px solid #b9c3c3;border-radius:5px;color:inherit;cursor:pointer}@media(max-width:800px){main{grid-template-columns:1fr}iframe{height:48vh}}</style><header><h1>T3 · Two top enclosure screws</h1><p>Two top screws retain both printed enclosure halves through metal sleeves into tapped metal returns. No underside cover fasteners;solid overlapping bottom. T2 is preserved.</p></header><main><section class="panel"><h2>T2 / preserved: four cover fasteners</h2><iframe id="old" src="old_compare.html" title="Preserved T2 model"></iframe></section><section class="panel"><h2>T3 / two top screws, solid-bottom clamshell</h2><iframe id="new" src="new_compare.html" title="New T3 enclosure model"></iframe></section></main><div class="controls"><button id="iso">Perspective</button><button id="rear">Rear</button><button id="end">End</button><button id="side">Side</button><label>Window motion <input id="crank" type="range" min="-68" max="48" value="18"></label><label>Release <input id="release" type="range" min="-.2" max="1.1" step=".1" value="0"></label><label><input id="site" type="checkbox"> Structure</label><label><input id="cover" type="checkbox" checked> Covers on / OFF = inspect chassis</label></div><footer><p>Two M4×12 top screws replace four lid/shell screws. Stock5mm sleeves carry preload into tapped metal returns. The two printed halves overlap at the top fixings and across their solid bottom. Remove screws/washers and lift sleeves,then separate halves sideways. Eight fewer required stock pieces;one extra return bend and two taps. BOM T3.1 stock$151.07 before shipping/tax/fabrication. Spring-stop sleeve joins McMaster;no separate Mouser order. CAD geometry is unchanged.</p><p>One conduit enters at the rear, beside the motor. Electronics stay in the shaded wall controller. 150°F/65.56°C is a design target; CAD does not establish printed-part creep life or whole-device temperature rating.</p><p><a href="motion_review.html">Inspect T3</a> · <a href="parts_list.html">Parts</a> · <a href="../cad/transom_hybrid_rev_t3.FCStd">FreeCAD</a> · <a href="../cad/transom_hybrid_rev_t3.step">Assembly STEP</a> · <a href="sendcutsend_rev_t3.zip">SendCutSend ZIP</a> · <a href="asa_print_rev_t3.zip">ASA print ZIP</a> · <a href="../sendcutsend/UPLOAD_GUIDE.md">Upload guide</a> · <a href="../PRINTING.md">Print instructions</a> · <a href="../MANUFACTURING.md">Assembly</a> · <a href="geometry_checks.json">Fit / motion</a> · <a href="load_checks.json">Loads / heat</a></p></footer><script>
const frames=['old','new'].map(id=>document.getElementById(id));function send(m,except){frames.forEach(f=>{if(f.contentWindow!==except)f.contentWindow.postMessage(m,location.origin)})}window.addEventListener('message',e=>{if(e.origin===location.origin&&frames.some(f=>f.contentWindow===e.source)&&e.data.kind==='camera')send(e.data,e.source)});
function control(){let m={kind:'controls',crank:+document.getElementById('crank').value,release:+document.getElementById('release').value,site:document.getElementById('site').checked,cover:document.getElementById('cover').checked};send(m)}
['crank','release','site','cover'].forEach(id=>document.getElementById(id).oninput=control);for(let[id,ay,ax]of[['iso',1.05,.52],['rear',2.7,.3],['end',0,0],['side',Math.PI/2,0]])document.getElementById(id).onclick=()=>send({kind:'camera',ay,ax,zoom:1});frames.forEach(f=>f.addEventListener('load',control));control();</script></html>"""
(R/'output/comparison.html').write_text(comparison)
print('Built T2 / T3 synchronized comparison')
