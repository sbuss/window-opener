"""Build T7 from read-only T6 solids; apply the 23 October site measurements.
Purchased component geometry is retained. No earlier native file is written.
"""
from pathlib import Path
import sys,json,math,hashlib,copy
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
from geometry import V,cyl,rounded,xzface,washer,poly
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];OLD=ROOT/'revisions/rev-t6-hinge-slots'
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
baseline=OLD/'cad/transom_hybrid_rev_t6.FCStd';SHA='1cd1d52622c8355c2dbab71cb1e31216213ce92d7c79b0e687744c80af9fe8aa'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);Q=copy.deepcopy(P)
M=copy.deepcopy(json.loads((OLD/'machining/manifest.json').read_text()))
S=json.loads((ROOT/'research/site-measurements-2026-10-23/measurements.json').read_text())
CY=-(S['pulley_outside_diameter_mm']/2+25.4-P['tire_nominal_compression_mm']);dy=CY-P['roller_center_y_mm']
z=-S['pulley_edge_to_yoke_center_mm']-S['pulley_overall_width_mm']/2;dz=z-P['front_capture_z_mm']
legtop=-S['front_lower_leg_top_below_tube_centerline_mm'];legbottom=legtop-S['front_yoke_lower_leg_thickness_mm']
frontdy=legbottom-(-30);keeperdy=legtop-(-26)
P.update(revision='T7 — measured site geometry',pulley_od=126.,pulley_width=23.62,pulley_groove_clear_width_mm=9.93,tube_od=27.,existing_yoke_strip_width_mm=16.51,existing_yoke_strip_thickness_mm=4.48,front_capture_z_mm=z,front_yoke_lower_leg_top_y_mm=legtop,front_yoke_lower_leg_bottom_y_mm=legbottom,front_jaw_insertion_gap_mm=5.34,clear_rear_tube_start_z_mm=-101.81,clear_rear_tube_length_estimate_mm=304.8,roller_center_y_mm=CY,roller_base_center_y_mm=CY)
for key in ('floor_inside_y_mm','printed_floor_y_mm','spring_ledge_under_y_mm','spring_bottom_y_mm'):P[key]+=dy
P['rear_hinge_axis_mm'][1]+=dy;P['drawbolt_xz_mm'][1]+=dz;P['spring_slot_z_range_mm']=[x+dz for x in P['spring_slot_z_range_mm']]
P['drawbolt_head_seat_y_mm']+=frontdy;P['gland_center_xy_mm'][1]+=dy
P['site_measurement_source']='research/site-measurements-2026-10-23/measurements.json'
P['source_notes'].update(pulley_od='Direct user caliper/ruler report126mm,23 October;runout not measured.',tube_length='Tube shown toZ=-210 only as a display crop;cap omitted. User says clear region continues about12in beyond its90mm-from-lip start.',yoke='User thickness4.48,width16.51,leg top26.85 below axis,gap5.34;upper leg mirrored provisionally. Longitudinal25mm starts at tube-side flared rim.',carrier='Inherited photo-derived carrier/roof/linkage/pivot geometry;not measured endpoint or swept-site proof.')
P['front_capture_note']='Measured lower leg;front jaw and keeper repositioned. No new custom machined pieces.'
P['existing_yoke_strip_width_basis']='User caliper16.51mm,23 October;supersedes30mm estimate.'
P['status']='Measured digital prototype;native/export/interference checks required,physical commissioning outstanding'

def pose(p):
 o=solve(p,p['nominal_crank_angle_deg']);a=V(*o['A']);rt=A.Rotation(V(1,0,0),o['housing_angle_deg']);return A.Placement(a-rt.multVec(a),rt)
oldnom=pose(Q);nom=pose(P);src=A.openDocument(str(baseline));doc=A.newDocument('TransomMeasuredT7');items=[];meta={p['name']:p for p in D['parts']}
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 name=ob.Label.replace(' ','_')
 if name=='Tube_cap':continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=oldnom.inverse().multiply(sh.Placement)
 q=copy.deepcopy(meta.get(name,dict(name=name,group=ob.Role,spring_moving=ob.SpringMoving,sku='existing linkage',note='Inherited estimated linkage',color=[.57,.59,.55],opacity=1)))
 if ob.Role in ('follower','spring') or name.startswith(('Stock_rear_hinge_','T_hinge_','Spring_bottom_','Spring_adjust_','Spring_stop_','Conduit_')):sh.translate(V(0,dy,0))
 if name.startswith(('Front_capture_M4_','Front_capture_finish_washer_')) or name in ('Front_capture_plate','Front_drawbolt','Front_slot_top_washer','Front_slot_bottom_washer','Front_slot_jamnut'):sh.translate(V(0,frontdy,dz))
 if name.startswith('Front_capture_nut_') or name=='Front_capture_keeper':sh.translate(V(0,keeperdy,dz))
 if name.startswith(('Spring_','Front_compression_spring')) and name not in ('Front_slot_top_washer','Front_slot_bottom_washer','Front_slot_jamnut'):sh.translate(V(0,0,dz))
 q['shape']=sh;items.append(q)
