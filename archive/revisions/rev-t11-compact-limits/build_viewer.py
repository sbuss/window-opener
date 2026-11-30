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
s=s.replace('<title>Transom · T9 lower-current value drive</title>','<title>T11 · Existing-arm limit switches</title>')
s=s.replace('Metal load base. Printed ASA shell.','Compact cover-mounted limits').replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T11 · Measured 21.5 mm rod / 37 mm axial gap · Drag to orbit · Cutaway shown by default')
s=s.replace('<div class="buttons">','<div class="buttons"><button id="detail">Switch detail</button><button id="endA">End A</button><button id="endB">End B</button>')
s=s.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on switch mounts</label><p id="limitstate"></p><label>Window linkage angle')
s=s.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note">Existing arm operates both rollers. Switch bodies sit axially inside the 37 mm gap. Their factory levers reach the arm. Two identical ASA saddles replace all four long spacers and the metal extension plate.</p>')
s=s.replace('Illustrative range, not measured window endpoints. Pulley spin is omitted. Spring coil animation is illustrative.','Inherited illustrative range. A/B are not measured OPEN/CLOSE assignments. Adjust actual trip positions during installation. Roller/lever motion is a dimensional envelope.')
s=s.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="../README.md">Mount details / parts</a></p>')
a=s.index('<p class="note" id="note">');b=s.index('</aside>',a)
s=s[:a]+'''<p class="note" id="note">Measured rod and gap are included. Arm radius/profile, nonlocal cover outline and endpoint angles remain context estimates. Nominal digital clearances are checked; physical stopping margin is not established.</p><hr><p><a href="../cad/transom_endpoint_t11.FCStd">FreeCAD assembly</a> · <a href="../cad/transom_endpoint_t11.step">STEP assembly</a> · <a href="../print/Compact_switch_saddle.stl">Saddle STL ×2</a> · <a href="export_verification.json">Export checks</a></p><p><a href="../../../prototypes/t9-fit-print/T9-metal-fit-print.zip">Unchanged metal-base fit print ZIP</a></p>'''+s[b:]
# Switch state and actuator displacement, using the same contact envelope as CAD.
pos=s.index('function draw(){')
func='''function limitDep(c,theta){let t=theta*Math.PI/180,e=[0,-Math.cos(t),Math.sin(t)],T=[0,c.sign*Math.sin(t),c.sign*Math.cos(t)],C=[0,P.cross_shaft_y,P.cross_shaft_z],dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);function gap(dep){let r=c.free_center.map((x,i)=>x+c.normal[i]*dep-C[i]),rad=dot(r,e);if(rad<0||rad>52)return 1;let support=2.4*Math.abs(dot(c.normal,T))+2.4*Math.abs(dot(c.W,T));return dot(r,T)-(10+support)}if(gap(0)>=0)return 0;let l=0,h=7;for(let i=0;i<30;i++){let m=(l+h)/2;if(gap(m)<0)l=m;else h=m}return h}
function transformPart(p,m,s,theta){if(['housing','follower','adapter','spring'].includes(m.group))return body(spring(p,m),s);if(m.arm_moving){let t=-theta*Math.PI/180,dy=p[1]-s.C[1],dz=p[2]-s.C[2];return[p[0],s.C[1]+dy*Math.cos(t)-dz*Math.sin(t),s.C[2]+dy*Math.sin(t)+dz*Math.cos(t)]}if(m.group==='limit_actuator'){let c=P.limit_switches.find(c=>m.name.startsWith(c.id)),dep=limitDep(c,theta),reach=Math.sqrt(34*34+6.4*6.4-(6.4-dep)*(6.4-dep));if(m.name.endsWith('roller'))return p.map((x,i)=>x+c.normal[i]*dep-c.U[i]*(reach-34));let hinge=c.origin.map((x,i)=>x+29*c.U[i]-15.9*c.normal[i]),r=p.map((x,i)=>x-hinge[i]),dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),a=-dot(r,c.U),b=-dot(r,c.normal),w=dot(r,c.W),d=Math.atan2(6.4-dep,reach)-Math.atan2(6.4,34),aa=a*Math.cos(d)-b*Math.sin(d),bb=a*Math.sin(d)+b*Math.cos(d);return hinge.map((x,i)=>x-c.U[i]*aa-c.normal[i]*bb+c.W[i]*w)}return p}
'''
s=s[:pos]+func+s[pos:]
s=s.replace("vertices:m.vertices.map(p=>['housing','follower','adapter','spring'].includes(m.group)?body(spring(p,m),s):p)","vertices:m.vertices.map(p=>transformPart(p,m,s,theta))")
s=s.replace("for(let x of[-16,16])ms.push(rod([x,c[1],c[2]],[x,b[1],b[2]],8,'Crank'));",'')
s=s.replace("if(['structure','pivot','output'].includes(m.group))return el('structure').checked;","if(['structure','pivot','output','arm','limits','limit_actuator','wiring'].includes(m.group))return el('structure').checked;")
s=s.replace("all=COMPARE_M.filter(visible).flatMap(m=>m.vertices.map(rot)).concat([])","all=(el('detailmode').checked?Array.from({length:8},(_,i)=>[i&1?30:-85,i&2?70:-25,i&4?190:85]):COMPARE_M.filter(visible).flatMap(m=>m.vertices)).map(rot)")
s=s.replace("let models=ms.map", "el('limitstate').textContent=P.limit_switches.map(c=>c.id.replace('LIMIT_','End ')+': '+(limitDep(c,theta)>=4?'TRIPPED':'released')).join(' · ');let models=ms.map")
s=s.replace("['structure','roof','drive','adapter','rejected','crank','release','plates','cover']", "['structure','roof','drive','adapter','rejected','crank','release','plates','cover','detailmode']")
s=s.replace("el('iso').onclick=()=>{ay=1.05;", "el('detail').onclick=()=>{el('detailmode').checked=true;ay=1.05;ax=.52;zoom=1;request()};el('endA').onclick=()=>{el('crank').value=-68;request()};el('endB').onclick=()=>{el('crank').value=48;request()};el('iso').onclick=()=>{el('detailmode').checked=false;ay=1.05;")
s=s.replace('</style>','[id^="tag"]{display:none!important}</style>')
(R/'output/motion_review.html').write_text(s)
print('T11 single-model review generated')
# Reproducible static render page and dimensional comparison. The prior viewer
# omitted lead routing, so omit wiring from both mechanical envelope figures.
render=s.replace('</style>','aside{display:none}.layout{display:block;height:calc(100vh - 92px)}canvas{height:100%!important;width:100%!important}header{height:92px;padding:18px 26px}</style>')
render=render.replace('value="18"','value="48"').replace('Compact cover-mounted limits','Compact limits · Factory levers bridge the gap')
(R/'output/render.html').write_text(render)
def stats(path):
 data=json.loads(path.read_text());parts=[q for q in data['parts']if q['name'].startswith(('LIMIT_','Extension_cover','Limit_B_flat'))and q['group']!='wiring'];v=[p for q in parts for p in q['vertices']]
 lo=[min(p[i]for p in v)for i in range(3)];hi=[max(p[i]for p in v)for i in range(3)]
 return dict(component_count=len(parts),envelope_mm=[round(b-a,2)for a,b in zip(lo,hi)])
old=stats(ROOT/'revisions/rev-t10-endpoint-switches/output/model_data.json');new=stats(R/'output/model_data.json')
report=dict(scope='Switches, actuators, mounts and fasteners; wire routing excluded for comparable scope. Generic washers/locknuts are counted separately; no claim of fewer total pieces.',prior=old,current=new,axis_reductions_percent=[round((a-b)/a*100,1)for a,b in zip(old['envelope_mm'],new['envelope_mm'])])
(R/'output/compactness.json').write_text(json.dumps(report,indent=2)+'\n')
