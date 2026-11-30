"""Render the corrected mechanism and assemble its exact-kinematics WebGL viewer."""
from pathlib import Path
import sys,json,math,ast
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parents[1]
sys.path.insert(0,str(ROOT/'cad'))
from kinematics import solve,body_point
D=json.loads((ROOT/'output/model_data.json').read_text());P=D['parameters'];M=D['parts'];R=json.loads((ROOT/'output/verification.json').read_text())
# Reuse only the depth renderer definition, without executing the old revision's generator.
tree=ast.parse((PROJECT/'revisions/rev-c-site/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render'],type_ignores=[]),'<shared depth renderer>','exec'))
def rodmesh(a,b,r):
 a=np.array(a,float);b=np.array(b,float);u=(b-a)/np.linalg.norm(b-a);seed=np.array([1,0,0]) if abs(u[0])<.8 else np.array([0,1,0]);v=np.cross(u,seed);v=v/np.linalg.norm(v);w=np.cross(u,v);verts=[];faces=[];N=24
 for center in (a,b):
  for i in range(N):verts.append((center+r*(v*math.cos(i*2*math.pi/N)+w*math.sin(i*2*math.pi/N))).tolist())
 verts.extend([a.tolist(),b.tolist()])
 for i in range(N):j=(i+1)%N;faces.extend([[i,j,N+j],[i,N+j,N+i],[2*N,j,i],[2*N+1,N+i,N+j]])
 return {'vertices':verts,'faces':faces}
def pose_parts(theta):
 p=solve(P,theta);parts=[]
 for m in M:
  if m['group'] in ('rejected','glazing','axes'):continue
  if m['name'].startswith('Adjacent_frame'):continue
  q=dict(m);q['vertices']=[list(body_point(P,p,v)) if m['group'] in ('housing','follower','adapter','spring') else list(v) for v in m['vertices']]
  if m['name']=='Roof_rail_envelope':
   for v in q['vertices']:v[2]=max(-235,min(210,v[2]))
  parts.append(q)
 b,c=p['B'],p['C']
 for x in (-16,16):parts.append({'name':'crank','color':[.55,.59,.56]}|rodmesh((x,c[1],c[2]),(x,b[1],b[2]),8))
 parts.append({'name':'screw','color':[.27,.32,.30]}|rodmesh(body_point(P,p,(0,0,P['pulley_width']/2)),b,6.35))
 parts.append({'name':'pin','color':[.3,.36,.35]}|rodmesh((-20,b[1],b[2]),(20,b[1],b[2]),5))
 return parts
