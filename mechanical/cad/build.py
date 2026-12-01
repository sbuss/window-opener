"""T17: purchased metal bearing clamp and stock grid-plate spring anchor."""
from pathlib import Path
import sys,json,hashlib,copy,math,zipfile,tempfile
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];ROOT=R.parent;OLD=R/'reference/baseline';V=A.Vector
sys.path.insert(0,str(R/'cad'));from kinematics import solve
sys.path.insert(0,str(R/'cad'));from geometry import washer,nut,xzface,rounded,rod
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected=[OLD/'cad/transom_t16.FCStd',OLD/'cad/transom_t16.step',OLD/'output/model_data.json',*sorted((OLD/'print').glob('*.stl'))]
before={str(p.relative_to(ROOT)):sha(p)for p in protected}
assert sha(OLD/'cad/transom_t16.FCStd')==json.loads((OLD/'output/build_report.json').read_text())['native_sha256'],'Preserve native GUI edits'
native=R/'cad/assembly.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T17 native edits'
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);meta={q['name']:q for q in D['parts']}
po=solve(P,18);a=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
doc=A.openDocument(str(OLD/'cad/transom_t16.FCStd'));items={}
for o in doc.Objects:
 n=o.Label.replace(' ','_')
 if n not in meta:continue
 q=copy.deepcopy(meta[n]);q['shape']=o.Shape.copy();q['native_nominal']=o.Shape.copy()
 if q['group']in('housing','adapter','follower','spring'):q['shape'].Placement=nom.inverse().multiply(q['shape'].Placement)
 items[n]=q
A.closeDocument(doc.Name)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=(0,1,0)):return Part.makeCylinder(r,h,V(*p),V(*u))
changed=[];removed=[]
def add(n,s,sku,note='',group='follower',moving=True,color=None):
 assert s.isValid()and s.Volume>0,(n,'invalid')
 items[n]=dict(name=n,shape=s,group=group,sku=sku,note=note,color=color or [.73,.76,.79],opacity=1,spring_moving=moving)
 changed.append(n)
def change(n,s,**kw):
 assert s.isValid()and s.Volume>0,(n,'invalid')
 items[n].update(shape=s,**kw);items[n].pop('native_nominal',None);changed.append(n)
def move(n,dz):
 s=items[n]['shape'].copy();s.translate(V(0,0,dz));change(n,s)
for n in list(items):
 if n.startswith('Bridge_')or n.startswith('ASA_bearing_extra_washer_')or n=='Stock_spring_crossbar':items.pop(n);removed.append(n)
F=P['floor_inside_y_mm'];BZ=-32.31;BC=-29.81;TOP=-66.55;SEAT=TOP;SZ=-16.31;SHIFT=-.06
for n in ['Stock_bearing_cartridge']:move(n,BC-(-29.7))
for n in ['Flexible_6_to_6_coupler','Motor_clamp_37','PM37_motor_envelope','PM37_output_shaft']:
 move(n,SHIFT)
for n in list(items):
 if n.startswith(('T_motor_spacer_','ASA_motor_screw_'))or n.startswith('ASA_recessed_seat_washer_')and '85.85'in n:move(n,SHIFT)

with tempfile.TemporaryDirectory()as tmp:
 def supplier(zpath):
  z=zipfile.ZipFile(zpath);p=Path(tmp)/(zpath.stem+'.step');p.write_bytes(z.read(z.namelist()[0]));return Part.read(str(p))
 cp=R/'procurement/1401-0043-0032.zip'
 clamp=supplier(cp)
 bore=max((f for f in clamp.Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-16)<1e-5),key=lambda f:f.Area).Surface
 b=clamp.BoundBox;centre=V(bore.Center.x,(b.YMin+b.YMax)/2,bore.Center.z);rr=A.Rotation(V(1,1,1),120)
 clamp.Placement=A.Placement(V(0,-88.05,BZ)-rr.multVec(centre),rr)
 change('Stock_bearing_floor_clamp',clamp,sku='1401-0043-0032',note='Purchased32mm clamp rotated to provide two M4 holes upward and downward;stock clamp screw included. No drilling.')
 plate=supplier(R/'procurement/1137-0002-0001.zip');plate.translate(V(8,SEAT,BZ))
 uncut=plate.copy();plate=plate.cut(box(-60,SEAT-1,-13.31,120,8,100)).removeSplitter()
 add('Stock_spring_crossbar',plate,'1137-0002-0001 trimmed',note='Purchased2.5mm steel T-grid bracket;one straight tip cut at19mm beyond mounting row. All three used holes are factory holes. Spring is16mm forward of32mm mounting row.')
 upper=plate.copy();upper.translate(V(0,2.5,0));add('Stock_spring_crossbar_upper',upper,'1137-0002-0001 trimmed',note='Second independent2.5mm steel ply;flat contact and common bolt/washer clamp. No bonded5mm section credit.')
 uncut.exportStep(str(R/'procurement/anchor_stock_positioned.step'))
 plate.exportStep(str(R/'procurement/anchor_trimmed.step'))

