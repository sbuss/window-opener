"""R2/Q17 synchronized interactive CAD comparison;new transverse motion."""
from pathlib import Path
import json,re,itertools
R=Path(__file__).resolve().parent;ROOT=R.parents[1];Q=ROOT/'revisions/rev-q-machined'
D=json.loads((R/'output/model_data.json').read_text());old=json.loads((Q/'output/model_data.json').read_text())
template=(ROOT/'revisions/rev-f-direct/viewer_template.html').read_text()
bounds=[]
for d in (D,old):
 for q in d['parts']:
  if q['group'] not in ('housing','adapter','follower','spring','structure','pivot','output','roof'):continue
  vs=q['vertices'];lo=[min(p[i] for p in vs) for i in range(3)];hi=[max(p[i] for p in vs) for i in range(3)]
  bounds.append(dict(name=q['name'],group=q['group'],vertices=list(itertools.product(*zip(lo,hi)))))
def page(compact=False):
 t=template.replace('__DATA__',json.dumps(D,separators=(',',':'))).replace('__REPORT__','{}')
 t=t.replace('const D=','const COMPARE_M='+json.dumps(bounds,separators=(',',':'))+';const D=',1)
 t=t.replace('One housing clamp. One spring hinge.','Rear support outside. One front spring.').replace('Transom · Simple spring mount','Transom · R2 external hanger')
 t=t.replace('Rev F · Entire direct-drive carriage pivots · Existing A/C pivots retained','R2 · Stock 6 × 60 mm axle · Stock rear hinge · Existing operator swivel retained')
 t=t.replace('min="0" max="8" step=".5"','min="-.2" max="1.1" step=".1"').replace('Roller release','Rear hinge rocking')
 t=t.replace('Release hides the undeformed spring coil.','Spring coil animation is illustrative.').replace('Crank angle','Window linkage angle')
 t=t.replace('<label><input id="plates"','<label><input id="cover" type="checkbox" checked> Cover on / OFF = virtual section</label><label><input id="plates"',1)
 t=t.replace('<input id="structure" type="checkbox" checked>','<input id="structure" type="checkbox">')
 start=t.index('function visible(m){');end=t.index('function request()',start)
 t=t[:start]+'''function visible(m){
 if(!el('plates').checked&&(m.name.startsWith('Machined_')||['Front_capture_plate','Front_capture_keeper','Rear_bent_hanger','R_body_cutaway'].includes(m.name)))return false;
 if(m.name==='R_body_cutaway')return !el('cover').checked&&el('drive').checked;
 if(m.name==='Machined_body'&&!el('cover').checked)return false;
 if((m.name==='Machined_cover'||m.name.startsWith('Q_cover_')||m.name.startsWith('R_cover_'))&&!el('cover').checked)return false;
 if(['axes','glazing','rejected'].includes(m.group))return false;
 if(['structure','pivot','output'].includes(m.group))return el('structure').checked;
 if(m.group==='roof')return el('roof').checked;
 if(m.group==='follower')return el('drive').checked;
 if(m.group==='adapter')return el('adapter').checked;
 return true;}
function spring(p,m){let t=+el('release').value*Math.PI/180,H=P.rear_hinge_axis_mm;
 let yy=H[1]+(P.spring_ledge_under_y_mm-H[1]-(P.drawbolt_xz_mm[1]-H[2])*Math.sin(t))/Math.cos(t),top=yy-P.spring_washer_thickness_mm,bottom=P.spring_bottom_y_mm,L0=P.spring_nominal_length_mm;
 if(m.name==='Front_compression_spring')return[p[0],bottom+(p[1]-bottom)*(top-bottom)/L0,p[2]];
 if(m.name==='Spring_top_washer')return[p[0],p[1]+top-(bottom+L0),p[2]];
 if(!m.spring_moving)return p;
 return[p[0],H[1]+(p[1]-H[1])*Math.cos(t)-(p[2]-H[2])*Math.sin(t),H[2]+(p[1]-H[1])*Math.sin(t)+(p[2]-H[2])*Math.cos(t)];}
''' +t[end:]
 t=t.replace("all=M.filter(visible).flatMap(m=>m.vertices.map(rot))", "all=COMPARE_M.filter(visible).flatMap(m=>m.vertices.map(rot))")
 # Generate the existing crank/screw only when surrounding structure is shown.
 t=t.replace("let b=s.B,c=s.C;for(let x","let b=s.B,c=s.C;if(el('structure').checked){for(let x").replace("b,6.35,'Straight screw'));","b,6.35,'Straight screw'));}")
 t=t.replace(".concat([[0,P.cross_shaft_y-P.crank_radius-10,P.cross_shaft_z-P.crank_radius-10],[0,P.cross_shaft_y+P.crank_radius+10,P.cross_shaft_z+P.crank_radius+10]].map(rot))", ".concat([])")
 t=t.replace("body([P.hinge_x,P.roller_center_y_mm,-64],s)","body(P.rear_hinge_axis_mm,s)")
 t=t.replace("tag.textContent=id;","tag.style.display=(!el('structure').checked&&['B','C'].includes(id))?'none':'block';tag.textContent=id==='S'?'R':id;")
 t=t.replace('Direct motor → coupling → roller.<br>The entire motor carriage swings about S.<br>A separate housing swivel remains at A.','Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The front draw-bolt spring loads the cover beside its sidewall.')
 t=t.replace('<b>S</b> — spring hinge for the whole motor carriage.','<b>R</b> — rear stock hinge; no internal pivot parts.')
 st=t.index('One wide housing collar supports');en=t.index('</p>',st)
 t=t[:st]+'Two machined parts:body and cover. The6x60mm axle is purchased stock. Front jaws are flat-cut;rear hanger is one bent steel plate. Old model is preserved. Stock shaft2101-0006-0060:$3.39. Digital prototype;assembly and hot commissioning remain physical checks.'+t[en:]
 st=t.index('<p><a href="../../rev-e-offset');en=t.index('</p>',st)+4
 t=t[:st]+'<p><a href="comparison.html">Compare with preserved Q17</a> · <a href="parts_list.html">Parts list</a></p>'+t[en:]
 st=t.index('<p><a href="../cad/transom_direct_rev_f.FCStd">');en=t.index('</aside>',st)
 t=t[:st]+'''<p><a href="../cad/transom_hanger_rev_r2.FCStd">FreeCAD</a> · <a href="../cad/transom_hanger_rev_r2.step">STEP</a> · <a href="../machining/rev-r2-review.zip">Manufacturing review ZIP</a></p><p><a href="../MANUFACTURING.md">Manufacturing and assembly</a> · <a href="geometry_checks.json">Geometry checks</a> · <a href="load_checks.json">Load / heat screens</a></p>'''+t[en:]
 t=t.replace("['structure','roof','drive','adapter','rejected','crank','release','plates']","['structure','roof','drive','adapter','rejected','crank','release','plates','cover']")
 t=t.replace('let ay=.65,ax=-.45','let ay=1.05,ax=.52')
 t=t.replace("ay=.65;ax=-.45","ay=1.05;ax=.52")
 sync='''
 function share(){if(parent!==window)parent.postMessage({kind:'camera',ay,ax,zoom},location.origin)}
 const move0=cv.onpointermove;cv.onpointermove=e=>{move0(e);if(drag)share()};const wheel0=cv.onwheel;cv.onwheel=e=>{wheel0(e);share()};
 window.addEventListener('message',e=>{if(e.source!==parent||e.origin!==location.origin)return;let m=e.data;if(m.kind==='camera'){ay=m.ay;ax=m.ax;zoom=m.zoom;request()}if(m.kind==='controls'){el('crank').value=m.crank;el('release').value=m.release;el('structure').checked=m.site;el('cover').checked=m.cover;request()}});
 '''
 t=t.replace('</script></html>',sync+'</script></html>')
 if compact:t=t.replace('</style>','header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}</style>')
 return t
