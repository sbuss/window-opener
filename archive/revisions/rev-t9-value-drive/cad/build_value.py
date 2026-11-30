"""T9 lower-current motor bundle; immutable T8 baseline and unchanged custom metal."""
from pathlib import Path
import sys,json,hashlib,copy,shutil
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];OLD=ROOT/'revisions/rev-t8-compact-drive'
sys.path.insert(0,str(OLD/'cad'));from geometry import V,cyl
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
existing_native=R/'cad/transom_hybrid_rev_t9.FCStd';existing_report=R/'output/build_report.json'
if existing_native.exists():
 assert existing_report.exists() and hashlib.sha256(existing_native.read_bytes()).hexdigest()==json.loads(existing_report.read_text())['native_sha256'],'Current T9 native has edits;preserve/transfer GUI changes before regeneration'
baseline=OLD/'cad/transom_hybrid_rev_t8.FCStd';SHA='965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA,'Preserve/audit native user edits before regeneration'
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);M=json.loads((OLD/'machining/manifest.json').read_text())
po=solve(P,P['nominal_crank_angle_deg']);a=V(*po['A']);rt=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomValueT9');meta={q['name']:q for q in D['parts']};items=[]
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 name=ob.Label.replace(' ','_');q=copy.deepcopy(meta.get(name,dict(name=name,group=ob.Role,spring_moving=ob.SpringMoving,sku='existing linkage',note='Inherited photo-derived linkage context',color=[.57,.59,.55],opacity=1)));sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 q['shape']=sh;items.append(q)
A.closeDocument(src.Name);by={q['name']:q for q in items}
CY=P['roller_center_y_mm'];F=P['floor_inside_y_mm'];tip=-54.35;front=tip-22.;BC=CY+7
# Manufacturer drawing: gearbox36.8 diameter x21.5; motor34.8 diameter x30.7,
# eccentric output7 below body axis,6 boss,16 exposed shaft,5 terminals.
body=cyl(18.4,21.5,(0,BC,front-21.5)).fuse(cyl(17.4,30.7,(0,BC,front-52.2))).fuse(cyl(6,6,(0,CY,front)))
for xx in (-11.25,11.25):body=body.fuse(Part.makeBox(.5,2.9,5,V(xx-.25,BC-1.45,front-57.2)))
by['HD32_motor_envelope'].update(shape=body.removeSplitter(),sku='Pololu4742',note='Pololu37D30:1:36.8mm gearbox,34.8mm motor,52.2mm body plus5mm terminals. Output axis7mm below body. Manufacturer drawing envelope;not a custom motor.')
shaft=cyl(3,16,(0,CY,front+6)).cut(Part.makeBox(8,4,16,V(-4,CY+2.4,front+6)))
by['HD32_output_shaft'].update(shape=shaft,sku='included with Pololu4742',note='Stock6mm D shaft,16mm exposed beyond6mm boss;22mm tip from face. Drawing5.4mm across flat. No extra thrust/radial wheel load on motor.')
# Original unmodified supplier assembly: center datum from catalog importG.
s=Part.read(str(ROOT/'revisions/rev-g-catalog/cad/vendor/1400-0032-0037 assembly.STEP'))
s.translate(V(0,BC,P['motor_mount_z_mm'])-V(-1.949700,21.2887,-13.60182))
by['Motor_clamp_32'].update(shape=s,sku='1400-0032-0037',note='Stock37mm clamp,24mm foot-to-body-axis plus10mm metal spacers. Body axis7mm above output;output stays27mm above floor. Same32mm foot pitch.')
# Reuse known stock10mm risers andM4x20 screw envelopes from immutableT7.
t7=ROOT/'revisions/rev-t7-measured-fit';p7=json.loads((t7/'cad/parameters.json').read_text());po7=solve(p7,p7['nominal_crank_angle_deg']);a7=V(*po7['A']);r7=A.Rotation(V(1,0,0),po7['housing_angle_deg']);n7=A.Placement(a7-r7.multVec(a7),r7)
src7=A.openDocument(str(t7/'cad/transom_hybrid_rev_t7.FCStd'))
for xx in (-16,16):
 for kind in ('spacer','screw'):
  name='T_motor_'+kind+'_'+str(xx);o=next(o for o in src7.Objects if o.Label.replace(' ','_')==name);s=o.Shape.copy();s.Placement=n7.inverse().multiply(s.Placement)
  by[name].update(shape=s,sku='1502-0006-0100' if kind=='spacer' else 'M4x20 DIN7991 A2',note='Stock10mm metal spacer / M4x20 floor screw for eccentric37D motor;retained floor holes.')
A.closeDocument(src7.Name)
P.update(revision='T9 — lower-current value drive',audit_revision='T9',motor_sku='Pololu4742',motor_vendor='Pololu',motor_nominal_speed_RPM=330,motor_rated_speed_RPM=None,motor_rated_torque_Nm=None,motor_rated_current_A=None,motor_stall_torque_Nm=14*.0980665,motor_stall_current_A=5.5,motor_no_load_current_A=.2,motor_ambient_max_C=None,motor_architecture='37mm stock clamp,10mm risers,7mm eccentric output;M4x20 screws;independent axle retained',motor_body_axis_offset_y_mm=7,motor_shaft_visible_mm=16,motor_shaft_tip_from_face_mm=22,motor_shaft_flat_length_mm=None,motor_shaft_across_flat_mm=5.4,gearbox_face_z_mm=front,motor_boss_length_mm=6,stroke_time_goal_s=[30,35],temperature_qualification='No published motor ambient rating;hot-operation commissioning required.55C case/air stop criterion is provisional,not a vendor rating.',new_motor_source='procurement/2026-10-24/value-optimization/evidence/37d-dimensions.pdf',input_native_sha256=SHA,status='T9 digital fit/value checks;not physically commissioned')
for stack in P['drive_mount_stacks']:
 if stack['part']=='Motor_clamp_32':stack.update(spacer_mm=10,screw_length_mm=20,thread_insertion_mm=20-P['base_thickness_mm']-10+P['drive_head_recess_mm'])