# Retained stock2mm front and4mm rear race spacers plus0.25mm front shim. Total cold axial float is0.10 rear+0.11 front=0.21mm.
change('Front_inner_race_spacer',washer(4,3,2,(0,-88.05,BC+8),(0,0,1)),sku='1521-0008-0020',note='Retained2mm front race spacer;0.11mm nominal front endplay.')

CF=-41.91
change('Rear_inner_race_spacer',washer(4,3,4,(0,-88.05,CF),(0,0,1)),sku='1521-0008-0040',note='Stock4mm spacer;nominal0.10mm clearance to rear inner race.')
for x in(-16,16):
 change('T_bearing_spacer_'+str(x),washer(3,2,5,(x,F,BZ)),sku='1502-0006-0050',note='Stock5mm spacer;0.5mm washer above gives5.5mm axle-height offset.')
 add('Bearing_floor_shim_'+str(x),washer(4,2.2,.5,(x,F+5,BZ)),'M4 DIN433 washer8ODx0.5',note='Stock thin washer completes5.5mm clamp-floor standoff.')
 add('Anchor_head_washer_'+str(x),washer(4,2.2,.5,(x,SEAT+5,BZ)),'M4 DIN433 washer8ODx0.5',note='Reuse remaining two old bridge washers;1mm reserve to modeled thread-core end.')
 add('Anchor_screw_'+str(x),cyl(2,10,(x,SEAT+5.5,BZ),(0,-1,0)).fuse(cyl(3.8,2.2,(x,SEAT+5.5,BZ))),'M4x10 ISO7380-1 A2',note='5mm steel plus0.5mm head washer;4.5mm nominal thread engagement;1mm reserve to modeled thread-core end.')
 head=F-10
 change('ASA_bearing_screw_'+str(x),cyl(2,20,(x,head,BZ)).fuse(cyl(3.5,4,(x,head-4,BZ))),note='M4x20 socket screw;underside1mm washer recessed in floor;4.5mm thread engagement.')
 change('ASA_bearing_screw_'+str(x)+'_washer',washer(6,2.2,1,(x,head,BZ)),note='Existing12ODwasher moved into1mm underside floor recess.')
 # Move the retained floor-top washer to the new bearing row.
 for n in list(items):
  if n.startswith('ASA_recessed_seat_washer_')and '29.7'in n:
   if abs(items[n]['shape'].BoundBox.Center.x-x)<.1:move(n,BZ+29.7)
change('Spring_anchor_washer',washer(3,1.6,.5,(0,SEAT-.5,SZ)),sku='M3 DIN433 washer6ODx0.5',note='Stock6mm OD washer beneath two-ply steel anchor;clears tire.')
change('Spring_anchor_nut',nut(0,SEAT-4.5,SZ,5.5,4,hole=1.5),note='ExistingM3 locknut below metal anchor;adjust to measured loaded spring length.')

# Slide the stock60mm axle through the unchanged Nub;no custom shaft.
# Original60mm axle endpoints retained;no additional axle length needed.
# Preserve the proven fixed yoke/spring position;move only the wheel/Nub0.25mm
#forward with a matching catalog shim. This clears the lowered metal anchor.
for n in list(items):
 if n.startswith(('Stealth_','HD_Nub_','Wheel_6_32_screw_')):move(n,.25)