(R/'output/motion_review.html').write_text(page());(R/'output/new_compare.html').write_text(page(True))
oldpage=(Q/'output/motion_review.html').read_text().replace('</style>','header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}</style>')
oldpage=re.sub(r'href="[^"]*"','href="#"',oldpage)
(R/'output/old_compare.html').write_text(oldpage)
comparison='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Q17 / R2 · Transom drive</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header{padding:22px 28px;border-bottom:1px solid #d3d9d4}h1{font-size:27px;margin:0 0 8px}p{line-height:1.5;margin:8px 0;color:#586e74}main{display:grid;grid-template-columns:1fr 1fr}.panel{min-width:0;border-right:1px solid #d3d9d4}h2{font-size:19px;padding:15px 24px;margin:0}iframe{border:0;width:100%;height:62vh}.controls{display:flex;gap:22px;align-items:center;padding:16px 28px;flex-wrap:wrap}a{color:#277184}footer{padding:0 28px 24px;font-size:14px}button{padding:7px 12px;background:#fff;border:1px solid #b9c3c3;border-radius:5px;color:inherit;cursor:pointer}@media(max-width:800px){main{grid-template-columns:1fr}iframe{height:48vh}}</style><header><h1>R2 · Move the support outside</h1><p>One stock rear hinge. One adjustable front spring. No machined pivot parts inside the enclosure. Drag either model to rotate both.</p></header><main><section class="panel"><h2>Q17 / preserved internal pivots</h2><iframe id="old" src="old_compare.html" title="Preserved Q17 model"></iframe></section><section class="panel"><h2>R2 / external stock hanger</h2><iframe id="new" src="new_compare.html" title="R2 external rear hanger"></iframe></section></main><div class="controls"><button id="iso">Perspective</button><button id="rear">Rear / hanger</button><button id="end">End</button><button id="side">Side</button><label>Window motion <input id="crank" type="range" min="-68" max="48" value="18"></label><label>Release <input id="release" type="range" min="0" max="1.1" step=".1" value="0"></label><label><input id="site" type="checkbox"> Surrounding structure</label><label><input id="cover" type="checkbox" checked> Cover on / OFF = virtual section</label></div><footer><p>Custom CNC parts:5 → 2. Both machined drop brackets and internal pivot ears,pins,shims and arc stops are gone. Five custom pieces remain:body,cover,two flat jaws and one bent rear plate. The axle is a$3.39 finished stock part. Hardware count is not reduced:the stock hinge needs ordinary screws and nuts.</p><p>The front compression spring pushes on the cover beside two local rim screws. Unload the spring before removing the cover. The single conduit and shaded wall controller are retained. Release is shown using each model's own travel range.</p><p><a href="motion_review.html">Inspect R2</a> · <a href="parts_list.html">Linked parts list</a> · <a href="../cad/transom_hanger_rev_r2.FCStd">R2 FreeCAD</a> · <a href="../cad/transom_hanger_rev_r2.step">R2 STEP</a> · <a href="/baseline.FCStd">Preserved Q17 FreeCAD</a> · <a href="../machining/rev-r2-review.zip">Manufacturing review ZIP</a> · <a href="../MANUFACTURING.md">Assembly and machining notes</a> · <a href="geometry_checks.json">Fit / motion</a> · <a href="load_checks.json">Loads / heat</a></p><p>Checked digital prototype;no order or supplier approval. Existing structure is photo-derived. Installed grip,traction,wear and hot operation require physical acceptance. Machining-price savings have not been quoted.</p></footer><script>
const frames=['old','new'].map(id=>document.getElementById(id));function send(m,except){frames.forEach(f=>{if(f.contentWindow!==except)f.contentWindow.postMessage(m,location.origin)})}window.addEventListener('message',e=>{if(e.origin===location.origin&&frames.some(f=>f.contentWindow===e.source)&&e.data.kind==='camera')send(e.data,e.source)});
function control(){let m={kind:'controls',crank:+document.getElementById('crank').value,release:+document.getElementById('release').value,site:document.getElementById('site').checked,cover:document.getElementById('cover').checked};frames[0].contentWindow.postMessage({...m,release:m.release*8/1.1},location.origin);frames[1].contentWindow.postMessage(m,location.origin)}
['crank','release','site','cover'].forEach(id=>document.getElementById(id).oninput=control);for(let[id,ay,ax]of[['iso',1.05,.52],['rear',-1.0,.3],['end',0,0],['side',Math.PI/2,0]])document.getElementById(id).onclick=()=>send({kind:'camera',ay,ax,zoom:1});frames.forEach(f=>f.addEventListener('load',control));control();</script></html>'''.replace('\n+','\n')
(R/'output/comparison.html').write_text(comparison)
print('Built Q17/R2 synchronized viewers')
