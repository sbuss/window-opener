"""Comparative mass, fasteners, load changes and sampled bench service paths."""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
def read(path):
 d=A.openDocument(str(path));out={}
 for o in d.Objects:
  if 'Role' not in o.PropertiesList:continue
  sh=o.Shape.copy()
  if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
  out[o.Label.replace(' ','_')]=dict(shape=sh,moving=o.SpringMoving,role=o.Role)
 A.closeDocument(d.Name);return out
old=read(PR/'revisions/rev-p-value/cad/transom_value_rev_p.FCStd');new=read(R/'cad/transom_machined_rev_q.FCStd')
oldcustom=[n for n in old if n.startswith('Custom_') or n in ('Enclosure_side_-32','Enclosure_side_33.6002','Enclosure_rear','Enclosure_front','Enclosure_nose')]
newcustom=['Machined_body','Machined_cover','Machined_front_drop','Machined_rear_drop','Front_capture_keeper']
def bounds(shapes):
 b=Part.makeCompound(shapes).BoundBox;return dict(x_mm=b.XLength,y_mm=b.YLength,z_mm=b.ZLength)
removed=json.loads((R/'output/build_report.json').read_text())['removed_parts']
def cx(sh):return sum(s.Volume*s.CenterOfMass.x for s in sh.Solids)/sh.Volume
def density(n):return .0027 if n in oldcustom+newcustom or n.startswith(('Spacer_88_','Bearing_riser_')) or (n.startswith('Extension_anchor_') and n.endswith('_spacer')) else .00785
rm=[n for n in old if old[n]['moving']];add=[n for n in new if new[n]['moving']]
# These changes retain the1.2kg baseline assumption; no weighing is invented.
dm=sum(new[n]['shape'].Volume*density(n) for n in add)-sum(old[n]['shape'].Volume*density(n) for n in rm)
dmoment=(sum(new[n]['shape'].Volume*density(n)*(18-cx(new[n]['shape'])) for n in add)-sum(old[n]['shape'].Volume*density(n)*(18-cx(old[n]['shape'])) for n in rm))/1000*9.80665
newtarget=P['target_preload_total_Nmm']+dmoment
out=dict(native_sha256=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),scope='Nominal CAD comparison and conditional gravity screen, not measured mass, FEA, supplier quote or physical service proof.',old_custom_pieces=len(oldcustom),new_custom_pieces=6,old_custom_mass_g=sum(old[n]['shape'].Volume*.0027 for n in oldcustom),new_custom_mass_g=sum(new[n]['shape'].Volume*.0027 for n in newcustom),old_custom_bounds=bounds([old[n]['shape'] for n in oldcustom]),new_custom_bounds=bounds([new[n]['shape'] for n in newcustom]),baseline_moving_mass_assumed_kg=1.2,estimated_moving_mass_change_g=dm,estimated_new_moving_mass_kg=1.2+dm/1000,gravity_moment_change_Nmm=dmoment,conditional_spring_torque_Nmm=newtarget,conditional_spring_force_each_N=newtarget/(2*abs((P['spring_moving_xy_mm'][0]-18)*(P['spring_fixed_xy_mm'][1]-P['spring_moving_xy_mm'][1])-(P['spring_moving_xy_mm'][1]+54)*(P['spring_fixed_xy_mm'][0]-P['spring_moving_xy_mm'][0]))/math.dist(P['spring_fixed_xy_mm'],P['spring_moving_xy_mm'])),physical_validation=False,delivered_price_usd=None,axle_mass_g=new['Stock_6mm_D_shaft']['shape'].Volume*.0078,custom_mass_scope='new_custom_mass_g covers five6061pieces;axle_mass_g separately records sixth17-4part')
prior=read(R/'reference/q4.FCStd')
prior_body=prior['Machined_body']['shape'];current_body=new['Machined_body']['shape']
out['q4_to_q8']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q4.FCStd').read_bytes()).hexdigest(),prior_body_mass_g=prior_body.Volume*.0027,new_body_mass_g=current_body.Volume*.0027,body_mass_removed_g=(prior_body.Volume-current_body.Volume)*.0027,nominal_housing_length_before_mm=215.5,nominal_housing_length_after_mm=192.5,nominal_width_mm=71,shaft_length_before_mm=80,shaft_length_after_mm=60,pivot_shoulder_before_mm=20,pivot_shoulder_after_mm=10,component_groups_before=len(prior),component_groups_after=len(new),custom_mass_removed_g=sum(prior[n]['shape'].Volume*.0027 for n in newcustom if n in prior)-sum(new[n]['shape'].Volume*.0027 for n in newcustom),scope='Geometric comparison; cantilever axle loads are higher and require physical qualification.')
prior8=read(R/'reference/q8.FCStd')
out['q8_to_current']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q8.FCStd').read_bytes()).hexdigest(),
 aluminum_mass_before_g=sum(prior8[n]['shape'].Volume*.0027 for n in ('Machined_body','Machined_cover','Machined_fixed_bridge','Front_capture_keeper')),
 aluminum_mass_after_g=out['new_custom_mass_g'],component_groups_before=len(prior8),component_groups_after=len(new),
 fixed_mount_mass_before_g=prior8['Machined_fixed_bridge']['shape'].Volume*.0027,
 fixed_mount_mass_after_g=sum(new[n]['shape'].Volume*.0027 for n in ('Machined_front_drop','Machined_rear_drop')),
 rear_clamp_before_z_mm=-175,rear_clamp_after_z_mm=-155,
 continuous_bridge_removed=True,custom_piece_count_before=5,custom_piece_count_after=6,
 front_drop_bounds=bounds([new['Machined_front_drop']['shape']]),rear_drop_bounds=bounds([new['Machined_rear_drop']['shape']]),
 body_unchanged_volume_error_mm3=abs(prior8['Machined_body']['shape'].Volume-new['Machined_body']['shape'].Volume),
 cover_unchanged_volume_error_mm3=abs(prior8['Machined_cover']['shape'].Volume-new['Machined_cover']['shape'].Volume))