add('Front_race_shim',washer(4.5,3,.25,(0,-88.05,BC+10),(0,0,1)),'2807-0609-0250',note='Stock0.25mm shim matches0.25mm wheel/Nub shift;front nominal gap stays0.11mm.')
rate=P['compression_spring_rate_N_per_mm'];force=P['spring_reference_moment_Nmm']/(SZ-P['rear_hinge_axis_mm'][2]);L=12-force/rate;BASE=P['spring_base_y_mm'];head=BASE+L+.5
for n in ('Spring_head_washer',):
 sh=items[n]['shape'].copy();sh.translate(V(0,L-P['spring_nominal_length_mm'],0));change(n,sh)
change('Spring_bolt',cyl(1.5,50,(0,head,SZ),(0,-1,0)).fuse(cyl(2.75,3,(0,head,SZ))),sku='M3x50 DIN912 A2',note='Stock50mm bolt;preload adjusted by lower locknut;not a rigid spring stop.')
rr=7.55/2;rc=rr-1.25/2
hel=Part.makeHelix(L/5,L,rc);profile=Part.Wire([Part.makeCircle(.625,V(rc,0,0),V(0,1,0))]);coil=Part.Wire(hel.Edges).makePipeShell([profile],True,True).common(cyl(rr+.1,L,(0,0,0),(0,0,1)))
coil.rotate(V(),V(1,0,0),-90);coil.translate(V(0,BASE,SZ));change('Front_compression_spring',coil)
P.update(drawbolt_xz_mm=[0,SZ],front_plate_clamp_center_z_mm=-36.31,front_spring_trim_z_mm=-12.81,front_spring_factory_hole_z_mm=SZ,spring_slot_z_range_mm=[SZ,SZ],spring_nominal_length_mm=L,spring_upper_y_mm=BASE+L,spring_reference_force_N=force,drawbolt_head_seat_y_mm=head,drawbolt_length_mm=50,spring_screw='M3x50 DIN912 A2')

# T17.2: stock continuous Hall board, bolted through an unused factory hole.
# Supplier publishes board bounds/hole diameter but no hole-to-sensor drawing.
# Single-hole mounting plus a bent TO92 lead position leaves placement adjustable.
# Use a conservative29.2x15.5mm keepout covering both published PCB revisions.
for n in ('DRV5033_body_envelope','Hall_lead_-1','Hall_lead_0','Hall_lead_1','Head_100nF_envelope'):
 items.pop(n,None);removed.append(n)
HX,HZ=-8.,-24.31;PCB_BOTTOM=SEAT+5+2;PCB_TOP=PCB_BOTTOM+1.6
PICKUP_YAW=-12.
def pickup_rot(shape):
 sh=shape.copy();sh.rotate(V(HX,0,HZ),V(0,1,0),PICKUP_YAW);return sh
def pickup_point(point):
 return V(HX,0,HZ)+A.Rotation(V(0,1,0),PICKUP_YAW).multVec(point-V(HX,0,HZ))
CX=-6.;CY=PCB_TOP+1+3.25/2;PR=math.hypot(CX,CY)
board=box(-10,PCB_BOTTOM,-50.51,15.5,1.6,29.2)
board=board.cut(cyl(1,2,(HX,PCB_BOTTOM-.2,HZ))).cut(cyl(1,2,(HX+12,PCB_BOTTOM-.2,HZ)))
add('Hall_PCB',board,'Waveshare9522',note='Purchased49E+LM393 continuous Hall board. Conservative29.2x15.5mm PCB envelope;published sizes conflict. Used2mm hole is located over existing4mm steel hole atX-8,Z-24.31;second hole unused. Confirm received board layout;not a drilling template.',color=[.08,.22,.48])
add('Hall_components_keepout',Part.makeCompound([box(-7,PCB_TOP,-33,5.5,1.75,6.5),box(.0,PCB_TOP,-28.5,4.0,4.5,4.5),box(-7,PCB_TOP,-49.5,10,2.5,3),*[box(x,PCB_TOP,z,1.2,.8,2)for x,z in [(-8,-38),(-4,-38),(0,-38),(-8,-43),(-4,-43),(0,-43)]]]),'Included with Waveshare9522',note='Illustrative LM393,trimmer,passives and rear-facing connector envelopes;full4.5mm component height allowance separately checked. Header reoriented rearward or cable soldered to power,ground,DOUT;AOUT unused.',color=[.16,.17,.18])
for n in ('Hall_PCB','Hall_components_keepout'):change(n,pickup_rot(items[n]['shape']))
add('Hall_sensor_body',box(CX-2.05,CY-1.625,-19.93,4.1,3.25,1.62),'Included with Waveshare9522',note='Stock49E TO92 element:form leads once,holding them with pliers away from package,to stand sensing face toward pulley. Position/height adjustable before final clamp;not glued.',color=[.12,.13,.14])
for i in(-1,0,1):
 start=pickup_point(V(-2.25+i,PCB_TOP,-22.1));end=V(CX+i,CY-1.625,-19.1)
 pts=[start,V((start.x+end.x)/2,PCB_TOP+.5,(start.z+end.z)/2),end]
 lead=rod(pts[0],pts[1],.25).fuse(rod(pts[1],pts[2],.25))
 add('Hall_board_lead_'+str(i),lead,'Included with Waveshare9522',note='One-time formed TO92 lead envelope;no pull load on leads.')
