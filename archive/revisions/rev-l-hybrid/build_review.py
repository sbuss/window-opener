"""Generate honest CAD-based old/new images and synchronized local 3D review."""
from pathlib import Path
import ast,json,math,itertools,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;PR=R.parents[1];OLD=PR/'revisions/rev-k-compact'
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
draw.text((45,28),'TRANSOM DRIVE / STOCK CLAMPS + CUSTOM CARRIAGE',font=title,fill='#263c43')
draw.text((45,78),'Same motor and tire. Purchased clamps replace the layered custom jaws. Same scale.',font=small,fill='#586e74')
for x,label,sub in [(35,'REV K  /  PREVIOUS CUSTOM CLAMPS','Layered custom jaws, clamp bolts and bushings'),(975,'REV L  /  HYBRID STOCK CLAMPS','Purchased split rings and short threaded eyes')]:
 draw.text((x+15,126),label,font=head,fill='#263c43');draw.text((x+15,166),sub,font=small,fill='#586e74')
for yy,h,pulley,ay,ax in [(210,525,True,-1.05,-.38),(770,400,False,-1.05,-.38)]:
 pa,pb=parts(a,pulley),parts(b,pulley);v=np.concatenate([np.array(q['vertices']) for q in pa+pb]);lo=v.min(0);hi=v.max(0)
 frame={'vertices':list(itertools.product(*zip(lo,hi))),'faces':[],'color':[0,0,0]}
 im.paste(render(pa+[frame],890,h,ay,ax),(30,yy));im.paste(render(pb+[frame],890,h,ay,ax),(970,yy))
draw=ImageDraw.Draw(im);draw.text((48,737),'BELOW: pulley hidden to expose the support and drive',font=small,fill='#586e74')
draw.text((48,1200),'Only four cut pieces remain: base, two pivot cheeks and spring rail.',font=head,fill='#263c43')
draw.text((48,1250),'Review prototype: clamp fit/grip, spring selection and joint strength remain unverified.',font=small,fill='#586e74')
im.save(R/'output/comparison.png')
# Unique flat profiles, drawn directly from the manufacturing DXF coordinates.
manifest=json.loads((R/'cut-files/manifest.json').read_text());im=Image.new('RGB',(2400,960),'#f5f4ee');draw=ImageDraw.Draw(im)
draw.text((45,28),'THREE PROFILES / FOUR CUT PIECES',font=title,fill='#263c43');draw.text((45,85),'6061-T6 • all 3.175mm • Stock housing clamps • Prototype profiles; not released',font=small,fill='#586e74')
for x,m in zip((90,870,1650),manifest['parts']):
 lines=(R/'cut-files'/m['dxf']).read_text().splitlines();pairs=list(zip(map(int,lines[::2]),lines[1::2]));entities=[];cur=None
 for code,val in pairs:
  if code==0:
   if cur:entities.append(cur)
   cur={'type':val,'d':{}} if val in ('LINE','CIRCLE','ARC') else None
  elif cur:cur['d'][code]=val
 sc=2.7;y=180
 for e in entities:
  d=e['d'];cx=x+float(d[10])*sc;cy=y+(m['bounds_mm'][1]-float(d[20]))*sc
  if e['type']=='ARC':
   rr=float(d[40])*sc;start=-float(d[51]);end=-float(d[50]);draw.arc((cx-rr,cy-rr,cx+rr,cy+rr),start=start,end=end,fill='#34515b',width=2)
  elif e['type']=='CIRCLE':
   rr=float(d[40])*sc;draw.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline='#34515b',width=2)
  else:draw.line((cx,cy,x+float(d[11])*sc,y+(m['bounds_mm'][1]-float(d[21]))*sc),fill='#34515b',width=3)
 draw.text((x,730),m['id']+'  /  qty '+str(m['quantity']),font=head,fill='#263c43')
 draw.text((x,775),' × '.join(f'{q:.1f}' for q in m['bounds_mm'])+' mm',font=small,fill='#586e74')
