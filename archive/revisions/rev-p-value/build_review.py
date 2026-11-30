"""Generate honest CAD-based old/new images and synchronized local 3D review."""
from pathlib import Path
import ast,json,math,itertools,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;PR=R.parents[1];OLD=PR/'revisions/rev-o-fabrication'
a=json.loads((OLD/'output/model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
tree=ast.parse((PR/'revisions/rev-c-site/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render'],type_ignores=[]),'<CAD renderer>','exec'))
def parts(d,pulley=True):
 p=d['parameters'];out=[];t=math.radians(p['engagement_angle_deg']);c,s=math.cos(t),math.sin(t)
 for q in d['parts']:
  if q['group'] not in ('housing','adapter','follower','spring') or (not pulley and q['name']=='Existing_pulley'):continue
  v=np.asarray(q['vertices'],dtype=float).copy()
  if q['spring_moving']:
   dx=v[:,0]-p['hinge_x'];dy=v[:,1]-p['hinge_y'];v[:,0]=p['hinge_x']+dx*c-dy*s;v[:,1]=p['hinge_y']+dx*s+dy*c
  out.append(q|{'vertices':v.tolist()})
 return out
font='/System/Library/Fonts/Supplemental/Arial.ttf';title=ImageFont.truetype(font,34);head=ImageFont.truetype(font,25);small=ImageFont.truetype(font,20)
im=Image.new('RGB',(1900,1320),'#f5f4ee');draw=ImageDraw.Draw(im)
draw.text((45,28),'TRANSOM DRIVE / INTEGRATED MECHANISM',font=title,fill='#263c43')
draw.text((45,78),'Two direct clamps. Short internal pivots. Extension springs along the carriage side. Same scale.',font=small,fill='#586e74')
for x,label,sub in [(35,'REV O  /  PRESERVED BASELINE','Torsion springs and 40 mm pivots'),(975,'REV P3  /  SUPPLIER AUDIT','Motor drawing corrected; stock clamp selection pending')]:
 draw.text((x+15,126),label,font=head,fill='#263c43');draw.text((x+15,166),sub,font=small,fill='#586e74')
for yy,h,pulley,ay,ax in [(210,525,True,1.05,.52),(770,400,False,1.05,.52)]:
 pa,pb=[q for q in parts(a,True) if pulley or not (q['name'].startswith('Enclosure_') or q['name']=='Custom_fixed_backbone')],[q for q in parts(b,True) if pulley or not (q['name'].startswith('Enclosure_') or q['name']=='Custom_fixed_backbone')];v=np.concatenate([np.array(q['vertices']) for q in pa+pb]);lo=v.min(0);hi=v.max(0)
 frame={'vertices':list(itertools.product(*zip(lo,hi))),'faces':[],'color':[0,0,0]}
 im.paste(render(pa+[frame],890,h,ay,ax),(30,yy));im.paste(render(pb+[frame],890,h,ay,ax),(970,yy))
draw=ImageDraw.Draw(im);draw.text((48,737),'BELOW: both covers removed to compare the mechanisms',font=small,fill='#586e74')
draw.text((48,1200),'Changed: side-mounted extension springs, shorter pivots and fewer sleeves.',font=head,fill='#263c43')
draw.text((48,1250),'CAD prototype: verify clamp fit, spring calibration and traction before full installation.',font=small,fill='#586e74')
im.save(R/'output/comparison.png')
# Unique flat profiles, drawn directly from the manufacturing DXF coordinates.
manifest=json.loads((R/'cut-files/manifest.json').read_text());im=Image.new('RGB',(2400,2500),'#f5f4ee');draw=ImageDraw.Draw(im)
draw.text((45,28),'INTEGRATED STRUCTURE / PROTOTYPE PROFILES',font=title,fill='#263c43');draw.text((45,85),'6061 structural flats • 5052 side skins / nose • All panels flat; no bending',font=small,fill='#586e74')
for idx,m in enumerate(manifest['parts']):
 x=(90,870,1650)[idx%3];row=idx//3
 lines=(R/'cut-files'/m['dxf']).read_text().splitlines();pairs=list(zip(map(int,lines[::2]),lines[1::2]));entities=[];cur=None
 for code,val in pairs:
  if code==0:
   if cur:entities.append(cur)
   cur={'type':val,'d':{}} if val in ('LINE','CIRCLE','ARC') else None
  elif cur:cur['d'][code]=val
 sc=min(2.5,520/max(m['bounds_mm']));y=180+row*730
 for e in entities:
  d=e['d'];cx=x+float(d[10])*sc;cy=y+(m['bounds_mm'][1]-float(d[20]))*sc
  if e['type']=='ARC':
   rr=float(d[40])*sc;start=-float(d[51]);end=-float(d[50]);draw.arc((cx-rr,cy-rr,cx+rr,cy+rr),start=start,end=end,fill='#34515b',width=2)
  elif e['type']=='CIRCLE':
   rr=float(d[40])*sc;draw.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline='#34515b',width=2)
  else:draw.line((cx,cy,x+float(d[11])*sc,y+(m['bounds_mm'][1]-float(d[21]))*sc),fill='#34515b',width=3)
 draw.text((x,730+row*730),m['id']+'  /  qty '+str(m['quantity']),font=head,fill='#263c43')
 draw.text((x,775+row*730),' × '.join(f'{q:.1f}' for q in m['bounds_mm'])+' mm',font=small,fill='#586e74')