A.closeDocument(src.Name)
by={q['name']:q for q in items}
# Actual pulley context profile: measured outer diameter,width and mouth opening;
# root depth12mm and V profile are retained approximations,not a new manufactured part.
w=P['pulley_width'];g=P['pulley_groove_clear_width_mm'];r=P['pulley_od']/2
pts=[V(rad,0,zz) for rad,zz in [(6.35,-w/2),(r,-w/2),(r,-g/2),(r-12,-2.5),(r-12,2.5),(r,g/2),(r,w/2),(6.35,w/2)]]
by['Existing_pulley']['shape']=Part.Face(Part.makePolygon(pts+[pts[0]])).revolve(V(),V(0,0,1),360)
by['Existing_pulley']['note']='Measured126ODx23.62wide,9.93groove mouth. Groove depth/profile proxy only;outer lips are tire contacts.'
by['Operator_tube']['shape']=cyl(13.5,197,(0,0,-210)).cut(cyl(10.5,197,(0,0,-210)))
by['Operator_tube']['note']='Measured27mm bare OD. Display crop ends atZ=-210;actual tube continues,cap station unmeasured.'
# Redraw flange proxies by scaling old width/thickness with face datums preserved.
for sign in (-1,1):
 name='Existing_cover_flange_'+str(sign);sh=by[name]['shape'];mat=A.Matrix();mat.A11=16.51/30;mat.A22=4.48/4;mat.A24=sign*(-2.27);mat.A34=dz
 sh=sh.transformGeometry(mat)
 # Bare tube starts beyond this station;trim the provisional far flange tail.
 sh=sh.cut(Part.makeBox(100,100,500,V(-50,-50,-601.81)))
 by[name]['shape']=sh;by[name]['note']='Measured16.51 strip width,4.48 thickness,lower topY=-26.85;upper flange mirrored. Remaining stepped profile is approximate.'
for q in items:
 if q['name'].startswith('Existing_cover_bolt_'):q['shape'].translate(V(0,0,dz))
by['Existing_worm_head_casting']['shape']=cyl(21.51,19,(0,0,-39+dz))
by['Existing_worm_head_casting']['note']='Collar clearance envelope inferred from26.85leg top minus5.34gap;profile is a proxy.'
sh=by['Existing_yoke_front_return']['shape'];mat=A.Matrix();mat.A11=16.51/30;mat.A34=dz;by['Existing_yoke_front_return']['shape']=sh.transformGeometry(mat)
# Fill the previous slot only within the measured metal ledge,then cut its new station.
t=P['base_thickness_mm'];base=by['S_metal_base']['shape'];x=P['drawbolt_xz_mm'][0];oldz=Q['drawbolt_xz_mm'][1];newz=P['drawbolt_xz_mm'][1];ledge=P['spring_ledge_under_y_mm']
def slot3(cx,cz,width,travel,y,h):return xzface(rounded(cx-width/2,cz-(width+travel)/2,width,width+travel,width/2),y).extrude(V(0,h,0))
base=base.fuse(slot3(x,oldz,8.5,6,ledge,t)).removeSplitter().cut(slot3(x,newz,8.5,6,ledge-1,t+2)).removeSplitter();by['S_metal_base']['shape']=base
# Cover's spring opening follows the bolt. All other cover/drive hardpoints rise together.
for name in ('S_printed_left_half','S_printed_right_half'):
 sh=by[name]['shape'];shifted=slot3(x,newz,9.5,6,-90,60)
 # Close the superseded opening in the original flat roof, preserving the
 # 0.2mm lateral seam, then cut the new slot. No redundant long top gap.
 fill=slot3(x,oldz,9.5,6,-56.5+dy,3)
 mask=Part.makeBox(100,200,500,V(-118.1,-150,-300)) if name=='S_printed_left_half' else Part.makeBox(100,200,500,V(-17.9,-150,-300))
 sh=sh.fuse(fill.common(mask)).removeSplitter().cut(shifted).removeSplitter();by[name]['shape']=sh