draw.text((45,855),'Tab-and-slot joints bolt together with captured M4 nuts. Deburr before assembly.',font=head,fill='#263c43')
draw.text((45,905),'Prototype quote files: verify sheet thickness/slot fit and supplier preflight before purchasing.',font=small,fill='#586e74')
im.save(R/'output/cut_layout.png')
# Use proven kinematic/WebGL renderer for each model, with camera synchronization.
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
def viewer(d,isnew,compact):
 t=template.replace('__DATA__',json.dumps(d,separators=(',',':'))).replace('__REPORT__','{}')
 t=t.replace("let t=+el('release').value*Math.PI/180,cy=P.roller_center_y_mm","let t=(P.engagement_angle_deg + +el('release').value)*Math.PI/180,cy=P.hinge_y").replace('[P.hinge_x,P.roller_center_y_mm,-64]','[P.hinge_x,P.hinge_y,-64]')
 t=t.replace("m.name==='Motor_swing_carriage'","(m.name.startsWith('Custom_')||m.name==='Stock_motor_channel'||m.name.startsWith('Hinge_support_plate_'))")
 t=t.replace('One housing clamp. One spring hinge.','Custom-cut carriage.' if isnew else 'Preserved stock-parts carriage.').replace('Rev F · Entire direct-drive carriage pivots','Rev L · Hybrid stock-clamp prototype' if isnew else 'Rev K · Preserved custom-clamp study')
 t=t.replace('One wide housing collar supports a braced hinge. A tension spring pulls the entire motor and roller carriage toward the pulley. Clamp grip, spring choice and joint detail remain provisional.','Stock split rings and short rod-end eyes support the compact carriage. Clamp grip, thread depth and pivot running fit require physical checks.' if isnew else 'Original Rev K model, preserved unchanged. Same camera and kinematics as the custom-cut comparison.')
 t=t.replace('<input id="structure" type="checkbox" checked>','<input id="structure" type="checkbox">')
 t=t.replace('<p><a href="../../rev-e-offset/output/motion_review.html">Previous belt-drive model</a></p>','<p><a href="comparison.html">Side-by-side comparison</a></p>')
 t=re.sub(r'<p><a href="../cad/transom_direct_rev_f.FCStd">.*?<p><a href="verification.json">Geometry / motion checks</a></p>', '<p><a href="../cad/transom_hybrid_rev_l.FCStd">New FreeCAD model</a> · <a href="../cad/transom_hybrid_rev_l.step">STEP</a></p><p><a href="cut_layout.png">Cut layout</a> · <a href="../README.md">Design notes</a> · <a href="verification.json">Checks</a></p>',t,flags=re.S)
 t=t.replace('let ay=.65,ax=-.45','let ay=-1.05,ax=-.38')
 t=t.replace("function visible(m){", "function visible(m){if(['output','pivot'].includes(m.group)&&!el('structure').checked)return false;")
 t=t.replace("let b=s.B,c=s.C;for(let x", "let b=s.B,c=s.C;if(el('structure').checked){for(let x").replace("b,6.35,'Straight screw'));", "b,6.35,'Straight screw'));}")
 t=t.replace(".concat([[0,P.cross_shaft_y-P.crank_radius-10,P.cross_shaft_z-P.crank_radius-10],[0,P.cross_shaft_y+P.crank_radius+10,P.cross_shaft_z+P.crank_radius+10]].map(rot))", ".concat(el('structure').checked?[[0,P.cross_shaft_y-P.crank_radius-10,P.cross_shaft_z-P.crank_radius-10],[0,P.cross_shaft_y+P.crank_radius+10,P.cross_shaft_z+P.crank_radius+10]].map(rot):[])")
 t=t.replace("tag.textContent=id;", "tag.style.display=(!el('structure').checked&&['B','C'].includes(id))?'none':'block';tag.textContent=id;")

 # Shared bounds for every view/visibility mode, independent of each model envelope.
 bounds_parts=[]
 for q in a['parts']+b['parts']:
  v=np.asarray(q['vertices']);lo=v.min(0);hi=v.max(0)
  bounds_parts.append({'name':q['name'],'group':q['group'],'vertices':list(itertools.product(*zip(lo.tolist(),hi.tolist())))})
 t=t.replace('const D=', 'const COMPARE_M='+json.dumps(bounds_parts,separators=(',',':'))+';const D=')
 t=t.replace('all=M.filter(visible).flatMap(m=>m.vertices.map(rot))','all=COMPARE_M.filter(visible).flatMap(m=>m.vertices.map(rot))')
 # No page-dependent calls to a remote service; camera messages only within this review.
 sync="""\nfunction shareCamera(){if(parent!==window)parent.postMessage({kind:'camera',ay,ax,zoom},location.origin)}
const oldMove=cv.onpointermove;cv.onpointermove=e=>{oldMove(e);if(drag)shareCamera()};const oldWheel=cv.onwheel;cv.onwheel=e=>{oldWheel(e);shareCamera()};
window.addEventListener('message',e=>{if(e.source!==parent||e.origin!==location.origin)return;const m=e.data;if(m.kind==='camera'){ay=m.ay;ax=m.ax;zoom=m.zoom;request()}if(m.kind==='controls'){el('crank').value=m.crank;el('release').value=m.release;el('structure').checked=m.site;request()}});
"""
 t=t.replace('</script></html>',sync+'</script></html>')
 if compact:t=t.replace('</style>','header,aside{display:none}.layout{display:block;height:100vh}canvas{height:100vh!important}.muted{display:none}</style>')
 return t
