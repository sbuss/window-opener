"""Build the current single-model viewer;keep archived review artifacts separate."""
from pathlib import Path
import json,re,itertools
R=Path(__file__).resolve().parent;OLD=R.parent/'rev-r2-stock-shaft'
D=json.loads((R/'output/model_data.json').read_text());PREV=R.parent/'rev-t2-countersunk';old=json.loads((PREV/'output/model_data.json').read_text())
base=(OLD/'output/motion_review.html').read_text().replace('load_checks.json','drive_checks.json')
start=base.index(';const D=')+len(';const D=');_,length=json.JSONDecoder().raw_decode(base[start:])
base=base[:start]+json.dumps(D,separators=(',',':'))+base[start+length:]
bounds=[]
for data in (D,):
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
base=base.replace('R2 external hanger','T9 lower-current value drive').replace('R2 · Stock 6 × 60 mm axle · Stock rear hinge · Existing operator swivel retained','T9 · Stock 330 RPM drive · Two top enclosure screws')
base=base.replace('Rear support outside. One front spring.','Metal load base. Printed ASA shell.').replace('Cover on / OFF = virtual section','ASA covers / OFF = exposed metal base')
base=base.replace('The front draw-bolt spring loads the cover beside its sidewall.','The spring bears on the metal base. The covers are removable.')
a=base.index('Two machined parts:body and cover.');b=base.index('</p>',a)
base=base[:a]+'M4 maintained wall controls; mechanical T9 unchanged. Zero custom CNC parts. Motor, bearing, hinge and spring loads stay in metal. Two printed ASA enclosure halves replace the milled enclosure. No published motor ambient rating; actual hot operation needs commissioning.'+base[b:]
base=base.replace('max="1.1"','max=".3"').replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
base=base.replace('Compare with preserved Q17','Current model view').replace('transom_hanger_rev_r2','transom_hybrid_rev_t9')
base=base.replace('../machining/rev-r2-review.zip','sendcutsend_rev_t9.zip').replace('Manufacturing review ZIP','SendCutSend ZIP')
base=base.replace('<a href="drive_checks.json">Load / heat screens</a>','<a href="drive_checks.json">Load / heat screens</a> · <a href="asa_print_rev_t9.zip">ASA print ZIP</a> · <a href="../PRINTING.md">Printing</a>')
(R/'output/motion_review.html').write_text(base)
compact='header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}'
(R/'output/new_compare.html').write_text(base.replace('</style>',compact+'</style>'))
comparison="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Transom opener · Current model</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header{padding:22px 28px;border-bottom:1px solid #d3d9d4}h1{font-size:27px;margin:0 0 8px}p{line-height:1.5;margin:8px 0;color:#586e74}main{display:grid;grid-template-columns:1fr}.panel{min-width:0;border-right:1px solid #d3d9d4}h2{font-size:19px;padding:15px 24px;margin:0}iframe{border:0;width:100%;height:72vh}.controls{display:flex;gap:22px;align-items:center;padding:16px 28px;flex-wrap:wrap}a{color:#277184}footer{padding:0 28px 24px;font-size:14px}button{padding:7px 12px;background:#fff;border:1px solid #b9c3c3;border-radius:5px;color:inherit;cursor:pointer}@media(max-width:800px){main{grid-template-columns:1fr}iframe{height:48vh}}</style><header><h1>T9 · Lower-current value drive</h1><p>Pololu 30:1 drive, stock 37 mm motor clamp and 10 mm risers. Measured 126 mm pulley and 27 mm tube interfaces retained. Updated R8 base corner for clearance.</p></header><main><section class="panel"><iframe id="new" src="new_compare.html" title="Current transom opener model"></iframe></section></main><div class="controls"><button id="iso">Perspective</button><button id="rear">Rear</button><button id="end">End</button><button id="side">Side</button><label>Window motion <input id="crank" type="range" min="-68" max="48" value="18"></label><label>Release <input id="release" type="range" min="-.2" max=".3" step=".1" value="0"></label><label><input id="site" type="checkbox"> Structure</label><label><input id="cover" type="checkbox"> Covers on / OFF = inspect chassis</label></div><footer><p>Lower-current 330 RPM motor: 28.6 second reference travel, about 36.5 seconds in a hot/low-voltage sensitivity. The accepted goal is 30–35 seconds. Motor uses a stock 37 mm clamp, 10 mm risers and M4 × 20 screws; axle retains its 32 mm clamp, 3 mm risers and M4 × 12 screws. R8 shelf corner increases motor clearance to 1.27 mm. Other custom geometry and the 219.5 mm cover footprint remain.</p><p>One rear conduit carries two 16 AWG motor leads and four 22 AWG limit-loop leads. Controller and supply stay at the shaded wall. Manual M4 uses maintained OPEN–OFF–CLOSE, electrical endpoint/OFF gating, a 40-second timeout and latched jam stop. Controller firmware is included in the wiring page. The motor has no published ambient rating. Initial case/head-air criterion: below 55°C; hot-weather operation requires measured commissioning. Nominal spring length 21 mm, stop 20 mm; release −0.2 to +0.3 degrees.</p><p><a href="motion_review.html">Inspect T9</a> · <a href="parts_list.html">Current parts</a> · <a href="manual_wiring.html">Manual wiring</a> · <a href="../cad/transom_hybrid_rev_t9.FCStd">FreeCAD</a> · <a href="../cad/transom_hybrid_rev_t9.step">Assembly STEP</a> · <a href="sendcutsend_rev_t9.zip">SendCutSend ZIP</a> · <a href="asa_print_rev_t9.zip">ASA print ZIP</a> · <a href="../sendcutsend/UPLOAD_GUIDE.md">Upload guide</a> · <a href="../PRINTING.md">Printing</a> · <a href="../MANUFACTURING.md">Assembly</a> · <a href="../DRIVE_AUDIT.md">Drive and heat</a> · <a href="../MEASUREMENT_TORQUE_AUDIT.md">Measurement and torque audit</a> · <a href="geometry_checks.json">Clearances</a></p></footer><script>
const frames=['new'].map(id=>document.getElementById(id));function send(m,except){frames.forEach(f=>{if(f.contentWindow!==except)f.contentWindow.postMessage(m,location.origin)})}window.addEventListener('message',e=>{if(e.origin===location.origin&&frames.some(f=>f.contentWindow===e.source)&&e.data.kind==='camera')send(e.data,e.source)});
function control(){let m={kind:'controls',crank:+document.getElementById('crank').value,release:+document.getElementById('release').value,site:document.getElementById('site').checked,cover:document.getElementById('cover').checked};send(m)}
['crank','release','site','cover'].forEach(id=>document.getElementById(id).oninput=control);for(let[id,ay,ax]of[['iso',1.05,.52],['rear',2.7,.3],['end',0,0],['side',Math.PI/2,0]])document.getElementById(id).onclick=()=>send({kind:'camera',ay,ax,zoom:1});frames.forEach(f=>f.addEventListener('load',control));control();</script></html>"""
(R/'output/comparison.html').write_text(comparison)
print('Built current single-model viewer')