draw.text((45,2350),'Tab-and-slot joints bolt together with captured M4 nuts. Deburr before assembly.',font=head,fill='#263c43')
draw.text((45,2400),'Prototype quote files: verify sheet thickness/slot fit and supplier preflight before purchasing.',font=small,fill='#586e74')
im.save(R/'output/cut_layout.png')
# Use proven kinematic/WebGL renderer for each model, with camera synchronization.
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
def viewer(d,isnew,compact):
 t=template.replace('__DATA__',json.dumps(d,separators=(',',':'))).replace('__REPORT__','{}')
 t=t.replace("let t=+el('release').value*Math.PI/180,cy=P.roller_center_y_mm","let t=(P.engagement_angle_deg + +el('release').value)*Math.PI/180,cy=P.hinge_y").replace('[P.hinge_x,P.roller_center_y_mm,-64]','[P.hinge_x,P.hinge_y,-64]')
 t=t.replace("m.name==='Motor_swing_carriage'","(m.name.startsWith('Custom_')||m.name==='Stock_motor_channel'||m.name.startsWith('Hinge_support_plate_'))")
 t=t.replace('One housing clamp. One spring hinge.','Custom-cut carriage.' if isnew else 'Preserved stock-parts carriage.').replace('Rev F · Entire direct-drive carriage pivots','Rev P3 · Supplier audit / fabrication hold' if isnew else 'Rev O · Preserved enclosure')
 t=t.replace('One wide housing collar supports a braced hinge. A tension spring pulls the entire motor and roller carriage toward the pulley. Clamp grip, spring choice and joint detail remain provisional.','Motor boss and D-flat now match the manufacturer drawing. Housing clamps remain schematic; a purchasable stock replacement is needed. Pivot retention and stalled-motor protection also need correction before release. Two directly mounted clamps carry a short structural roof. Short retained pivots and two adjustable extension springs load the cradle. Cover toggle is a cutaway, not a removal sequence. The spring force must be calibrated; no published rate is assumed. Clamp fit and physical testing remain required.' if isnew else 'Original Rev O model, preserved unchanged. Same camera and kinematics as the custom-cut comparison.')
 t=t.replace('<input id="structure" type="checkbox" checked>','<input id="structure" type="checkbox">')
 t=t.replace('<p><a href="../../rev-e-offset/output/motion_review.html">Previous belt-drive model</a></p>','<p><a href="comparison.html">Side-by-side comparison</a></p>')
 t=re.sub(r'<p><a href="../cad/transom_direct_rev_f.FCStd">.*?<p><a href="verification.json">Geometry / motion checks</a></p>', '<p><a href="../cad/transom_value_rev_p.FCStd">New FreeCAD model</a> · <a href="../cad/transom_value_rev_p.step">STEP</a></p><p><a href="cut_layout.png">Cut layout</a> · <a href="../README.md">Design notes</a> · <a href="verification.json">Checks</a></p>',t,flags=re.S)
 t=t.replace("m.group==='spring'&&+el('release').value>0","m.group==='spring'&&!m.name.includes('leg')&&+el('release').value>0")
 t=t.replace('let ay=.65,ax=-.45','let ay=1.05,ax=.52')
 t=t.replace('<label><input id="structure"', '<label><input id="cover" type="checkbox" checked> Cover / roof on</label><label><input id="structure"')
 t=t.replace("function visible(m){", "function visible(m){if((P.revision.startsWith('O')||P.revision.startsWith('P'))&&(m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone')&&el('cover')&&!el('cover').checked)return false;")
 t=t.replace("function visible(m){", "function visible(m){if(['output','pivot'].includes(m.group)&&!el('structure').checked)return false;")
 t=t.replace("let b=s.B,c=s.C;for(let x", "let b=s.B,c=s.C;if(el('structure').checked){for(let x").replace("b,6.35,'Straight screw'));", "b,6.35,'Straight screw'));}")
 t=t.replace(".concat([[0,P.cross_shaft_y-P.crank_radius-10,P.cross_shaft_z-P.crank_radius-10],[0,P.cross_shaft_y+P.crank_radius+10,P.cross_shaft_z+P.crank_radius+10]].map(rot))", ".concat(el('structure').checked?[[0,P.cross_shaft_y-P.crank_radius-10,P.cross_shaft_z-P.crank_radius-10],[0,P.cross_shaft_y+P.crank_radius+10,P.cross_shaft_z+P.crank_radius+10]].map(rot):[])")
 t=t.replace("tag.textContent=id;", "tag.style.display=(!el('structure').checked&&['B','C'].includes(id))?'none':'block';tag.textContent=id;")

 t=t.replace("m.group==='spring'&&!m.name.includes('leg')&&+el('release').value>0", "m.group==='spring'&&!P.revision.startsWith('P')&&!m.name.includes('leg')&&+el('release').value>0")
 t=t.replace('Release hides the undeformed spring coil.', 'Rev P springs follow their moving eyes; loaded coil shapes are illustrative.')
 t=t.replace('function spring(p,m){', """function spring(p,m){if(m.group==='spring'&&P.revision.startsWith('P')){
 let z=+m.name.split('_').pop(),i=P.hinge_stations_z_mm.indexOf(z),off=P.spring_eye_plane_offsets_mm[i],a=[...P.spring_fixed_xy_mm,z+off],b=[...P.spring_moving_xy_mm,z+off],q=spring(b,{spring_moving:true}),L0=Math.hypot(...b.map((x,i)=>x-a[i])),L=Math.hypot(...q.map((x,i)=>x-a[i])),u0=b.map((x,i)=>(x-a[i])/L0),u=q.map((x,i)=>(x-a[i])/L),v0=[-u0[1],u0[0],0],v=[-u[1],u[0],0],d=p.map((x,i)=>x-a[i]),along=d.reduce((r,x,i)=>r+x*u0[i],0),side=d.reduce((r,x,i)=>r+x*v0[i],0),h=8.0625,shift=along<h?along:along>L0-h?L-(L0-along):h+(along-h)*(L-2*h)/(L0-2*h);return a.map((x,i)=>x+u[i]*shift+v[i]*side+(i===2?d[2]:0));}
 """)
 # Shared bounds for every view/visibility mode, independent of each model envelope.
 bounds_parts=[]
 for q in a['parts']+b['parts']:
  v=np.asarray(q['vertices']);lo=v.min(0);hi=v.max(0)
  bounds_parts.append({'name':q['name'],'group':q['group'],'vertices':list(itertools.product(*zip(lo.tolist(),hi.tolist())))})
 t=t.replace('const D=', 'const COMPARE_M='+json.dumps(bounds_parts,separators=(',',':'))+';const D=')
 t=t.replace('all=M.filter(visible).flatMap(m=>m.vertices.map(rot))','all=COMPARE_M.filter(visible).flatMap(m=>m.vertices.map(rot))')
 # No page-dependent calls to a remote service; camera messages only within this review.
 sync="""\nif(el('cover'))el('cover').onchange=request;
function shareCamera(){if(parent!==window)parent.postMessage({kind:'camera',ay,ax,zoom},location.origin)}
const oldMove=cv.onpointermove;cv.onpointermove=e=>{oldMove(e);if(drag)shareCamera()};const oldWheel=cv.onwheel;cv.onwheel=e=>{oldWheel(e);shareCamera()};
window.addEventListener('message',e=>{if(e.source!==parent||e.origin!==location.origin)return;const m=e.data;if(m.kind==='camera'){ay=m.ay;ax=m.ax;zoom=m.zoom;request()}if(m.kind==='controls'){el('crank').value=m.crank;el('release').value=m.release;el('structure').checked=m.site;if(el('cover'))el('cover').checked=m.cover;request()}});
"""
 t=t.replace('</script></html>',sync+'</script></html>')
 if compact:t=t.replace('</style>','header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}.muted{display:none}</style>')
 return t