# Rear hanger is re-developed at the measured27mm tube and translated hinge plane.
# Same supplier radius/K-factor and93degree bend;new blank length/hinge slot station.
from geometry import nut
ht=3.175;hri=.150*25.4;hk=.38;H=V(*P['rear_hinge_axis_mm']);tilt=math.radians(3);turn=math.radians(93)
ym=-P['tube_od']/2-ht/2;corner_z=H.z+(-.3+ht/2-(ym-H.y)*math.sin(tilt))/math.cos(tilt)
rm=hri+ht/2;run=rm*math.tan(turn/2);cc=(corner_z+run,ym-rm)
def ap(rad,theta):return(cc[0]+rad*math.cos(theta),cc[1]+rad*math.sin(theta))
def pv(q):return V(-33,q[1],q[0])
a0=math.pi/2;a1=a0+turn;co=(corner_z+(ym+48.5-dy)*math.tan(tilt),-48.5+dy)
ends=[(co[0]-ht/2*math.cos(tilt),co[1]-ht/2*math.sin(tilt)),(co[0]+ht/2*math.cos(tilt),co[1]+ht/2*math.sin(tilt))]
es=[Part.makeLine(pv((-137,ym+ht/2)),pv(ap(hri+ht,a0))),Part.Arc(pv(ap(hri+ht,a0)),pv(ap(hri+ht,(a0+a1)/2)),pv(ap(hri+ht,a1))).toShape(),Part.makeLine(pv(ap(hri+ht,a1)),pv(ends[0])),Part.makeLine(pv(ends[0]),pv(ends[1])),Part.makeLine(pv(ends[1]),pv(ap(hri,a1))),Part.Arc(pv(ap(hri,a1)),pv(ap(hri,(a0+a1)/2)),pv(ap(hri,a0))).toShape(),Part.makeLine(pv(ap(hri,a0)),pv((-137,ym-ht/2))),Part.makeLine(pv((-137,ym-ht/2)),pv((-137,ym+ht/2)))]
hanger=Part.Face(Part.Wire(es)).extrude(V(66,0,0))
for xx in (-17.4625,17.4625):hanger=hanger.cut(cyl(3.75,15,(xx,-24,-148.5),(0,1,0)))
hanger=hanger.cut(Part.makeBox(40,15,5,V(-20,-22,-142)))
for xx in (-9,9):
 cut=rounded(xx-3.4,H.y+9-2.4,6.8,4.8,2.4).extrude(V(0,0,12));cut.translate(V(0,0,H.z-2.3));cut.rotate(H,V(1,0,0),-3);hanger=hanger.cut(cut)
by['Rear_bent_hanger']['shape']=hanger.removeSplitter()
# Stock U-bolt retains its catalog shape;seat its inner crown on the27mm tube.
by['Rear_U_bolt']['shape'].translate(V(0,13.5-13.6875,0))
# U-bolt nuts seat on the raised contact pad;stock U-bolt geometry retained.
for name in by:
 if name.startswith('Rear_U_nut_'):by[name]['shape'].translate(V(0,(Q['tube_od']-P['tube_od'])/2,0))