add('Hall_mount_spacer',washer(2.5,1.65,2,(HX,SEAT+5,HZ)),'Pololu1980 nylon spacer5ODx3.3IDx2L',note='Insulates PCB underside from steel. Center screw within4mm factory hole;placement remains adjustable.')
for name,y in [('bottom',SEAT-.8)]:
 add('Hall_mount_washer_'+name,washer(3,1.1,.8,(HX,y,HZ)),'M2 DIN9021 washer6ODx0.8',note='Large washer bridges steel4mm factory hole or spreads PCB clamp pressure.')
add('Hall_mount_screw',cyl(1,14,(HX,SEAT-.8,HZ)).fuse(cyl(1.9,2,(HX,SEAT-2.8,HZ))),'M2x14 DIN912 A2',note='Screw enters from underside;head below lower washer,locknut above PCB. This keeps the projecting threaded end away from the bearing. Snug only;friction mount for5g sensor,not a structural joint.')
add('Hall_mount_nut',nut(HX,PCB_TOP,HZ,4,2.5,hole=1),'M2 nyloc nut',note='Locknut above PCB;2.1mm nominal exposed thread;strain-relieve cable so board cannot rotate.')
# Cable route kept in free space above plate,then down the outside edge.
for i in(-1,0,1):
 pts=[pickup_point(V(2+i,PCB_TOP+1,-49+i)),V(30+i,PCB_TOP+1,-49+i),V(30+i,-98,-49+i)]
 add('Hall_cable_'+str(i),rod(pts[0],pts[1],.4).fuse(rod(pts[1],pts[2],.4)),'Retained3-wire Hall cable',note='3.3V,GND,DOUT only. Reuse cable;strain-relieve before board. No electronics adhesive required for pickup.')
phase=math.degrees(math.asin(CX/PR))
for n in list(items):
 if n.startswith('N801_magnet'):
  sh=items[n]['shape'];c=sh.CenterOfMass;angle=math.atan2(c.x,-c.y)-math.radians(P['magnet_phase_deg'])+math.radians(phase)
  change(n,cyl(2,2,(PR*math.sin(angle),-PR*math.cos(angle),-14.01),(0,0,1)),note='Same eight bare4x2mm magnets;radius follows screw-mounted sensor. Match pole to comparator adjustment;verify eight pulses/rev before operation.')
P.update(pickup_mount='Waveshare9522 board,singleM2 screw on existing steel hole;2mm nylon spacer',pickup_center_xy_mm=[CX,CY],pickup_radius_mm=PR,magnet_phase_deg=phase,pickup_bond_gap_mm=0,wheel_end_rail_removed=True,pickup_board='Waveshare9522',pickup_board_hole_drawing_verified=False,pickup_board_envelope_mm=[29.2,15.5,1.6],pickup_sensor_facing_axis='+Z',pickup_mount_hole_xz_mm=[HX,HZ],pickup_board_sensing_gap_mm=4.3,pickup_physical_pulse_test_required=True)
P.update(pickup_board_yaw_deg=PICKUP_YAW,pickup_sensor_lateral_offset_from_spring_mm=abs(CX),pickup_spring_corridor_side_allowance_mm=.5)

