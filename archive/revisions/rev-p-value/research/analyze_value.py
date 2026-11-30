"""Reproducible statics, tolerance and cost changes; does not invent a spring curve."""
from pathlib import Path
import json,math
import numpy as np
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
p=json.loads((R/'cad/parameters.json').read_text());S=np.array([18.,-54.,0.]);fix=np.array([-26.,-47.,0.]);mov=np.array([-26.,-102.,0.]);target=p['target_preload_total_Nmm'];g=9.80665

def geom(y,deg):
 t=math.radians(deg);rot=np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]])
 m=S+rot@(np.array([-26.,y,0])-S);d=fix-m;L=float(np.linalg.norm(d));u=d/L;arm=-float(np.cross(m-S,u)[2]);return m,u,L,arm
nominal=geom(-102,0);force=target/(2*nominal[3]);kmax=8*g/32
travel=[]
for yy in [-107,-102,-95]:
 for deg in [0,4,8,8.83]:
  m,u,L,arm=geom(yy,deg);travel.append(dict(anchor_y_mm=yy,release_deg=deg,length_mm=L,moment_arm_mm=arm))
assert min(q['length_mm'] for q in travel)>=48 and max(q['length_mm'] for q in travel)<80
# For a calibrated spring, a nonnegative initial tension + linear curve ending below78.45N gives k<=2.4517N/mm.
# This is a bounding calculation, not a published spring rate.
release_max_force=force+kmax*max(geom(y,8.83)[2]-geom(y,0)[2] for y in [-107,-102,-95])
cp=np.array([0.,-p['pulley_od']/2,0.]);cg=np.array([0.,p['roller_base_center_y_mm']-12.5,-85.]);cases=[]
for pull in [5,10]:
 for mu in [.3,.4,.6]:
  for mass in [.8,1.2,1.5]:
   ft=pull*4.4482216152605*(395/math.pi)/p['pulley_od'];normal=[];reactions=[]
   for sign in [-1,1]:
    n=(target-float(np.cross(cp-S,[sign*ft,0,0])[2])-mass*g*S[0])/S[0];normal.append(n)
    forces=[(cp,np.array([sign*ft,-n,0.])),(cg,np.array([0.,-mass*g,0.]))]
    for z,off in zip(p['hinge_stations_z_mm'],p['spring_eye_plane_offsets_mm']):
     point=mov+np.array([0,0,z+off]);forces.append((point,nominal[1]*force))
    rear=S+np.array([0,0,-166]);front=S+np.array([0,0,-54]);moment=sum((np.cross(pt-rear,f) for pt,f in forces),np.zeros(3));total=sum((f for pt,f in forces),np.zeros(3));rf=np.array([-moment[1]/112,moment[0]/112,0.]);rr=-total-rf
    assert np.linalg.norm(moment+np.cross(front-rear,rf))<1e-7
    reactions.append(dict(direction=sign,rear_N=rr.tolist(),front_N=rf.tolist(),peak_N=float(max(np.linalg.norm(rr),np.linalg.norm(rf)))))
   cases.append(dict(pull_lbf=pull,mu=mu,moving_mass_kg=mass,traction_N=ft,normal_N=normal,traction_sufficient=bool(min(normal)*mu>=ft),hinge_reactions=reactions))
# Conservative pin stress ignores spacer support and takes all load at threaded root.
root_d=3.14;worst_pin_lever=19.675;stress=32*release_max_force*worst_pin_lever/(math.pi*root_d**3)
# Actual spring current nominal upper bound at full extension is NOT used to claim commissioning.
result=dict(scope='Rigid-body statics and conservative local stress screens. Not FEA, clamp proof or spring certification.',nominal_spring_force_each_N=force,nominal_eye_length_mm=55,nominal_total_torque_Nmm=target,calibration_water_litres_approx=force/g,maximum_release_force_each_N_bound=release_max_force,rate_upper_bound_N_per_mm=kmax,rate_published=False,travel=travel,nominal_case=next(c for c in cases if c['pull_lbf']==5 and c['mu']==.4 and c['moving_mass_kg']==1.2),sensitivity=cases,pin_root_bending_MPa=stress,pin_material_proof_stress_MPa=830,pin_static_proof_factor=830/stress,pin_assumptions='M4 class10.9 steel minimum;3.14mm minor diameter,19.675mm cantilever, ignores sleeve support. Not fatigue qualification.',fixed_anchor_weak_axis_bending_MPa=release_max_force*worst_pin_lever/(10*3.175**2/6),pivot_axial_endplay_mm=20-(1+6+3.175+1+8+.5),physical_validation=False)
assert result['pin_static_proof_factor']>2
(R/'output/load_screen.json').write_text(json.dumps(result,indent=2)+'\n')
# Exact purchases already priced in study. Unpriced hardware/plate/shipping deltas explicitly excluded.
changes=[('8mm pivot spacers:2packs to1',6.98,3.49),('2mm pivot spacers:2packs to1',4.58,2.29),('Spring mandrel sleeves:delete2packs',6.98,0),('18mm anchor sleeves:delete1pack',2.84,0),('Springs:two torsion to two extension',27.60,10.98),('New6/11/5mm eye-pin spacer packs',0,1.99+2.34+1.94),('PCB mounts:assortment to2smallkits',16.95,3.00)]
cost=dict(known_purchase_changes=[dict(item=a,old_usd=b,new_usd=c,saving_usd=round(b-c,2)) for a,b,c in changes],known_subtotal_reduction_usd=round(sum(b-c for a,b,c in changes),2),net_delivered_saving_usd=None,excluded='Shorter shoulder-screw price delta, revised screw/nut/washer packs, cut quote, tax and freight. No net saving or total price claimed without these.',cutting_policy='Retain flat panels: no assumed saving from bending and no bending minimum/tooling charge.',date='2026-10-14')
(R/'output/cost_changes.json').write_text(json.dumps(cost,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['nominal_spring_force_each_N','maximum_release_force_each_N_bound','pin_static_proof_factor','nominal_case']},indent=2));print(cost)
