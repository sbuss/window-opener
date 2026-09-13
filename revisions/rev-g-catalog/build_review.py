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
d.text((45,30),'REV G / STOCK-PARTS FIT STUDY',font=f1,fill='#263c43')
d.text((47,90),'22.2 mm pulley width • 27.4 mm housing • 60A Stealth tire • No custom metal profiles',font=f2,fill='#586e74')
im.paste(render(posed_parts(),1120,825,.72,-.35),(25,150))
im.paste(render(posed_parts(),610,825,0,0),(1150,150))
d=ImageDraw.Draw(im)
d.text((47,990),'Stock channels, hinges, motor clamps, bearing posts, D-shaft and matched wheel hub.',font=f2,fill='#263c43')
d.text((47,1035),'Band-clamp anchorage is a trial mounting proposal. Grip, tire contact and spring preload require a physical test.',font=f3,fill='#586e74')
d.text((47,1070),'Site dimensions and window endpoint poses remain provisional. Read the fit report before ordering.',font=f3,fill='#586e74')
im.save(ROOT/'output/catalog_overview.png')
t=(PROJECT/'revisions/rev-f-direct/viewer_template.html').read_text()
t=t.replace('Transom · Simple spring mount','Transom · Catalog fit study').replace('One housing clamp. One spring hinge.','Stock hardware around the measured pulley.').replace('Rev F · Entire direct-drive carriage pivots','Rev G · ⅞-inch pulley · 60A Stealth tire')
t=t.replace('One wide housing collar supports a braced hinge. A tension spring pulls the entire motor and roller carriage toward the pulley. Clamp grip, spring choice and joint detail remain provisional.','Stock channels and hinges replace the custom metalwork. Band grip, tire contact and spring preload require testing; the parts list is a candidate, not an installation release.')
t=t.replace('Motor_swing_carriage','Stock_motor_channel').replace("let t=+el('release').value*Math.PI/180,cy=P.roller_center_y_mm","let t=(P.engagement_angle_deg + +el('release').value)*Math.PI/180,cy=P.hinge_y")
t=t.replace('[P.hinge_x,P.roller_center_y_mm,-64]','[P.hinge_x,P.hinge_y,-64]')
t=t.replace('transom_direct_rev_f','transom_catalog_rev_g').replace('../../rev-e-offset/output/motion_review.html','../../rev-f-direct/output/motion_review.html').replace('Previous belt-drive model','Preserved Rev F model')
t=t.replace('<p><a href="kinematics.png">Pivot explanation</a> · <a href="pivot_overview.png">CAD overview</a> · <a href="direct_comparison.png">Before / after</a></p>','<p><a href="catalog_overview.png">CAD overview</a> · <a href="parts_review.html">Parts and prices</a></p>')
t=t.replace('<p><a href="../cad/pose_in_freecad.FCMacro">FreeCAD motion slider macro</a></p>','')
t=t.replace('Show carriage metalwork','Show motor tray').replace('Release hides the undeformed spring coil.','Release hides the spring; its force and travel stop remain unverified.')
t=t.replace('<p><a href="verification.json">Geometry / motion checks</a></p>','<p><a href="verification.json">Geometry / motion checks</a></p><p><a href="../cad/limit_mount_fit.FCStd">Separate stock limit station</a></p>')
t=t.replace('__DATA__',json.dumps(D,separators=(',',':'))).replace('__REPORT__',json.dumps(R))
(ROOT/'output/motion_review.html').write_text(t)
print('Rendered catalog assembly and motion review')
