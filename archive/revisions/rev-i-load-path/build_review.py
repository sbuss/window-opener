"""Render the catalog assembly and reuse the established local WebGL review."""
from pathlib import Path
import ast,json,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parents[1]
sys.path.insert(0,str(PROJECT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
D=json.loads((ROOT/'output/model_data.json').read_text());P=D['parameters'];M=D['parts']
R=json.loads((ROOT/'output/verification.json').read_text())
tree=ast.parse((PROJECT/'revisions/rev-c-site/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render'],type_ignores=[]),'<depth renderer>','exec'))
def swing(p):
 t=math.radians(P['engagement_angle_deg']);x,y,z=p;dx=x-P['hinge_x'];dy=y-P['hinge_y']
 return [P['hinge_x']+dx*math.cos(t)-dy*math.sin(t),P['hinge_y']+dx*math.sin(t)+dy*math.cos(t),z]
def posed_parts(site=False):
 pose=solve(P,P['nominal_crank_angle_deg']);out=[]
 for m in M:
  if m['group'] in ('glazing','axes') or m['name'].startswith('Adjacent'):continue
  if not site and m['group'] not in ('housing','follower','adapter','spring'):continue
  if site and m['group']=='roof':continue
  v=[swing(p) if m['spring_moving'] else p for p in m['vertices']]
  if site and m['group'] in ('housing','follower','adapter','spring'):v=[body_point(P,pose,p) for p in v]
  out.append(m|{'vertices':v})
 return out
font='/System/Library/Fonts/Supplemental/Arial.ttf'
f1=ImageFont.truetype(font,36);f2=ImageFont.truetype(font,23);f3=ImageFont.truetype(font,18)
im=Image.new('RGB',(1800,1150),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((45,30),'REV I / FEWER PARTS, WIDER HINGE SUPPORT',font=f1,fill='#263c43')
d.text((47,90),'One motor clamp • 64 mm hinge spacing • Stock 6 mm mounting blocks',font=f2,fill='#586e74')
im.paste(render(posed_parts(),1120,825,.72,-.35),(25,150))
im.paste(render(posed_parts(),610,825,0,0),(1150,150))
d=ImageDraw.Draw(im)
d.text((47,990),'Wider support spacing reduces rocking loads. The third clamp retains the spring anchor.',font=f2,fill='#263c43')
d.text((47,1035),'Conditional load study: pipe-clamp grip and boss dimensions remain unverified; trial spring is not qualified.',font=f3,fill='#586e74')
d.text((47,1070),'All proposed metal parts are stock. Read the load-path report and parts audit before ordering.',font=f3,fill='#586e74')
im.save(ROOT/'output/catalog_overview.png')
t=(PROJECT/'revisions/rev-f-direct/viewer_template.html').read_text()
t=t.replace('Transom · Simple spring mount','Transom · Load-path revision').replace('One housing clamp. One spring hinge.','Wider support. Fewer moving parts.').replace('Rev F · Entire direct-drive carriage pivots','Rev I · Load-path study · Stock components')
t=t.replace('One wide housing collar supports a braced hinge. A tension spring pulls the entire motor and roller carriage toward the pulley. Clamp grip, spring choice and joint detail remain provisional.','Two hinge supports are now 64 mm apart on thick stock blocks. One motor clamp and one redundant hinge-shaft collar are removed. The third pipe clamp provides spring leverage. Pipe clamp grip and spring force are not qualified; read the load-path analysis.')
t=t.replace('Motor_swing_carriage','Stock_motor_channel').replace("let t=+el('release').value*Math.PI/180,cy=P.roller_center_y_mm","let t=(P.engagement_angle_deg + +el('release').value)*Math.PI/180,cy=P.hinge_y")
t=t.replace('[P.hinge_x,P.roller_center_y_mm,-64]','[P.hinge_x,P.hinge_y,-64]')
t=t.replace('transom_direct_rev_f','transom_load_rev_i').replace('../../rev-e-offset/output/motion_review.html','../../rev-h-clamp/output/motion_review.html').replace('Previous belt-drive model','Preserved Rev H model')
t=t.replace('<p><a href="kinematics.png">Pivot explanation</a> · <a href="pivot_overview.png">CAD overview</a> · <a href="direct_comparison.png">Before / after</a></p>','<p><a href="catalog_overview.png">CAD overview</a> · <a href="../PARTS_LIST.md">Stock parts audit</a> · <a href="../LOAD_PATH_REVIEW.md">Load-path analysis</a> · <a href="load_paths.png">Forces</a></p>')
t=t.replace('<p><a href="../cad/pose_in_freecad.FCMacro">FreeCAD motion slider macro</a></p>','')
t=t.replace('Show carriage metalwork','Show motor tray').replace('Release hides the undeformed spring coil.','Release hides the spring; its force and travel stop remain unverified.')
t=t.replace('<p><a href="verification.json">Geometry / motion checks</a></p>','<p><a href="verification.json">Geometry / motion checks</a></p><p><a href="../../rev-h-clamp/output/motion_review.html">Preserved Rev H</a></p><p><a href="comparison.png">Before / after</a></p>')
R=json.loads((ROOT/'output/verification.json').read_text())
t=t.replace('__DATA__',json.dumps(D,separators=(',',':'))).replace('__REPORT__',json.dumps(R))
(ROOT/'output/motion_review.html').write_text(t)
print('Rendered catalog assembly and motion review')