prior9=read(R/'reference/q9.FCStd')
fixed_names=('Machined_front_drop','Machined_rear_drop','Front_capture_keeper')
out['q9_to_q10']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q9.FCStd').read_bytes()).hexdigest(),
 fixed_mount_mass_before_g=sum(prior9[n]['shape'].Volume*.0027 for n in fixed_names),
 fixed_mount_mass_after_g=sum(new[n]['shape'].Volume*.0027 for n in fixed_names),
 component_groups_before=len(prior9),component_groups_after=len(new),new_fastener_SKUs=0,deleted_fastener_SKUs=['2800-0004-0016'],added_nuts=2,
 changes='Front:plain upper jaw and load-bearing lowerjaw,2M4nuts;rear:plain web and small foot,no ribs. All spring/pivot datums retained.')
prior10=read(R/'reference/q10.FCStd')
prior11=read(R/'reference/q11.FCStd')
out['q11_to_q12']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q11.FCStd').read_bytes()).hexdigest(),aluminum_before_g=sum(prior11[n]['shape'].Volume*.0027 for n in newcustom),aluminum_after_g=out['new_custom_mass_g'],component_groups_before=len(prior11),component_groups_after=len(new),removed_spring_hardware=16,added_spring_hardware=0)
prior12=read(R/'reference/q12.FCStd')
out['q12_to_q13']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q12.FCStd').read_bytes()).hexdigest(),aluminum_before_g=sum(prior12[n]['shape'].Volume*.0027 for n in newcustom),aluminum_after_g=out['new_custom_mass_g'],component_groups_before=len(prior12),component_groups_after=len(new),old_lip_thickness_mm=1,new_lip_thickness_mm=2,added_hardware=0)
prior13=read(R/'reference/q13.FCStd')
out['q13_to_q14']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q13.FCStd').read_bytes()).hexdigest(),aluminum_before_g=sum(prior13[n]['shape'].Volume*.0027 for n in newcustom),aluminum_after_g=out['new_custom_mass_g'],component_groups_before=len(prior13),component_groups_after=len(new),added_hardware=0,reinforced_parts=['Q03_front_drop','Q06_rear_drop'])
prior14=read(R/'reference/q14.FCStd')
out['q14_to_q15']=dict(prior_native_sha256=hashlib.sha256((R/'reference/q14.FCStd').read_bytes()).hexdigest(),aluminum_before_g=sum(prior14[n]['shape'].Volume*.0027 for n in newcustom),aluminum_after_g=out['new_custom_mass_g'],cover_added_g=(new['Machined_cover']['shape'].Volume-prior14['Machined_cover']['shape'].Volume)*.0027,other_component_volume_errors_mm3={n:abs(new[n]['shape'].Volume-prior14[n]['shape'].Volume) for n in new if n not in ('Machined_cover','Machined_front_drop','Machined_rear_drop')})
assert max(out['q14_to_q15']['other_component_volume_errors_mm3'].values())<.002
span=math.dist(P['spring_fixed_xy_mm'],P['spring_moving_xy_mm'])
from spring_geometry import SEAT
working=span-2*SEAT+P['spring_outer_diameter_mm']
out['selected_spring']=dict(sku=P['spring_sku'],nominal_overall_length_mm=working,published_force_at_nominal_length_N=P['spring_initial_tension_N']+P['spring_rate_N_per_mm']*(working-P['spring_free_overall_length_mm']),catalog_coplanar_hooks=True)
# Once the body is supported on a bench and disconnected from fixed bridge/springs,
# verify a straight upward lift after removing the four lid screws.
coll=[];cover=new['Machined_cover']['shape']
for lift in (0,1,2,5,10,20,30,60):
 sh=cover.copy();sh.translate(V(0,lift,0))
 for n,q in new.items():
  if not q['moving'] or n.startswith(('Machined_cover','Q_cover_M4_')):continue
  if not sh.BoundBox.intersect(q['shape'].BoundBox):continue
  vol=sh.common(q['shape']).Volume
  if vol>.05:coll.append(dict(lift_mm=lift,part=n,volume_mm3=vol))