(R/'output/old_compare.html').write_text(viewer(a,False,True));(R/'output/new_compare.html').write_text(viewer(b,True,True));(R/'output/motion_review.html').write_text(viewer(b,True,False))
(R/'output/comparison.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rev O vs Rev P · Transom opener</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header{padding:20px 28px;border-bottom:1px solid #d3d9d4}h1{font-size:27px;margin:0 0 8px}p{margin:6px 0;color:#586e74}main{display:grid;grid-template-columns:1fr 1fr}.panel{min-width:0;border-right:1px solid #d3d9d4}h2{font-size:19px;padding:15px 24px;margin:0}iframe{border:0;width:100%;height:65vh}.controls{display:flex;gap:24px;align-items:center;padding:16px 28px;flex-wrap:wrap}a{color:#277184}footer{padding:0 28px 22px;font-size:14px}button{padding:7px 12px;background:#fff;border:1px solid #b9c3c3;border-radius:5px;color:inherit;cursor:pointer}@media(max-width:800px){main{grid-template-columns:1fr}iframe{height:50vh}}</style><header><h1>Rev O → Rev P · value-engineered mechanism</h1><p>Drag either model to rotate both. Scroll to zoom. Views share the same scale. Turn on surroundings to inspect the housing swivel and linkage.</p></header><main><section class="panel"><h2>Rev O / preserved torsion-spring mechanism</h2><iframe id="old" src="old_compare.html" title="Preserved Rev O enclosure"></iframe></section><section class="panel"><h2>Rev P / extension springs + shorter pivots</h2><iframe id="new" src="new_compare.html" title="New custom-cut model"></iframe></section></main><div class="controls"><button id="iso">Perspective</button><button id="end">End view</button><button id="side">Side view</button><label>Window motion <input id="crank" type="range" min="-68" max="48" value="18"></label><label>Release <input id="release" type="range" min="0" max="8" value="0"></label><label><input id="site" type="checkbox"> Show surroundings</label><label><input id="cover" type="checkbox" checked> Cover / roof on</label></div><footer><p>Two clamps, two internal extension springs and 20 mm retained pivots. Flat bolted panels; no bending. Cover toggle is a cutaway. P3 audit: full plate order held for stock-clamp connection and pivot retention. Physical traction, spring force and endpoint mounts still require checking. Motor-jam cutoff is not yet implemented.</p><p><a href="motion_review.html">Inspect new model</a> · <a href="comparison.png">Comparison image</a> · <a href="cut_layout.png">Cut-file layout</a> · <a href="../README.md">Fabrication instructions</a> · <a href="../PARTS_LIST.html">Linked parts list</a> · <a href="../sendcutsend/Rev_P_SendCutSend.zip">Cut-file ZIP</a></p></footer><script>const frames=['old','new'].map(id=>document.getElementById(id));function send(m,except){frames.forEach(f=>{if(f.contentWindow!==except)f.contentWindow.postMessage(m,location.origin)})}window.addEventListener('message',e=>{if(e.origin===location.origin&&frames.some(f=>f.contentWindow===e.source)&&e.data.kind==='camera')send(e.data,e.source)});function control(){send({kind:'controls',crank:+document.getElementById('crank').value,release:+document.getElementById('release').value,site:document.getElementById('site').checked,cover:document.getElementById('cover').checked})}['crank','release','site','cover'].forEach(id=>document.getElementById(id).oninput=control);document.getElementById('iso').onclick=()=>send({kind:'camera',ay:1.05,ax:.52,zoom:1});document.getElementById('end').onclick=()=>send({kind:'camera',ay:0,ax:0,zoom:1});document.getElementById('side').onclick=()=>send({kind:'camera',ay:Math.PI/2,ax:0,zoom:1});</script></html>''')
print('Generated CAD comparison, cut layout and synchronized viewers.')