# Rebuild the plain chassis without front spring posts or their nut pockets.
CFG=json.loads((ROOT/'electronics/packaging.json').read_text())
LEFT,RIGHT=CFG['housing_outer_x_mm'];INNER_LEFT=CFG['side_wall_inner_x_mm'];INNER_RIGHT=RIGHT-7
LID=CFG['lid_bounds_xz_mm'];POCKET=CFG['lid_pocket_bounds_xz_mm'];NOSE=CFG['housing_front_edge_z_mm']
BACK=-180.5;FRONT=-16.;ROOF=-52.2;H=V(*P['rear_hinge_axis_mm'])
tray=xzface(rounded(LEFT,BACK,RIGHT-LEFT,FRONT-BACK,3),F-10).extrude(V(0,ROOF-F+10,0))
tray=tray.cut(box(INNER_LEFT,F,BACK+11,INNER_RIGHT-INNER_LEFT,100,FRONT-BACK-10))
MZ=P['motor_mount_z_mm']+SHIFT
for x in(-16,16):
 for z in(MZ,BZ):tray=tray.cut(cyl(2.3,12,(x,F-11,z))).cut(cyl(6.25,1.1,(x,F-1,z)))
 tray=tray.cut(cyl(6.25,1,(x,F-10,BZ)))
gx,gy=P['gland_center_xy_mm'];tray=tray.cut(cyl(8.25,16,(gx,gy,BACK-1),(0,0,1))).cut(cyl(15,10,(gx,gy,BACK+P['conduit_local_wall_mm']),(0,0,1)))
tray=tray.cut(box(-17,H.y-4,BACK-1,34,12,12))
for x in(-9,9):tray=tray.cut(cyl(2.4,14,(x,H.y-9,BACK-1),(0,0,1)))
rim=xzface(rounded(LEFT,BACK,RIGHT-LEFT,FRONT-BACK,3),ROOF-.2).extrude(V(0,3.2,0))
rim=rim.cut(box(INNER_LEFT,ROOF-.3,BACK+11,INNER_RIGHT-INNER_LEFT,5,FRONT-BACK-10)).cut(box(POCKET[0],ROOF-.01,POCKET[2],POCKET[1]-POCKET[0],5,POCKET[3]-POCKET[2])).cut(box(-17,H.y-4,BACK-1,34,12,12))
# The wheel-end transverse rail and sensor pad are deliberately absent.
tray=tray.fuse(rim).cut(box(LEFT-1,F-11,NOSE,RIGHT-LEFT+2,100,30)).removeSplitter()
from controller_packaging import integrate
lid=xzface(rounded(LID[0],LID[2],LID[1]-LID[0],LID[3]-LID[2],3),ROOF).extrude(V(0,3,0))
tray,lid=integrate(R,P,items,add,change,tray,lid)
change('ASA_Roof_bridge',lid,note='Nonstructural3mm flat drop-in lid;compact controller bay. No fasteners or spring hole.')
change('ASA_Main_tray',tray,note='ASA enclosure;wheel-end top rail and sensor pad removed;front spring posts/nut pockets removed. Stock clamp and steel plate carry spring. Bearing/motor floor rows updated;M4 underside washer recesses.')
P.update(revision='T21 — direct-wired stock electronics, no carrier',base_front_edge_z_mm=NOSE,printed_floor_y_mm=F-10,printed_floor_thickness_mm=10,shell_wall_mm=7,lid_extraction_travel_mm=math.ceil(RIGHT-LID[0]+1),status='Digital verification in progress',stock_bearing_post_centres_z_mm=[BZ],stock_bearing_centres_z_mm=[BC-5.5,BC+5.5],bearing_cartridge_center_z_mm=BC,wheel_overhang_mm=.25-(BC+5.5),wheel_center_z_mm=.25,motor_mount_z_mm=MZ,coupler_front_z_mm=CF,coupling_axle_insertion_mm=10.94,coupling_shaft_gap_mm=1.56,shaft_endpoints_z_mm=[-52.85,7.15],bearing_floor_pad_height_mm=5.5,spring_ledge_under_y_mm=SEAT,spring_crossbar_center_z_mm=BZ,spring_crossbar_stock_mm=[40,31.0,5],drive_mount_stacks={'bearing':'10mm ASA floor with recessed1mm lower washer;5mm spacer+0.5mm top shim;M4x20;4.5mm engagement','motor':'retained10mm spacer+M4x25;row shifted0.06mm rear'},anchor_factory_hole_centres_x_mm=[-16.,16.],anchor_spring_hole_offset_mm=16,anchor_sku='1137-0002-0001',anchor_spacer_height_mm=0,anchor_ply_thickness_mm=2.5,anchor_ply_count=2,anchor_screw_length_mm=10,anchor_thread_engagement_mm=4.5,front_axial_gap_mm=.11,rear_axial_gap_mm=.10,shaft_axial_endplay_mm=.21,asa_roof_posts=[],bridge_post_ceiling_mm=0,print_architecture='Four ASA prints;no printed front spring posts;stock bearing clamp and trimmed stock steel T-grid anchor',bearing_architecture='1401-0043-0032 clamp with upper/lower M4 pairs;5mm spacers and0.5mm lower shims;4.5mm screw engagement',spring_architecture='M3x50 spring tie pulls two stock2.5mm steel T-grid plates on metal bearing clamp',physical_validation=False)

