"""Check nominal seats/heads separately from intentional-contact exemptions."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_hybrid_rev_t8.FCStd'
po=solve(P,P['nominal_crank_angle_deg']);v=A.Vector(*po['A']);rt=A.Rotation(A.Vector(1,0,0),po['housing_angle_deg']);nom=A.Placement(v-rt.multVec(v),rt)
d=A.openDocument(str(native));parts={}
for ob in d.Objects:
 if 'Role' not in ob.PropertiesList:continue
 s=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 parts[ob.Label.replace(' ','_')]=s
F=P['floor_inside_y_mm'];t=P['base_thickness_mm'];CY=P['roller_center_y_mm'];rows=[]
def check_washer(name,bearing,back,head,face,out,thickness):
 sh=parts[name];other=parts[bearing];screw=parts[head];ax=A.Vector(*out);back=A.Vector(*back);face=A.Vector(*face)
 planar=[]
 for f in sh.Faces:
  if type(f.Surface).__name__=='Plane':planar.append(f)
 assert len(planar)==1,name
 foot=planar[0];delta=abs((foot.CenterOfMass-back).dot(ax));assert delta<1e-5,(name,'Back not on support',delta)
 assert abs((face-back).dot(ax)-thickness)<1e-5
 support_overlap=sh.common(other).Volume;head_overlap=sh.common(screw).Volume
 assert support_overlap<.001,(name,'Support interference',support_overlap)
 assert head_overlap<.001,(name,'Head interference',head_overlap)
 # Head face exists at the expected outer cup plane;nominal rim contact only.
 faces=[f for f in screw.Faces if type(f.Surface).__name__=='Plane' and abs((f.CenterOfMass-face).dot(ax))<1e-5 and f.Area>10]
 assert faces,(head,'No head face at outer cup plane')
 rows.append(dict(washer=name,bearing=bearing,screw=head,back_y_mm=back.y,head_face_y_mm=face.y,washer_back_gap_mm=delta,support_overlap_mm3=support_overlap,head_overlap_mm3=head_overlap,contact_area_certified=False))
dy=P['measured_geometry_changes']['drive_raise_y_mm'];fy=P['measured_geometry_changes']['front_lower_jaw_shift_y_mm'];dz=P['measured_geometry_changes']['front_shift_z_mm']
for xx in [-22,22]:check_washer('Front_capture_finish_washer_'+str(xx),'Front_capture_plate',(xx,-33.175+fy,-36+dz),'Front_capture_M4_'+str(xx),(xx,-35.675+fy,-36+dz),(0,-1,0),2.5)
for xx,zz in P['cover_fasteners_xz_mm']:check_washer('T_top_finish_washer_'+str(zz),'T_top_upper_sleeve_'+str(zz),(xx,-54.2502+dy,zz),'T_top_screw_'+str(zz),(xx,-51.7502+dy,zz),(0,1,0),2.5)
x,z=P['drawbolt_xz_mm'];check_washer('Front_slot_top_washer','Front_capture_plate',(x,-30+fy,z),'Front_drawbolt',(x,-27+fy,z),(0,1,0),3)
cs=[]
for stack in P['drive_mount_stacks']:
 label='motor' if stack['part']=='Motor_clamp_32' else 'bearing';name='T_'+label+'_screw_'+str(stack['x']);sh=parts[name];base=parts['S_metal_base'];vv=sh.common(base).Volume;assert vv<.001,(name,'Countersink interference',vv)
 bb=sh.BoundBox;recess=bb.YMin-(F-t);insertion=bb.YMax-(F+stack['spacer_mm'])
 assert abs(recess-P['drive_head_recess_mm'])<1e-5 and abs(insertion-stack['thread_insertion_mm'])<1e-5
 cs.append(dict(screw=name,head_recess_mm=recess,nominal_thread_insertion_mm=insertion,base_overlap_mm3=vv,minimum_remaining_web_mm=t-P['drive_countersink_depth_mm']-.381))
assert len(rows)==5 and len(cs)==4
M=json.loads((R/'machining/manifest.json').read_text());assert M['parts'][0]['quote_geometry']=='minor_holes_only'
assert P['drive_countersink_depth_mm']+.381<.6*t
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,finishing_washer_seats=rows,drive_countersinks=cs,head_style='All13 added metric screws DIN7991 socket flat head;factory wheel/clamp screws unchanged',nominal_spring_screw_tip_y_mm=parts['Front_drawbolt'].BoundBox.YMin,spring_screw_projection_below_locknut_mm=parts['Spring_adjust_locknut'].BoundBox.YMin-parts['Front_drawbolt'].BoundBox.YMin,top_joint_metal_sleeves_mm=[5],printed_lap_nominal_float_mm=1.3,base_right_outside_x_mm=37.5,guard_right_inside_x_mm=38.5,nominal_base_guard_gap_mm=1.,guard_gap_budget_remaining_mm=1.-.381-.3,physical_validation=False,limitations=['Washer CAD imported from supplier;advertised90degree compatibility is not a certified contact-area/preload rating.','Supplier washer CAD cup angles differ from its90degree textual seat description;nominal rim seating/interference only checked. Verify actual selected DIN7991 head seating on receipt.','Supplier depth/minor-hole configuration and real fastener tolerances need preview/receipt checks.','No tapered seat in ASA or slotted spring plate;metal finish rims remain raised.'])
assert report['spring_screw_projection_below_locknut_mm']>=3.5
(R/'output/countersunk_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