out['bench_cover_lift']=dict(samples_mm=[0,1,2,5,10,20,30,60],collisions=coll,pass_sampled=not coll,condition='Support and detach moving module first; remove springs and pivot retention hardware, then cover screws. Not an in-situ lid extraction claim.')
print('Cover lift',coll,flush=True)
# Head withdrawal from the nominal engaged assembly; its own loose retention removed.
pincoll=[]
for z in (-166,-54):
 pin=new['Internal_pivot_pin_'+str(z)]['shape']
 for distance in (0,2,5,10,16,17):
  sh=pin.copy();sh.translate(V(0,0,distance))
  for n in ('Machined_body','Machined_cover','Machined_front_drop','Machined_rear_drop'):
   if not sh.BoundBox.intersect(new[n]['shape'].BoundBox):continue
   v=sh.common(new[n]['shape']).Volume
   if v>.05:pincoll.append(dict(pin=z,withdraw_mm=distance,part=n,volume_mm3=v))
out['pivot_withdrawal']=dict(samples_mm=[0,2,5,10,16,17],collisions=pincoll,pass_sampled=not pincoll,condition='Power off; support module and unload springs. Unscrew short shoulder pins toward wheel, then withdraw 17 mm (16 mm frees the tip) and lift away. Thread bores modeled at major diameter; checks three machined parts only.')
print('Pins',pincoll,flush=True)
(R/'output/comparison_metrics.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('bench_cover_lift','pivot_withdrawal')},indent=2))
assert not(coll or pincoll),'Service interference remains'