(R/'output/old_compare.html').write_text(viewer(a,False,True));(R/'output/new_compare.html').write_text(viewer(b,True,True));(R/'output/motion_review.html').write_text(viewer(b,True,False))
(R/'output/comparison.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rev K vs Rev L · Transom opener</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header{padding:20px 28px;border-bottom:1px solid #d3d9d4}h1{font-size:27px;margin:0 0 8px}p{margin:6px 0;color:#586e74}main{display:grid;grid-template-columns:1fr 1fr}.panel{min-width:0;border-right:1px solid #d3d9d4}h2{font-size:19px;padding:15px 24px;margin:0}iframe{border:0;width:100%;height:65vh}.controls{display:flex;gap:24px;align-items:center;padding:16px 28px;flex-wrap:wrap}a{color:#277184}footer{padding:0 28px 22px;font-size:14px}button{padding:7px 12px;background:#fff;border:1px solid #b9c3c3;border-radius:5px;color:inherit;cursor:pointer}@media(max-width:800px){main{grid-template-columns:1fr}iframe{height:50vh}}</style><header><h1>Custom jaws → stock clamps</h1><p>Drag either model to rotate both. Scroll to zoom. Views share the same scale. Turn on surroundings to inspect the housing swivel and linkage.</p></header><main><section class="panel"><h2>Rev K / custom clamp jaws</h2><iframe id="old" src="old_compare.html" title="Preserved Rev K custom-cut model"></iframe></section><section class="panel"><h2>Rev L / stock clamps + cut carriage</h2><iframe id="new" src="new_compare.html" title="New custom-cut model"></iframe></section></main><div class="controls"><button id="iso">Perspective</button><button id="end">End view</button><button id="side">Side view</button><label>Window motion <input id="crank" type="range" min="-68" max="48" value="18"></label><label>Release <input id="release" type="range" min="0" max="8" value="0"></label><label><input id="site" type="checkbox"> Show surroundings</label></div><footer><p>Stock clamps, eyes, shaft and hubs. Four custom carriage plates instead of twelve cut pieces. Two clamps carry the hinge; the third anchors the spring. Stock clamp availability, grip and pivot fit still need confirmation.</p><p><a href="motion_review.html">Inspect new model</a> · <a href="comparison.png">Comparison image</a> · <a href="cut_layout.png">Cut-file layout</a> · <a href="../README.md">Design and manufacturing notes</a></p></footer><script>const frames=['old','new'].map(id=>document.getElementById(id));function send(m,except){frames.forEach(f=>{if(f.contentWindow!==except)f.contentWindow.postMessage(m,location.origin)})}window.addEventListener('message',e=>{if(e.origin===location.origin&&frames.some(f=>f.contentWindow===e.source)&&e.data.kind==='camera')send(e.data,e.source)});function control(){send({kind:'controls',crank:+document.getElementById('crank').value,release:+document.getElementById('release').value,site:document.getElementById('site').checked})}['crank','release','site'].forEach(id=>document.getElementById(id).oninput=control);document.getElementById('iso').onclick=()=>send({kind:'camera',ay:-1.05,ax:-.38,zoom:1});document.getElementById('end').onclick=()=>send({kind:'camera',ay:0,ax:0,zoom:1});document.getElementById('side').onclick=()=>send({kind:'camera',ay:Math.PI/2,ax:0,zoom:1});</script></html>''')
print('Generated CAD comparison, cut layout and synchronized viewers.')
