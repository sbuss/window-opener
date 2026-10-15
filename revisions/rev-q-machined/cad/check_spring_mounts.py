"""Q11 fork continuity, stock pin seating and conditional load-path arithmetic."""
from pathlib import Path
import json,math,hashlib,sys
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
assert not any(n.startswith('Extension_anchor_') for n in q)
checks=[]
for ident,station,off,part in zip((-166,-54),P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm'],('Machined_rear_drop','Machined_front_drop')):
 E=station+off
 for j,(xy,parent) in enumerate(((P['spring_fixed_xy_mm'],part),(P['spring_moving_xy_mm'],'Machined_body'))):
  x,y=xy
  for zz in (E-4.8,E+1.8):
   ring=Part.makeCylinder(4.5,3,V(x,y,zz)).cut(Part.makeCylinder(2.26,3,V(x,y,zz)))
   vol=q[parent].common(ring).Volume
   assert abs(vol-ring.Volume)<.002,(parent,j,zz,vol,ring.Volume)
  pin=q[f'Clevis_anchor_{ident}_{j}_pin'];nut=q[f'Clevis_anchor_{ident}_{j}_locknut']
  assert abs(pin.BoundBox.ZMax-(E+11.2))<.002
  assert abs(nut.BoundBox.ZMin-(E+5.0))<.002
  assert abs(pin.BoundBox.ZMax-nut.BoundBox.ZMax-3)<.002
  checks.append(dict(station=station,end=j,parent=parent,eye_z_mm=E,two_supported_pin_sections=True,eye_to_washer_nominal_clearance_mm=.4,pin_capture_free_play_mm=.2,tip_beyond_locknut_mm=3))
# Nominal main web no longer extends to the previous fixed spring anchor.
for part,station in [('Machined_rear_drop',-151.5),('Machined_front_drop',-54)]:
 probe=Part.makeCylinder(1,3.175,V(-29,-47,station))
 assert q[part].common(probe).Volume<.002
# Conservative eye/washer incoming acceptance bands;capture nut does not preload ears.
eye_free=(3.55-2*.9-1.3,3.65-2*.7-1.1)
assert eye_free[0]>.44
pin_tip_min=15.7-9.75-.30-3.2
assert pin_tip_min>2.4
# Both supports now share the load:midspan simple-pin bound compared with old offset moment.
S=(18,-54);B=P['spring_moving_xy_mm'];Axy=P['spring_fixed_xy_mm'];lever=abs((B[0]-S[0])*(Axy[1]-B[1])-(B[1]-S[1])*(Axy[0]-B[0]))/math.dist(Axy,B)
M=json.loads((R/'output/comparison_metrics.json').read_text());F=M['conditional_spring_force_each_N'];oldF=20.119548679641596
old_moment=oldF*19.675;new_pin_moment=F*9.6/4
lengths=[];levers=[]
for t in range(-2,9):
 c=math.cos(math.radians(t));s=math.sin(math.radians(t));b=(18+c*(B[0]-18)-s*(B[1]+54),-54+s*(B[0]-18)+c*(B[1]+54))
 L=math.dist(Axy,b);lengths.append(L);levers.append(abs((b[0]-18)*(Axy[1]-b[1])-(b[1]+54)*(Axy[0]-b[0]))/L)
assert min(lengths)>48 and max(lengths)<80
# One-cheek load screen at the candidate's published maximum78.45N.
# Assume20mm root arm,2degree out-of-plane pull andK2;not a whole-mount rating.
Fscreen=78.45;maxfx=max(abs((Axy[0]-(18+math.cos(math.radians(t))*(B[0]-18)-math.sin(math.radians(t))*(B[1]+54)))/lengths[t+2])*Fscreen for t in range(-2,9))
axial=Fscreen/(3*(12-4.5));strong=maxfx*20/(3*12**2/6);weak=Fscreen*math.sin(math.radians(2))*20/(12*3**2/6)
stress=2*(axial+strong+weak)
out=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_geometry=True,physical_validation=False,forks=checks,
 eye_side_freedom_band_mm=eye_free,minimum_pin_tip_beyond_nut_mm=pin_tip_min,removed_cantilever_spacers=True,
 spring_length_range_mm=[min(lengths),max(lengths)],spring_lever_range_mm=[min(levers),max(levers)],nominal_spring_force_each_N=F,
 old_fixed_tab_out_of_plane_moment_Nmm=old_moment,new_simple_pin_bending_bound_Nmm=new_pin_moment,
 fixed_foot_moment_from_axial_offset_Nmm=dict(front=F*4.5,rear=F*11.5),
 spring_plane_shift_sensitivity_mm=.6,one_cheek_gross_screen=dict(load_N=Fscreen,root_arm_mm=20,out_of_plane_deg=2,K_assumed=2,axial_MPa=axial,strong_bending_MPa=strong,weak_bending_MPa=weak,combined_K2_MPa=stress,scope="Conservative gross section screen;omits root fillets,bolt preload,3D body stress,fatigue and material certification. No assembly strength rating."),
 scope='Solid support and ideal moment arithmetic only. Old-tab moment is not an old bolt deflection calculation:its spacers also carry load. New pin bound is a simple beam,not fatigue or complete-frame FEA. Stock clamp still carries roll/axial reactions;actual grip,preload,wear,free motion and hot qualification remain physical acceptance.')
(R/'output/spring_mount_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