M.update(revision='T9',native_file='cad/transom_hybrid_rev_t9.FCStd',assembly_step='cad/transom_hybrid_rev_t9.step',manufacturing_release=False,custom_geometry_identical_to='T8.1',custom_geometry_change=False)
for folder in ('machining','sendcutsend','print'):
 for f in (OLD/folder).iterdir():
  if f.is_file():shutil.copyfile(f,R/folder/f.name)
# R8 convex free-corner relief on the front return:the37D gearbox needs
# more than the inherited0.68mm gap. No mounting holes/bends/load seats move.
rad=8.;ledge=P['spring_ledge_under_y_mm'];corner=Part.makeBox(rad,20,rad,V(-5-rad,ledge-5,-79));disk=cyl(rad,20,(-5-rad,ledge-5,-79+rad),(0,1,0));relief=corner.cut(disk)
by['S_metal_base']['shape']=by['S_metal_base']['shape'].cut(relief).removeSplitter()
row=M['parts'][0];sh=by['S_metal_base']['shape'];row.update(volume_mm3=sh.Volume,mass_g=sh.Volume*.0027,dimensions_mm=[sh.BoundBox.XLength,sh.BoundBox.YLength,sh.BoundBox.ZLength])
edge=row['flat_outline_mm'][17][0];assert abs(row['flat_outline_mm'][17][1]+79)<1e-6
row['flat_outline_mm'][17:18]=[[edge,-79+rad],[edge+rad,-79]];row['flat_outline_bulges'][17:18]=[__import__('math').tan(__import__('math').pi/8),0.]
flat=Part.read(str(OLD/'machining'/row['flat_reference']));sq=Part.makeBox(rad,rad,P['base_thickness_mm'],V(edge,-79,0));roundcut=sq.cut(cyl(rad,P['base_thickness_mm'],(edge+rad,-79+rad,0)));flat=flat.cut(roundcut).removeSplitter();assert flat.isValid() and len(flat.Solids)==1
flat.exportStep(str(R/'machining'/row['flat_reference']))
quote=Part.read(str(OLD/'machining'/row['quote_step'])).cut(relief).removeSplitter();quote.exportStep(str(R/'machining'/row['quote_step']));sh.exportStep(str(R/'machining'/row['finished_reference']))
src=(ROOT/'revisions/rev-s2-rear-entry/build_delivery.py').read_text();aa=src.index('def dxf(');bb=src.index('by={',aa);code=src[aa:bb].replace("  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])","  if ss.get('axis')=='x':pts2=[(x-(v-y),y+(u-x)) for u,v in pts2]\n  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])")
exec(code);row.update(dxf(row['flat_dxf'],row['flat_outline_mm'],row['flat_holes_mm'],bulges=row['flat_outline_bulges'],slots=row['flat_slots']))
for field in ('quote_step','flat_dxf'):shutil.copyfile(R/'machining'/row[field],R/'sendcutsend'/row[field])
P['motor_ledge_corner_radius_mm']=rad;M.update(custom_geometry_change=True,custom_geometry_identical_to=None,geometry_change_note='Only front shelf free rear corner roundedR8 for37D motor clearance;all holes,bends,remaining customparts and ASA geometry unchanged.')
# Update public assembly names;input baseline names above remain immutable.
for q in items:q['name']=q['name'].replace('HD32','PM37').replace('Motor_clamp_32','Motor_clamp_37')
for q in P['drive_mount_stacks']:
 if q['part']=='Motor_clamp_32':q['part']='Motor_clamp_37'
# Native and mesh use exactly the final local shapes above.
for q in items:
 sh=q['shape'];assert sh.isValid() and sh.Volume>0,q['name'];ob=doc.addObject('PartDesign::Feature',q['name']);ob.Label=q['name'].replace('_',' ')
 for key,val in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',key);setattr(ob,key,val)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=q['spring_moving'];world=sh.copy()
 if q['group'] in ('housing','adapter','follower','spring'):world.Placement=nom.multiply(world.Placement)
 ob.Shape=world;q['ob']=ob
 if A.GuiUp:ob.ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();native=R/M['native_file'];doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/M['assembly_step']))
parts=[]
for q in items:
 if q['group']=='dynamic':continue
 mm=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.4,AngularDeflection=.3,Relative=False);vs,fs=mm.Topology
 parts.append({k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|dict(vertices=[[round(c,4) for c in v] for v in vs],faces=[list(f) for f in fs]))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'output/build_report.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),baseline_sha256=SHA,component_count=len(items),custom_metal_parts=4,printed_parts=2,custom_geometry_change=True,physical_validation=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
print('Built T9 with R8 motor clearance corner;other custom geometry unchanged',flush=True)
