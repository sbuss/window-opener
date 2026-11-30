"""Conditional rigid-body comparison. Forces N, lengths mm; no strength certification."""
from pathlib import Path
import json,math,sys
import numpy as np
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
LB=4.4482216152605

def data(rev):return json.loads((PR/f'revisions/{rev}/output/model_data.json').read_text())
def calc(d,pull=5,mu=.4,mass=1.2,theta=18):
 p=d['parameters'];s=np.array([p['hinge_x'],p['hinge_y'],0]);a=math.radians(p['engagement_angle_deg']);rot=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
 swing=lambda q:s+rot@(np.array(q)-s)
 cy=p['roller_base_center_y_mm'];c=swing([0,cy,0]);n=c/np.linalg.norm(c);t=np.array([-n[1],n[0],0]);cp=n*p['pulley_od']/2
 ma=swing(p['spring_moving_eye_base_mm']);fa=np.array(p['spring_fixed_eye_mm']);u=(fa-ma)/np.linalg.norm(fa-ma)
 phi=math.radians(solve(p,theta)['housing_angle_deg']);w=mass*9.80665*np.array([0,-math.cos(phi),math.sin(phi)]);cg=swing([0,cy-12.5,-85])
 mz=lambda r,f:np.cross(r-s,f)[2]
 traction=pull*LB*(395/(2*math.pi))/(p['pulley_od']/2)
 fs=max(-(traction/mu*mz(cp,n)+sgn*traction*mz(cp,t)+mz(cg,w))/mz(ma,u) for sgn in (-1,1))
 zs=p['clamp_centres_z_mm'][:2];rear=s+np.array([0,0,zs[0]]);front=s+np.array([0,0,zs[1]])
 rows=[]
 for sgn in (-1,1):
  normal=-(fs*mz(ma,u)+sgn*traction*mz(cp,t)+mz(cg,w))/mz(cp,n)
  loads=[(cp,normal*n+sgn*traction*t),(ma,fs*u),(cg,w)];force=sum(f for r,f in loads);moment=sum(np.cross(r-rear,f) for r,f in loads);span=front[2]-rear[2]
  rf=np.array([-moment[1]/span,moment[0]/span,-force[2]]);rr=-force-rf
  assert np.linalg.norm(force+rr+rf)<1e-9
  assert np.linalg.norm(moment+np.cross(front-rear,rf))<1e-8
  rows.append(dict(direction=sgn,normal_N=float(normal),traction_N=traction,max_hinge_reaction_N=float(max(np.linalg.norm(rr),np.linalg.norm(rf))),rear_reaction_N=rr.tolist(),front_reaction_N=rf.tolist()))
 spans=[]
 for release in range(9):
  ang=math.radians(a*180/math.pi+release);rr=np.array([[math.cos(ang),-math.sin(ang),0],[math.sin(ang),math.cos(ang),0],[0,0,1]])
  spans.append(float(np.linalg.norm(fa-(s+rr@(np.array(p['spring_moving_eye_base_mm'])-s)))))
 return dict(pull_lbf=pull,mu=mu,mass_kg=mass,crank_deg=theta,required_spring_N=float(fs),spring_span_mm=[min(spans),max(spans)],directions=rows)

def envelope(d):
 p=d['parameters'];s=np.array([p['hinge_x'],p['hinge_y'],0]);a=math.radians(p['engagement_angle_deg']);rot=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
 verts=[]
 for q in d['parts']:
  if q['group'] not in ('follower','adapter','spring'):continue
  v=np.array(q['vertices']);v=(v-s)@rot.T+s if q['spring_moving'] else v;verts.append(v)
 v=np.concatenate(verts);lo=v.min(0);hi=v.max(0)
 return dict(min_mm=lo.tolist(),max_mm=hi.tolist(),xyz_mm=(hi-lo).tolist(),bounding_box_mm3=float(np.prod(hi-lo)))
a=data('rev-l-hybrid');b=data('rev-m-enclosure');out={'status':'Conditional rigid-body screen, not a stress analysis or physical qualification. Assumed friction, mass/CG and unmeasured travel; 5lbf subjective, 10lbf sensitivity only.', 'envelopes':{'L':envelope(a),'M':envelope(b)},'hinge_radial_distance_mm':{k:math.hypot(d['parameters']['hinge_x'],d['parameters']['hinge_y']) for k,d in [('L',a),('M',b)]},'cases':{k:[calc(d,p,mu) for p in (5,10) for mu in (.3,.4,.6)] for k,d in [('L',a),('M',b)]},'sensitivity':{k:[calc(d,p,.4,m,th) for p in (5,10) for m in (.8,1.2,1.5,1.8) for th in (-68,18,48)] for k,d in [('L',a),('M',b)]},'physical_validation':False}
(R/'output/compact_analysis.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ('envelopes','hinge_radial_distance_mm')},indent=2))
for k in ('L','M'):
 c=out['cases'][k][1];print(k,'5lbf mu.4 spring',round(c['required_spring_N'],1),'peak hinge',round(max(x['max_hinge_reaction_N'] for x in c['directions']),1),'span',c['spring_span_mm'])