# New manufacturing manifest:copied static profiles are regenerated from final solids.
M.update(revision='T7',native_file='cad/transom_hybrid_rev_t7.FCStd',assembly_step='cad/transom_hybrid_rev_t7.step',manufacturing_release=False)
for row in M['parts']:
 sh=by[row['name']]['shape'];assert sh.isValid() and len(sh.Solids)==1,(row['name'],len(sh.Solids))
 row.update(volume_mm3=sh.Volume,mass_g=sh.Volume*(.0079 if row['material']=='304 stainless' else .0027),dimensions_mm=[sh.BoundBox.XLength,sh.BoundBox.YLength,sh.BoundBox.ZLength])
 quote=sh.copy()
 if row['id']=='S03_front_plate':row['flat_assembly_origin_mm']=[-38,-33.175+frontdy,-65+dz]
 if row['id']=='S04_keeper':row['flat_assembly_origin_mm']=[-28,-26+keeperdy,-42+dz]
 if row['id']=='S01_base':
  for cs in row['countersinks']:
   cs['entry_y_mm']+=dy;pt=V(cs['x_mm'],cs['entry_y_mm'],cs['z_mm']);fill=Part.makeCone(cs['outer_diameter_mm']/2,cs['minor_diameter_mm']/2,cs['depth_mm'],pt,V(0,1,0)).cut(cyl(cs['minor_diameter_mm']/2,cs['depth_mm'],tuple(pt),(0,1,0)));quote=quote.fuse(fill)
  quote=quote.removeSplitter()
  ss=next(q for q in row['flat_slots'] if q.get('purpose')!='hinge');oldflatcenter=ss['center_mm'][:];ss['center_mm'][1]+=dz
  flat=Part.read(str(OLD/'machining'/row['flat_reference']))
  def fslot(center):return rounded(center[0]-4.25,center[1]-7.25,8.5,14.5,4.25).extrude(V(0,0,t))
  flat=flat.fuse(fslot(oldflatcenter)).removeSplitter().cut(fslot(ss['center_mm'])).removeSplitter();assert flat.isValid() and len(flat.Solids)==1
  flat.exportStep(str(R/'machining'/row['flat_reference']))
 if row['id']=='S02_rear_hanger':
  tangent=(cc[0]+rm*math.cos(a1),cc[1]+rm*math.sin(a1));sa=-137-cc[0];sb=math.hypot(co[0]-tangent[0],co[1]-tangent[1]);hba=turn*(hri+hk*ht);hL=sa+hba+sb
  fixed_y=H.y+9*math.cos(tilt)+(-.3+ht/2)*math.sin(tilt);along=-(fixed_y-tangent[1])/math.cos(tilt)
  row.update(flat_outline_mm=[(0,0),(13,0),(13,5),(53,5),(53,0),(66,0),(66,hL),(0,hL)],flat_holes_mm=[(33-17.4625,11.5,3.75),(33+17.4625,11.5,3.75)],flat_slots=[dict(center_mm=[xx,sa+hba+along],width_mm=4.8,travel_mm=2,axis='x',purpose='hinge') for xx in (24,42)],bend=dict(inside_radius_mm=hri,K_factor=hk,rotation_deg=93,count=1,neutral_allowance_mm=hba,bend_center_from_front_mm=sa+hba/2))
 quote.exportStep(str(R/'machining'/row['quote_step']));sh.exportStep(str(R/'machining'/row['finished_reference']))
# Native model and lightweight review mesh both come from these same final shapes.
for q in items:
 sh=q['shape'];assert sh.isValid() and sh.Volume>0,q['name'];ob=doc.addObject('PartDesign::Feature',q['name']);ob.Label=q['name'].replace('_',' ')
 for key,val in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',key);setattr(ob,key,val)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=q['spring_moving']
 world=sh.copy()
 if q['group'] in ('housing','adapter','follower','spring'):world.Placement=nom.multiply(world.Placement)
 ob.Shape=world;q['ob']=ob
 if A.GuiUp:ob.ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();native=R/M['native_file'];doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/M['assembly_step']))
for name,ident in [('S_printed_left_half','S05_left_half'),('S_printed_right_half','S06_right_half')]:
 sh=by[name]['shape'];assert len(sh.Solids)==1;sh.exportStep(str(R/'print'/(ident+'.step')))
 mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.12,AngularDeflection=.18,Relative=False);mesh.write(str(R/'print'/(ident+'.stl')))
 orient=sh.copy();orient.rotate(V(),V(0,0,1),90 if ident=='S05_left_half' else -90);orient.rotate(V(),V(1,0,0),90);bb=orient.BoundBox;orient.translate(V(-bb.XMin,-bb.YMin,-bb.ZMin));MeshPart.meshFromShape(Shape=orient,LinearDeflection=.12,AngularDeflection=.18,Relative=False).write(str(R/'print'/(ident+'_print_oriented.stl')))
parts=[]
for q in items:
 if q['group']=='dynamic':continue
 mm=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.4,AngularDeflection=.3,Relative=False);vs,fs=mm.Topology
 parts.append({k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|dict(vertices=[[round(c,4) for c in v] for v in vs],faces=[list(f) for f in fs]))
P['measured_geometry_changes']=dict(drive_raise_y_mm=dy,front_shift_z_mm=dz,front_lower_jaw_shift_y_mm=frontdy,front_keeper_shift_y_mm=keeperdy,old_native_sha256=SHA)
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'output/build_report.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),baseline_sha256=SHA,component_count=len(items),custom_metal_parts=4,printed_parts=2,physical_validation=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
print('Built measured T7',dy,dz,frontdy,keeperdy,flush=True)
