"""In-situ view from the committed Rev I mesh and the same linkage solver as CAD.
No mechanical geometry changes. Nearby frame is estimated context.
"""
from pathlib import Path
import ast,json,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parents[1]
sys.path.insert(0,str(PROJECT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
data=json.loads((ROOT/'output/model_data.json').read_text());p=data['parameters']
pose=solve(p,p['nominal_crank_angle_deg'])
tree=ast.parse((PROJECT/'revisions/rev-c-site/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render'],type_ignores=[]),'<CAD depth renderer>','exec'))
parts=[];s=np.array([p['hinge_x'],p['hinge_y'],0]);a=math.radians(p['engagement_angle_deg'])
rot=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
for m in data['parts']:
 if m['group']=='glazing' or m['name'].startswith('Adjacent'):continue
 v=np.array(m['vertices'])
 if m['spring_moving']:v=(v-s)@rot.T+s
 if m['group'] in ('housing','adapter','follower','spring'):v=np.array([body_point(p,pose,q) for q in v])
 if m['name']=='Roof_rail_envelope':v[:,2]=np.clip(v[:,2],-250,240)
 color=m['color']
 if m['group']=='adapter' and not m['name'].startswith('Pipe_liner'):color=[.72,.74,.76]
 if m['group']=='structure':color=[.80,.81,.80]
 if m['group']=='roof':color=[.66,.70,.73]
 parts.append(m|{'vertices':v.tolist(),'color':color})
def cylinder(name,a,b,r):
 a,b=np.array(a,dtype=float),np.array(b,dtype=float);u=(b-a)/np.linalg.norm(b-a)
 e=np.array([1.,0,0])
 if abs(np.dot(e,u))>.9:e=np.array([0.,1,0])
 e=np.cross(u,e);e/=np.linalg.norm(e);f=np.cross(u,e)
 v=[]
 for center in (a,b):
  v += [(center+r*(e*math.cos(t*math.pi/18)+f*math.sin(t*math.pi/18))).tolist() for t in range(36)]
 v += [a.tolist(),b.tolist()];faces=[]
 for i in range(36):
  j=(i+1)%36;faces += [[i,j,j+36],[i,j+36,i+36],[72,j,i],[73,i+36,j+36]]
 parts.append(dict(name=name,group='dynamic',vertices=v,faces=faces,color=[.47,.50,.48]))
b,c=pose['B'],pose['C']
for x in (-16,16):cylinder('Crank_'+str(x),(x,c[1],c[2]),(x,b[1],b[2]),8)
cylinder('Crank_pin',(-20,b[1],b[2]),(20,b[1],b[2]),5)
cylinder('Straight_screw',body_point(p,pose,(0,0,p['pulley_width']/2)),b,6.35)
font='/System/Library/Fonts/Supplemental/Arial.ttf';title=ImageFont.truetype(font,38);body=ImageFont.truetype(font,22)
im=Image.new('RGB',(1900,1400),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((50,30),'REV I / IN PLACE AT THE TRANSOM',font=title,fill='#263c43')
d.text((52,92),'Existing carrier and roof frame • Original housing swivel • Straight screw and output linkage',font=body,fill='#586e74')
im.paste(render(parts,1800,1110,.98,-.5),(50,145))
d=ImageDraw.Draw(im)
d.text((52,1290),'CAD geometry in the modeled surroundings; site dimensions and travel remain estimates.',font=body,fill='#586e74')
d.text((52,1332),'Silver hardware follows the moving housing. No new attachment bridges either existing pivot.',font=body,fill='#586e74')
im.save(ROOT/'output/in_situ_cad.png')
(ROOT/'output/in_situ_render_verification.json').write_text(json.dumps(dict(
 source='Committed Rev I model_data.json and Rev F kinematics solver',native_geometry_modified=False,
 crank_angle_deg=p['nominal_crank_angle_deg'],housing_angle_deg=pose['housing_angle_deg'],
 dynamic_cylinders='Same endpoint locations/radii as CAD, rendered without cosmetic screw threads',
 presentation_changes=['Roof rail cropped to z -250..240 mm','Adjacent far-frame members and glazing omitted','Candidate hardware rendered silver'],
 site_dimensions_verified=False),indent=2)+'\n')
print('Saved in_situ_cad.png')
