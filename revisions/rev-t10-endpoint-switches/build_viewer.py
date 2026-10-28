"""Current single-model review with measured fixed-cover switch mounts."""
from pathlib import Path
import json,re,itertools
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
data=json.loads((R/'output/model_data.json').read_text());P=data['parameters']
s=(ROOT/'revisions/rev-t9-value-drive/output/motion_review.html').read_text()
i=s.index(';const D=')+9;_,n=json.JSONDecoder().raw_decode(s[i:]);s=s[:i]+json.dumps(data,separators=(',',':'))+s[i+n:]
bounds=[]
for q in data['parts']:
 lo=[min(v[i]for v in q['vertices'])for i in range(3)];hi=[max(v[i]for v in q['vertices'])for i in range(3)]
 bounds.append(dict(name=q['name'],group=q['group'],vertices=list(itertools.product(*zip(lo,hi)))))
i=s.index('const COMPARE_M=')+len('const COMPARE_M=');j=s.index(';const D=',i);s=s[:i]+json.dumps(bounds,separators=(',',':'))+s[j:]
s=s.replace('id="structure" type="checkbox"','id="structure" type="checkbox" checked')
s=s.replace('<title>Transom · T9 lower-current value drive</title>','<title>T10 · Existing-arm limit switches</title>')
s=s.replace('Metal load base. Printed ASA shell.','Existing arm · Fixed-cover limit switches').replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T10 · Measured 21.5 mm rod / 37 mm axial gap · Drag to orbit · Cutaway shown by default')
s=s.replace('<div class="buttons">','<div class="buttons"><button id="detail">Switch detail</button><button id="endA">End A</button><button id="endB">End B</button>')
s=s.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on switch mounts</label><p id="limitstate"></p><label>Window linkage angle')
s=s.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note">Existing arm operates both rollers. Blue A mounts directly on stock 35 mm standoffs; orange B uses stock 40 mm standoffs and one small flat extension plate. No added shaft clamp or rotating tab.</p>')
s=s.replace('Illustrative range, not measured window endpoints. Pulley spin is omitted. Spring coil animation is illustrative.','Inherited illustrative range. A/B are not measured OPEN/CLOSE assignments. Adjust actual trip positions during installation. Roller/lever motion is a dimensional envelope.')
s=s.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="../README.md">Mount details / parts</a></p>')
a=s.index('<p class="note" id="note">');b=s.index('</aside>',a)
s=s[:a]+'''<p class="note" id="note">Measured rod and gap are included. Arm radius/profile, nonlocal cover outline and endpoint angles remain context estimates. Nominal digital clearances are checked; physical stopping margin is not established.</p><hr><p><a href="../cad/transom_endpoint_t10.FCStd">FreeCAD assembly</a> · <a href="../cad/transom_endpoint_t10.step">STEP assembly</a> · <a href="../cad/L01_extension_cut_mm.dxf">Flat extension DXF</a> · <a href="export_verification.json">Export checks</a></p><p><a href="../../../prototypes/t9-fit-print/T9-metal-fit-print.zip">Unchanged metal-base fit print ZIP</a></p>'''+s[b:]
# Switch state and actuator displacement, using the same contact envelope as CAD.
pos=s.index('function draw(){')
func='''function limitDep(c,theta){let t=theta*Math.PI/180,e=[0,-Math.cos(t),Math.sin(t)],C=[0,P.cross_shaft_y,P.cross_shaft_z];function gap(dep){let p=c.free_center.map((x,i)=>x+c.normal[i]*dep),r=p.map((x,i)=>x-C[i]),v=Math.max(0,Math.min(52,r[1]*e[1]+r[2]*e[2]));return Math.hypot(r[1]-v*e[1],r[2]-v*e[2])-12.4}if(gap(0)>=0)return 0;let l=0,h=7;for(let i=0;i<30;i++){let m=(l+h)/2;if(gap(m)<0)l=m;else h=m}return h}
function transformPart(p,m,s,theta){if(['housing','follower','adapter','spring'].includes(m.group))return body(spring(p,m),s);if(m.arm_moving){let t=-theta*Math.PI/180,dy=p[1]-s.C[1],dz=p[2]-s.C[2];return[p[0],s.C[1]+dy*Math.cos(t)-dz*Math.sin(t),s.C[2]+dy*Math.sin(t)+dz*Math.cos(t)]}if(m.group==='limit_actuator'){let c=P.limit_switches.find(c=>m.name.startsWith(c.id)),dep=limitDep(c,theta),weight=1;if(m.name.endsWith('lever')){let hinge=c.origin.map((x,i)=>x+29*c.U[i]-15.9*c.normal[i]),d=c.free_center.map((x,i)=>x-hinge[i]),r=p.map((x,i)=>x-hinge[i]);weight=Math.max(0,Math.min(1,r.reduce((a,x,i)=>a+x*d[i],0)/d.reduce((a,x)=>a+x*x,0)))}return p.map((x,i)=>x+c.normal[i]*dep*weight)}return p}
'''
s=s[:pos]+func+s[pos:]
s=s.replace("vertices:m.vertices.map(p=>['housing','follower','adapter','spring'].includes(m.group)?body(spring(p,m),s):p)","vertices:m.vertices.map(p=>transformPart(p,m,s,theta))")
s=s.replace("for(let x of[-16,16])ms.push(rod([x,c[1],c[2]],[x,b[1],b[2]],8,'Crank'));",'')
s=s.replace("if(['structure','pivot','output'].includes(m.group))return el('structure').checked;","if(['structure','pivot','output','arm','limits','limit_actuator'].includes(m.group))return el('structure').checked;")
s=s.replace("all=COMPARE_M.filter(visible).flatMap(m=>m.vertices.map(rot)).concat([])","all=(el('detailmode').checked?Array.from({length:8},(_,i)=>[i&1?30:-80,i&2?80:-45,i&4?215:55]):COMPARE_M.filter(visible).flatMap(m=>m.vertices)).map(rot)")
s=s.replace("let models=ms.map", "el('limitstate').textContent=P.limit_switches.map(c=>c.id.replace('LIMIT_','End ')+': '+(limitDep(c,theta)>=4?'TRIPPED':'released')).join(' · ');let models=ms.map")
s=s.replace("['structure','roof','drive','adapter','rejected','crank','release','plates','cover']", "['structure','roof','drive','adapter','rejected','crank','release','plates','cover','detailmode']")
s=s.replace("el('iso').onclick=()=>{ay=1.05;", "el('detail').onclick=()=>{el('detailmode').checked=true;ay=1.05;ax=.52;zoom=1;request()};el('endA').onclick=()=>{el('crank').value=-68;request()};el('endB').onclick=()=>{el('crank').value=48;request()};el('iso').onclick=()=>{el('detailmode').checked=false;ay=1.05;")
(R/'output/motion_review.html').write_text(s)
print('T10 single-model review generated')
