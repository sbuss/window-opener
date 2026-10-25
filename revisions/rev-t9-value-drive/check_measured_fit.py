"""Independent measured-site fit and retained interface checks in native T7."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());S=json.loads((ROOT/P['site_measurement_source']).read_text());M=json.loads((R/'machining/manifest.json').read_text());native=R/M['native_file']
pose=solve(P,P['nominal_crank_angle_deg']);a=A.Vector(*pose['A']);rt=A.Rotation(A.Vector(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
doc=A.openDocument(str(native));parts={}
for o in doc.Objects:
 if 'Role' not in o.PropertiesList:continue
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 parts[o.Label.replace(' ','_')]=sh
checks={}
near=lambda a,b:abs(a-b)<1e-5
checks['pulley_126_OD']=near(parts['Existing_pulley'].BoundBox.XLength,126)
checks['pulley_23p62_width']=near(parts['Existing_pulley'].BoundBox.ZLength,23.62)
checks['tube_27_OD']=near(parts['Operator_tube'].BoundBox.XLength,27)
checks['yoke_16p51_width']=near(parts['Existing_cover_flange_-1'].BoundBox.XLength,16.51)
checks['yoke_lower_face_position']=near(parts['Existing_cover_flange_-1'].BoundBox.YMin,-31.33)
flatfaces=[f for f in parts['Existing_cover_flange_-1'].Faces if f.BoundBox.YLength<1e-6 and f.Area>10 and near(f.BoundBox.YMin,-26.85)]
checks['yoke_inner_face_26p85']=bool(flatfaces)
jaw=parts['Front_capture_plate'];keeper=parts['Front_capture_keeper'];collar=parts['Existing_worm_head_casting']
checks['lower_jaw_seated']=near(jaw.BoundBox.YMax,-31.33)
checks['upper_jaw_seated']=near(keeper.BoundBox.YMin,-26.85)
clearance=keeper.distToShape(collar)[0];checks['collar_to_keeper_clearance']=clearance>2.16
checks['lower_jaw_clear_of_collar']=jaw.common(collar).Volume<1e-5
projection=[]
for xx in (-22,22):
 screw=parts['Front_capture_M4_'+str(xx)];nut=parts['Front_capture_nut_'+str(xx)];projection.append(screw.BoundBox.YMax-nut.BoundBox.YMax)
checks['front_screw_full_nut_projection']=min(projection)>3.46
checks['front_jaw_44mm_bolt_pattern']=near(P['keeper_bolt_x_mm'],22)
checks['roller_center_corrected']=near(P['roller_center_y_mm'],-88.05)
checks['tire_contact_compression']=near(P['pulley_od']/2+25.4+P['roller_center_y_mm'],.35)
checks['rear_station_in_clear_tube']=(-P['rear_clamp_station_z_mm'])-101.81>40
checks['rear_hanger_seats_tube']=near(parts['Rear_bent_hanger'].BoundBox.YMax,-13.5)
# Crown touches measured bare tube;nut seats lie on underside of rear contact pad.
contact=parts['Rear_U_bolt'].distToShape(parts['Operator_tube'])[0];checks['stock_U_bolt_tube_contact']=contact<.001
checks['no_legacy_cap_obstacle']='Tube_cap' not in parts
# Actual relocated slot witnesses:clear bore at new center and metal restored
# at the superseded front end of the previous slot.
base=parts['S_metal_base'];x,z=P['drawbolt_xz_mm'];y=P['spring_ledge_under_y_mm']+P['base_thickness_mm']/2
checks['new_spring_slot_open']=not base.isInside(A.Vector(x,y,z),1e-6,False)
checks['old_spring_slot_end_closed']=base.isInside(A.Vector(x,y,-49.5),1e-6,False)
# Both cover halves now close the unused old opening,with normal lateral seam.
roof_y=-55+P['measured_geometry_changes']['drive_raise_y_mm']
checks['old_roof_opening_closed']=parts['S_printed_left_half'].isInside(A.Vector(-21,roof_y,-49.5),1e-6,False) and parts['S_printed_right_half'].isInside(A.Vector(-15,roof_y,-49.5),1e-6,False)
checks['new_roof_slot_clear']=all(not parts[n].isInside(A.Vector(x,roof_y,z),1e-6,False) for n in ('S_printed_left_half','S_printed_right_half'))
# Independently fold the rear hanger's DXF hinge stations onto the native bend.
# Uses actual inner cylindrical face,not the generator's bend center variable.
row=M['parts'][1];ht=row['thickness_mm'];ri=row['bend']['inside_radius_mm'];neutral=row['bend']['neutral_allowance_mm'];sa=row['bend']['bend_center_from_front_mm']-neutral/2
bendfaces=[f.Surface for f in parts['Rear_bent_hanger'].Faces if type(f.Surface).__name__=='Cylinder' and near(f.Surface.Radius,ri) and abs(f.Surface.Axis.x)>.999]
assert bendfaces
bc=bendfaces[0].Center;angle=math.radians(93);theta=math.pi/2+angle;midradius=ri+ht/2
tangent=A.Vector(0,bc.y+midradius*math.sin(theta),bc.z+midradius*math.cos(theta));direction=A.Vector(0,-math.cos(math.radians(3)),math.sin(math.radians(3)))
fold_checks=[]
for slot in row['flat_slots']:
 fx,fv=slot['center_mm'];along=fv-sa-neutral;point=tangent+direction*along;point.x=fx-33
 center_clear=not parts['Rear_bent_hanger'].isInside(point,1e-6,False)
 backing=[]
 for side in (-1,1):
  backing.append(parts['Rear_bent_hanger'].isInside(point+direction*(side*2.41),1e-6,False))
 fold_checks.append(dict(flat_center_mm=[fx,fv],folded_center_mm=list(point),clear=center_clear,backing=backing))
checks['rear_flat_hinge_stations_fold_to_native']=all(q['clear'] and all(q['backing']) for q in fold_checks)
# Exact native-to-supplier revised slot metadata correspondence.
checks['slot_manifest_station']=near(M['parts'][0]['flat_slots'][0]['center_mm'][1],z)
previous=json.loads((ROOT/'revisions/rev-t6-hinge-slots/machining/manifest.json').read_text())
changes=[]
for row,old in zip(M['parts'],previous['parts']):changes.append(dict(id=row['id'],dimensions_mm=row['dimensions_mm'],previous_dimensions_mm=old['dimensions_mm'],shape_volume_change_mm3=row['volume_mm3']-old['volume_mm3']))
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=all(checks.values()),checks=checks,minimum_keeper_to_collar_mm=clearance,front_M4_projection_mm=projection,stock_U_bolt_to_tube_distance_mm=contact,tire_lip_overhang_each_side_mm=(25.4-23.62)/2,rear_clamp_center_inside_clear_patch_mm=-P['rear_clamp_station_z_mm']-101.81,custom_parts=changes,rear_flat_hinge_station_checks=fold_checks,physical_validation=False,limitations=['Pulley tire contact is a0.35mm nominal geometric compression,not measured traction or tire stiffness.','0.89mm centered tire overhang needs real wheel centering/wobble acceptance.','Roof/carrier/swivel/linkage geometry and angle endpoints remain inherited photo estimates;reported clear-tube interval conflicts with old swivel-pad proxy position,which is retained conservatively as an obstacle. Rear mount is beyond this pad. No actual swept-site clearance certification.','Tube displayed cropped atZ=-210;approximate12-inch continuation is not a precise end-cap datum.','Upper yoke and groove-root profile remain proxy shapes;only the supplied lower-leg and pulley dimensions are measured.'])
(R/'output/measured_fit_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['pass_all']
