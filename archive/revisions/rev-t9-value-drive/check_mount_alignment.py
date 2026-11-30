"""Independent current-native nominal mount-seat and coaxial alignment audit."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_hybrid_rev_t9.FCStd'
p=solve(P,P['nominal_crank_angle_deg']);a=A.Vector(*p['A']);rot=A.Rotation(A.Vector(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(native));parts={}
for ob in d.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 parts[ob.Label.replace(' ','_')]=sh
F=P['floor_inside_y_mm'];seats=[]
for stack in P['drive_mount_stacks']:
 sh=parts[stack['part']];xx=stack['x'];zz=stack['z'];expected=F+stack['spacer_mm'];faces=[]
 for face in sh.Faces:
  b=face.BoundBox
  if type(face.Surface).__name__=='Plane' and b.YLength<1e-5 and abs(b.YMin-expected)<1e-4 and b.XMin<xx<b.XMax and b.ZMin<zz<b.ZMax:faces.append(face)
 assert faces,(stack,'No purchased foot face at spacer top')
 point=A.Vector(xx+2.7,F-.1,zz)
 assert parts['S_metal_base'].isInside(point,1e-6,False),'Missing floor below spacer'
 spacer=parts['T_'+('motor' if stack['part']=='Motor_clamp_37' else 'bearing')+'_spacer_'+str(xx)]
 assert abs(spacer.BoundBox.YMin-F)<1e-5 and abs(spacer.BoundBox.YMax-expected)<1e-5
 seats.append(dict(part=stack['part'],x_mm=xx,z_mm=zz,foot_y_mm=faces[0].BoundBox.YMin,spacer_top_y_mm=expected,seat_gap_mm=faces[0].BoundBox.YMin-expected))
axes=[]
for name in ['PM37_output_shaft','Stock_bearing_cartridge']:
 found=[]
 for face in parts[name].Faces:
  sf=face.Surface
  if type(sf).__name__=='Cylinder' and abs(sf.Radius-3)<1e-4 and abs(sf.Axis.z)>.999999 and abs(sf.Center.x)<1e-4 and abs(sf.Center.y-P['roller_center_y_mm'])<1e-4:found.append(sf)
 assert found,name
 sf=found[0];axes.append(dict(part=name,x_mm=sf.Center.x,y_mm=sf.Center.y,axis=list(sf.Axis)))
offset=math.hypot(axes[0]['x_mm']-axes[1]['x_mm'],axes[0]['y_mm']-axes[1]['y_mm']);assert offset<1e-4
alignment_dot=abs(sum(x*y for x,y in zip(axes[0]['axis'],axes[1]['axis'])));assert alignment_dot>1-1e-10
assert P['bearing_floor_pad_height_mm']==3 and P['coupling_axle_insertion_mm']==11
M=json.loads((R/'machining/manifest.json').read_text());assert M['parts'][0]['bend']['count']==5 and len(M['parts'][0].get('countersinks',[]))==4
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,stock_mount_seats=seats,shaft_axes=axes,nominal_axis_offset_mm=offset,axis_alignment_abs_dot=alignment_dot,nominal_shaft_height_above_floor_mm=P['roller_center_y_mm']-F,bearing_height_stack_mm=[24,3],motor_height_stack_mm=[24,10,-7],bearing_axis_depends_on_sheet_bend_angle=False,manufactured_alignment_verified=False,physical_validation=False,receipt_check='Purchased height tolerances unpublished;dry-fit loose coupling without shaft side force,adjust mount position or metal shim if required. Recheck screw engagement if shimmed.',scope='Nominal manufacturer native geometry plus explicit metal seating witnesses. Not supplier tolerance/flatness or installed grip proof.')
(R/'output/mount_alignment_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