printrows=[]
for n,file,angle in [('ASA_Main_tray','01_chassis',90),('ASA_Roof_bridge','02_roof',-90)]:
 sh=items[n]['shape'];sh.exportStep(str(R/'cad/print-masters'/(file+'_installed.step')))
 pr=sh.copy();pr.rotate(V(),V(1,0,0),angle);b=pr.optimalBoundingBox(False);pr.translate(V(-b.XMin,-b.YMin,-b.ZMin))
 pr.exportStep(str(R/'cad/print-masters'/(file+'.step')));me=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.12,Relative=False);me.write(str(R/'print'/(file+'.stl')))
 b=pr.optimalBoundingBox(False);printrows.append(dict(name=n,file=file,quantity=1,dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=sh.Volume,centroid_xyz_mm=[sum(q.CenterOfMass[i]*q.Volume for q in sh.Solids)/sh.Volume for i in range(3)]))
for key in ('A','B'):
 n='LIMIT_collar_half_'+key;file='07_collar_'+key
 for suffix in('.step','.stl','_installed.step'):(R/('print'if suffix=='.stl'else'cad/print-masters')/(file+suffix)).write_bytes((OLD/'print'/(file+suffix)).read_bytes())
 row=copy.deepcopy(next(q for q in D['parameters']['asa_prints']if q['file']==file));printrows.append(row)

doc=A.newDocument('TransomT17');obs=[];parts=[]
for n,q in items.items():
 sh=q['shape'].copy()
 if q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 elif 'native_nominal'in q:sh=q['native_nominal']
 if n=='Stock_bearing_floor_clamp':sh=sh.removeSplitter() # identical material/volume;avoids supplier STEP seam serialization defect
 ob=doc.addObject('PartDesign::Feature',n);ob.Label=n.replace('_',' ');ob.Shape=sh
 for k,val in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,val)
 for k,val in [('SpringMoving',q.get('spring_moving',False)),('BarMoving',q.get('arm_moving',False))]:ob.addProperty('App::PropertyBool',k);setattr(ob,k,val)
 obs.append(ob)
 if 'native_nominal'in q:part=copy.deepcopy(meta[n])
 else:
  me=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
  part={k:q[k]for k in ['name','group','sku','note','color','opacity','spring_moving']}|dict(vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs])
 parts.append(part)
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/assembly.step'))
cut=tray.cut(box(LEFT-1,F+3,-169.5,9,ROOF-F+3,154.5));me=MeshPart.meshFromShape(Shape=cut,LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
parts.append(dict(name='ASA_Main_tray_cutaway',group='follower',sku='Display-only section',note='Current chassis section;not a print part',color=[.24,.55,.68],opacity=1,spring_moving=True,vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
P['asa_prints']=printrows
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T21',native_sha256=sha(native),source_hashes=before,custom_parts=sorted(set(changed)),print_parts=printrows,removed_names=removed,physical_validation=False,passed=False)
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(sha(ROOT/p)==h for p,h in before.items())
print('T17_EXPORTED',len(obs),'parts;T16.1 sources preserved',flush=True)