font='/System/Library/Fonts/Supplemental/Arial.ttf';f1=ImageFont.truetype(font,38);f2=ImageFont.truetype(font,24);f3=ImageFont.truetype(font,19)
im=Image.new('RGB',(1800,1150),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((50,30),'REV F / SIMPLE DIRECT SPRING MOUNT',font=f1,fill='#263c43');d.text((52,90),'Motor + roller swing together · One housing collar · Separate spring and housing pivots',font=f2,fill='#586e74')
im.paste(render(pose_parts(P['nominal_crank_angle_deg']),1690,830,.65,-.45),(55,132));d=ImageDraw.Draw(im)
d.text((52,1000),'A: short housing pivot      C: long output shaft      B: screw-to-crank pin',font=f2,fill='#263c43')
d.text((52,1045),'The housing collar carries a compact braced hinge; the tension spring lifts the entire direct-drive carriage.',font=f3,fill='#586e74')
d.text((52,1080),'Mounting concept only: positions, travel, clamp strength, guards and added pivot load still require measurement and testing.',font=f3,fill='#586e74');im.save(ROOT/'output/pivot_overview.png')
# Matched-view comparison from CAD meshes, with a common projection scale.
old=json.loads((PROJECT/'revisions/rev-e-offset/output/model_data.json').read_text())['parts']
old=[m for m in old if m['group'] in ('housing','follower','adapter')]
new=[m for m in M if m['group'] in ('housing','follower','adapter','spring')]
# Add invisible-to-render bounding triangles in the background color to share extents.
bounds=np.concatenate([np.array(m['vertices']) for m in old+new]);lo=bounds.min(0);hi=bounds.max(0)
anchor={'name':'bounds','color':[245/255,244/255,238/255],'vertices':[lo.tolist(),hi.tolist()],'faces':[]}
im=Image.new('RGB',(1800,1160),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((50,28),'BELT DRIVE → SIMPLE SPRING-MOUNTED MOTOR',font=f1,fill='#263c43')
d.text((55,98),'REV E / offset belt + separate mounting rail',font=f2,fill='#586e74');d.text((930,98),'REV F / direct drive on one spring hinge',font=f2,fill='#586e74')
im.paste(render(old+[anchor],820,680,.8,-.35),(45,140));im.paste(render(new+[anchor],820,680,.8,-.35),(925,140));d=ImageDraw.Draw(im)
d.text((55,855),'Extra shaft, pulleys, belt and mounting rail',font=f2,fill='#263c43');d.text((930,855),'Wide collar + braced hinge + tension spring',font=f2,fill='#263c43')
d.text((55,925),'Lowest drive point rises by about 36 mm in the housing coordinate frame.',font=f1,fill='#263c43')
d.text((55,991),'The motor and roller move together for tire pressure. The whole housing still swivels about the user-identified pivot A.',font=f2,fill='#586e74')
d.text((55,1045),'The original roller bearings remain: friction contact does not rely on the motor output bearing carrying the tire load.',font=f2,fill='#586e74')
d.text((55,1100),'Layout study only. Clamp grip, actual dimensions, spring selection, pin retention and fabricated joints need physical confirmation.',font=f3,fill='#586e74')
im.save(ROOT/'output/direct_comparison.png')
# Side-view linkage diagram uses the same solver as CAD; no photorealistic inference.
im=Image.new('RGB',(1800,1030),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((50,30),'THE TWO CIRCLED PIVOTS CONTROL THIS MOTION',font=f1,fill='#263c43')
d.text((52,90),'A and C stay on the carrier. The entire tube + pulley swivels about A; the screw slides along its axis.',font=f2,fill='#586e74')
for i,theta in enumerate([-68,0,48]):
 p=solve(P,theta);x0=55+i*580;sc=1.15
 def pt(v):return (x0+275+v[2]*sc,440-v[1]*sc)
 A,Bb,C=map(pt,[p['A'],p['B'],p['C']]);t0=pt(body_point(P,p,(0,0,-210)));wheel=body_point(P,p,(0,0,0));u=p['axis_unit'];wc=pt(wheel)
 d.rounded_rectangle((x0,160,x0+550,805),radius=14,fill='#fcfbf7')
 d.line([A,C],fill='#b4b9b2',width=4);d.line([t0,Bb],fill='#66766d',width=2);d.line([t0,pt(body_point(P,p,(0,0,-13)))],fill='#7b8884',width=28)
 # The edge-on pulley is perpendicular to its own screw axis.
 ny,nz=u[2],-u[1];ends=[pt((0,wheel[1]+s*60*ny,wheel[2]+s*60*nz)) for s in (-1,1)]
 d.line(ends,fill='#3b4743',width=15);d.line([wc,Bb],fill='#6f7a73',width=8);d.line([C,Bb],fill='#4a77a0',width=19)
 for xy,label,col in [(A,'A', '#b13b87'),(C,'C','#3c72a5'),(Bb,'B','#b47c31')]:
  d.ellipse((xy[0]-8,xy[1]-8,xy[0]+8,xy[1]+8),fill=col);d.text((xy[0]-7,xy[1]-42),label,font=f2,fill=col)
 d.text((x0+22,192),f'Crank {theta:+.0f}° / housing {p["housing_angle_deg"]:+.2f}°',font=f2,fill='#263c43')
 d.text((x0+22,687),f'A–B length: {p["length_AB_mm"]:.1f} mm',font=f2,fill='#263c43')
 d.text((x0+22,729),'One straight tube / screw centerline',font=f3,fill='#586e74')
d.text((52,850),'These are illustrative poses, not measured open/closed endpoints. A is placed 115 mm behind the pulley as an estimate.',font=f3,fill='#586e74')
d.text((52,894),'The motor must follow the housing orientation. A spring arm alone on the fixed carrier does not preserve shaft alignment.',font=f3,fill='#586e74')
im.save(ROOT/'output/kinematics.png')
(root_html:=ROOT/'output/motion_review.html').write_text((ROOT/'viewer_template.html').read_text().replace('__DATA__',json.dumps(D,separators=(',',':'))).replace('__REPORT__',json.dumps(R)))
print('Rendered corrected CAD, pivot diagram, and exact-motion review.')
