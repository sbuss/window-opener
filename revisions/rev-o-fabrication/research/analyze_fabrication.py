from pathlib import Path
import json,math
import numpy as np
R=Path(__file__).resolve().parents[1]
def load(name):return json.loads((R.parent/name/'output/model_data.json').read_text())
a=load('rev-n-integrated');b=load('rev-o-fabrication');p=b['parameters'];S=np.array([p['hinge_x'],p['hinge_y'],0.]);cp=np.array([0,-p['pulley_od']/2,0.]);cg=np.array([0,p['roller_base_center_y_mm']-12.5,-85]);g=9.80665
# Same assumed drivetrain CG as prior studies. Fixed roof/clamps do not load moving spring.
def calc(pull,mu,mass):
 ft=pull*4.4482216152605*(395/math.pi)/p['pulley_od'];nreq=ft/mu
 moments=[]
 for sign in (-1,1):moments.append(float(np.cross(cp-S,[sign*ft,-nreq,0])[2]+np.cross(cg-S,[0,-mass*g,0])[2]))
 torque=max(moments);preload=p['torsion_preload_total_Nmm']
 normal=[(preload-float(np.cross(cp-S,[sgn*ft,0,0])[2])-mass*g*S[0])/S[0] for sgn in (-1,1)]
 reactions=[]
 rear=S+np.array([0,0,p['hinge_stations_z_mm'][0]]);front=S+np.array([0,0,p['hinge_stations_z_mm'][1]])
 for sign,nn in zip((-1,1),normal):
  contact=np.array([sign*ft,-nn,0.]);weight=np.array([0.,-mass*g,0.]);force=contact+weight
  moment=np.cross(cp-rear,contact)+np.cross(cg-rear,weight)+np.array([0.,0.,-preload])
  span=front[2]-rear[2];rf=np.array([-moment[1]/span,moment[0]/span,0.]);rr=-force-rf
  assert np.linalg.norm(moment+np.cross(front-rear,rf))<1e-8
  reactions.append(dict(direction=sign,rear_N=rr.tolist(),front_N=rf.tolist(),peak_N=float(max(np.linalg.norm(rr),np.linalg.norm(rf)))))
 return dict(hinge_reactions=reactions,required_clamp_torsional_resistance_Nm=ft*p['pulley_od']/2000,pull_lbf=pull,mu=mu,moving_mass_kg=mass,traction_N=ft,required_normal_N=nreq,required_total_spring_Nmm=torque,each_of_two_springs_Nmm=torque/2,normal_N_at_selected_preload=normal,nominal_preload_sufficient=bool(min(normal)*mu>=ft))
def envelope(d):
 vs=np.concatenate([np.array(q['vertices']) for q in d['parts'] if q['group'] in ('follower','adapter','spring')]);lo=vs.min(0);hi=vs.max(0)
 return dict(min_mm=lo.tolist(),max_mm=hi.tolist(),xyz_mm=(hi-lo).tolist(),box_volume_mm3=float(np.prod(hi-lo)))
aenv=envM=envelope(a);benv=envelope(b)
release=[]
for deg in range(9):
 t=math.radians(deg);xy=np.array([0,p['roller_base_center_y_mm']])-S[:2];rot=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]])
 c=S[:2]+rot@xy;gap=float(np.linalg.norm(c)-p['pulley_od']/2-25.4);release.append(dict(degrees=deg,tire_gap_mm=gap,spring_torque_target_Nmm=p['torsion_preload_total_Nmm']+p['torsion_rate_total_Nmm_per_degree']*deg))
out=dict(status='First-principles rigid-body screen, not FEA or catalog spring approval. Assumes vertical gravity; actual housing angle changes its contribution.',envelopes={'N':aenv,'O':benv},nominal_case=calc(5,.4,1.2),sensitivity=[calc(f,mu,m) for f in (5,10) for mu in (.3,.4,.6) for m in (.8,1.2,1.5)],release=release,notes=['Only about2mm tire separation at8deg; check runout/hand operation.','Selected Lee LTR078N01S, two RH springs; 70deg nominal preload with adjustment to compensate free-angle tolerance.','Each spring catalog1101.6Nmm at90deg; combined rate24.48Nmm/deg. Bench set preload; spring/traction tolerances matter.','At reduced friction or higher pull,1713.6Nmm preload can be insufficient.'],physical_validation=False)
(R/'output/load_screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ('envelopes','nominal_case')},indent=2))
