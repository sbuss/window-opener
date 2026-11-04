"""T14: printed structural box using immutable T13 hardware/kinematic datums."""
from pathlib import Path
import sys,json,hashlib,copy,math,shutil
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];OLD=ROOT/'revisions/rev-t13-rotating-limits';V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
sys.path.insert(0,str(ROOT/'revisions/rev-t9-value-drive/cad'));from geometry import nut,washer,rounded,xzface,rod
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);meta={q['name']:q for q in D['parts']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in [OLD/'cad/transom_endpoint_t13.FCStd',OLD/'output/model_data.json',ROOT/'revisions/rev-t9-value-drive/cad/transom_hybrid_rev_t9.FCStd',ROOT/'prototypes/t9-fit-print/print/FIT_01_base.stl']}
assert sha(OLD/'cad/transom_endpoint_t13.FCStd')==json.loads((OLD/'output/build_report.json').read_text())['native_sha256'],'Preserve T13 native user edits'
native=R/'cad/transom_asa_t14.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T14 GUI edits'
pose=solve(P,P['nominal_crank_angle_deg']);pivot=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(pivot-rot.multVec(pivot),rot)
src=A.openDocument(str(OLD/'cad/transom_endpoint_t13.FCStd'));items={}
for o in src.Objects:
 n=o.Label.replace(' ','_')
 if n not in meta:continue
 q=copy.deepcopy(meta[n]);q['shape']=o.Shape.copy()
 if q['group']in('housing','adapter','follower','spring'):q['shape'].Placement=nom.inverse().multiply(q['shape'].Placement)
 elif q.get('arm_moving'):q['shape'].rotate(V(0,P['cross_shaft_y'],P['cross_shaft_z']),V(1,0,0),P['nominal_crank_angle_deg'])
 # Moving lever/flex geometry is retained from mesh-independent print masters;
 # the inherited native nominal shapes remain installed reference objects.
 q['native_nominal']=o.Shape.copy();items[n]=q
A.closeDocument(src.Name)
removed={n:q for n,q in items.items()if n in ['S_metal_base','Rear_bent_hanger','Front_capture_plate','Front_capture_keeper','S_printed_left_half','S_printed_right_half','S_printed_nose_guard']or n.startswith(('T_top_','T_motor_screw_','T_bearing_screw_','T_hinge_screw_','T_hinge_washer_','T_hinge_nut_','Front_capture_M4_','Front_capture_finish_washer_','Front_capture_nut_'))}
for n in removed:items.pop(n)
box=lambda x,y,z,w,h,d:Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=(0,1,0)):return Part.makeCylinder(r,h,V(*p),V(*u))
def union(*shapes):
 s=shapes[0]
 for a in shapes[1:]:s=s.fuse(a)
 return s.removeSplitter()
def prism_x(ps,x,w):return Part.Face(Part.makePolygon([V(x,y,z)for y,z in ps+[ps[0]]])).extrude(V(w,0,0))
def slot_y(x,z,r,travel,y,h):return union(cyl(r,h,(x,y,z-travel/2)),cyl(r,h,(x,y,z+travel/2)),box(x-r,y,z-travel/2,2*r,h,travel))
def add(n,s,group='follower',note='',sku='Printed ASA',color=None,moving=None):
 assert s.isValid()and s.Volume>0,(n,'invalid shape')
 items[n]=dict(name=n,shape=s,group=group,note=note,sku=sku,color=color or([.68,.73,.72]if sku=='Printed ASA'else[.55,.59,.60]),opacity=1,spring_moving=(group=='follower')if moving is None else moving)
 return s
hardware=[]
def cap(n,x,y,z,L,axis=(0,1,0),group='follower',od=12):
 u=V(*axis);pt=V(x,y,z)
 # y/x/z locates bearing surface under the head, with washer ahead of it.
 s=cyl(2,L,tuple(pt),axis).fuse(cyl(3.5,4,tuple(pt-u*4),axis))
 add(n,s,group,'Stock M4 socket screw; length excludes head.','M4x'+str(L)+' DIN912 A2')
 add(n+'_washer',washer(od/2,2.2,1,tuple(pt),axis),group,'Stock flat bearing washer.','M4 washer '+str(od)+'OD x1')
 hardware.append(dict(name=n,quantity=1,part='M4x'+str(L)+' DIN912 A2'))
def hnut(n,x,y,z,h=5,axis=(0,1,0),group='follower'):
 s=nut(x,y,z,7,h,axis,hole=2)
 add(n,s,group,'Stock M4 locknut; nominal AF7.','M4 locknut DIN985 A2')
 hardware.append(dict(name=n,quantity=1,part='M4 locknut DIN985 A2'))
 return s
P['spring_ledge_under_y_mm']+=.4;P['spring_washer_thickness_mm']=1.6
items['Spring_top_washer'].update(shape=washer(9,3.2,1.6,(P['drawbolt_xz_mm'][0],P['spring_bottom_y_mm']+21,P['drawbolt_xz_mm'][1])),sku='DIN9021 M6 18OD x1.6',note='Larger stock spring bearing washer;raised seat retains21mm spring length.')
items['Spring_top_washer'].pop('native_nominal',None)
F=P['floor_inside_y_mm'];BACK=-180.5;FRONT=-16.;TOP=-58.;H=V(*P['rear_hinge_axis_mm']);SX,SZ=P['drawbolt_xz_mm'];SEAT=P['spring_ledge_under_y_mm']
# Rounded outer plan, thick floor and vertical continuous walls.
plan=xzface(rounded(-45,BACK,90,FRONT-BACK,3),F-10).extrude(V(0,TOP-(F-10),0))
tray=plan.cut(box(-38,F,BACK+11,76,100,FRONT-BACK-11+1))
# Rear hinge pad extends above the ordinary wall only at the hinge.
tray=tray.fuse(box(-19,TOP,BACK,38,(-55.133797478701354)-TOP,11))
# Six continuous posts connect the roof to the floor. Captive nut insertion is
# from the open interior; printed threads and thin hanging screw bosses avoided.
posts=[(x,z)for z in(-151.,-111.)for x in(-32,32)]+[(x,-82.)for x in(-35,35)]
for x,z in posts:
 tray=tray.fuse(cyl(8,TOP-F,(x,F,z)))
 tray=tray.fuse(box(min(x,-38)if x<0 else x,F,z-8,abs(38-abs(x)),TOP-F,16))
 tray=tray.cut(cyl(2.3,19,(x,TOP-19,z)))
 pocket=nut(x,TOP-10.4,z,7.4,5.4,hole=0).fuse(cyl(6.3,1.2,(x,TOP-5,z)))
 entry=box(x-9 if x>0 else x,TOP-10.4,z-6.3,9,6.6,12.6)
 tray=tray.cut(pocket.fuse(entry))
# Stock motor and bearing datums stay unchanged; bottom holes use flat washers.
for x in(-16,16):
 for z in(P['motor_mount_z_mm'],P['stock_bearing_post_centres_z_mm'][0]):
  tray=tray.cut(cyl(2.3,12,(x,F-11,z))).cut(cyl(6.25,1.1,(x,F-1,z)))
  add('ASA_recessed_seat_washer_'+str(x)+'_'+str(z),washer(6,2.2,1,(x,F-1,z)),note='Recessed steel load spreader under stock spacer;top remains at original floor datum.',sku='M4 washer 12OD x1')
 cap('ASA_motor_screw_'+str(x),x,F-11,P['motor_mount_z_mm'],25)
 cap('ASA_bearing_screw_'+str(x),x,F-13,P['stock_bearing_post_centres_z_mm'][0],20)
 for i in(0,1):add('ASA_bearing_extra_washer_'+str(x)+'_'+str(i),washer(6,2.2,1,(x,F-12+i,P['stock_bearing_post_centres_z_mm'][0])),note='Additional standard washer limits female thread insertion to4mm.',sku='M4 washer 12OD x1')
# Rear conduit: the original fitting needs its original local wall thickness.
gx,gy=P['gland_center_xy_mm'];tray=tray.cut(cyl(8.25,16,(gx,gy,BACK-1),(0,0,1)))
tray=tray.cut(cyl(15,10,(gx,gy,BACK+P['base_thickness_mm']),(0,0,1)))
# Hinge bores and 25mm overall-length flat-head screws. The former30mm
# selection left9mm beyond the nuts;25mm retains4mm without changing the joint.
for fixed in(False,True):
 yy=H.y+(9 if fixed else -9);group='adapter'if fixed else'follower'
 for x in(-9,9):
  old='T_hinge_screw_'+str(fixed)+'_'+str(x)
  s=removed[old]['shape'].copy()
  # Stock DIN7991 shape is recreated to retain the purchased hinge countersink.
  back=H.z-4.3;bolt=cyl(2,25,(x,yy,back),(0,0,1)).fuse(Part.makeCone(4,2,2,V(x,yy,back),V(0,0,1)))
  wn=washer(6,2.2,1,(x,yy,H.z-.3+11),(0,0,1));nn=nut(x,yy,H.z-.3+12,7,5,(0,0,1),2)
  if fixed:
   for sh in(bolt,wn,nn):sh.rotate(H,V(1,0,0),-3)
  add('ASA_hinge_screw_'+str(fixed)+'_'+str(x),bolt,group,'Stock flat-head hinge screw, M4x25 overall;4mm nominal projection beyond locknut.','M4x25 DIN7991 A2')
  add('ASA_hinge_washer_'+str(fixed)+'_'+str(x),wn,group,'12OD load spreader.','M4 washer 12OD x1')
  add('ASA_hinge_nut_'+str(fixed)+'_'+str(x),nn,group,'M4 locknut.','M4 locknut DIN985 A2')
  if not fixed:tray=tray.cut(cyl(2.4,14,(x,yy,BACK-1),(0,0,1)))
# The wheel remains exposed. No separate nose guard or guard-mounting holes.
tray=tray.removeSplitter();add('ASA_Main_tray',tray,note='10mm floor,7mm walls,integral roof posts and reinforced hinge wall. Structural ASA chassis.')
# Roof has a broad local spring pad; all other underside stays above the motor.
roof=xzface(rounded(-45,BACK+11.3,90,(-22.)-(BACK+11.3),3),TOP).extrude(V(0,12,0))
roof=roof.fuse(xzface(rounded(-37.7,-77,75.4,33,3),SEAT).extrude(V(0,TOP-SEAT+.1,0)))
rib=box(-37.7,SEAT-8,-53.9,75.4,8.1,9.9).cut(cyl(9.6,9,(SX,SEAT-8.1,SZ)))
roof=roof.fuse(rib)
roof=roof.cut(slot_y(SX,SZ,5.75,6,SEAT-1,20))
# 0.8mm real geometric keepout around the motor behind the spring pad.
motor_keep=cyl(19.9,23.5,(0,P['roller_center_y_mm']+7,-98.85),(0,0,1))
roof=roof.cut(motor_keep)
for x,z in posts:
 roof=roof.cut(cyl(2.3,15,(x,TOP-1,z)))
 roof=roof.cut(cyl(8.5,TOP-SEAT+.1,(x,SEAT-.1,z)))
 roof=roof.cut(box(x-8.5,SEAT-.1,z-8.5,17,TOP-SEAT+.1,17))
 cap('ASA_roof_screw_'+str(x)+'_'+str(int(z)),x,TOP+13,z,25,axis=(0,-1,0))
 hnut('ASA_roof_nut_'+str(x)+'_'+str(int(z)),x,TOP-10,z,group='follower')
 add('ASA_roof_spreader_'+str(x)+'_'+str(int(z)),washer(6,2.2,1,(x,TOP-5,z)),note='Steel washer above captive nut spreads load into ASA boss.',sku='M4 washer 12OD x1')
# Clearance to moving hinge screw tails/nuts, retaining a closed outer roof.
for x in(-9,9):roof=roof.cut(cyl(6.5,20,(x,H.y-9,BACK+10),(0,0,1)))
for x in(-9,9):
 cut=cyl(7,35,(x,H.y+9,BACK-1),(0,0,1));cut.rotate(H,V(1,0,0),-3);roof=roof.cut(cut)
for x in(-23.5,23.5):roof=roof.cut(cyl(8,9,(x,-50,-37.31)))
# Blind clearance for the two stock eye-bolt nuts/tips during housing rocking.
# These are clearance pockets,not bearing bores or pin supports.
for x in(-14.,14.):roof=roof.cut(cyl(8.5,6.5,(x,-51.35,-45.31)))
roof=roof.removeSplitter();add('ASA_Roof_bridge',roof,note='Structural screw-on roof; wide spring seat supported by both box sidewalls. Remove before motor service.')
# Two purchased WDS steel swing bolts replace both printed pin eyes.
# Supplier-dimension envelope:5mm bore,10OD eye,5mm eye thickness,
#25mm eye-centre-to-tip,14mm threaded length. Conservative5.5OD neck allowance.
# Catalog shape is simplified;neck clearance is larger than its nominal shank.
jaw=xzface(rounded(-39,-76,78,53.19,4),-43.33).extrude(V(0,12,0))
PIN_Y=-24.35;PIN_Z=-45.31;EYE_X=14.;EYE_T=5.;OUTER=EYE_X+EYE_T/2
for x in(-EYE_X,EYE_X):
 eye=cyl(5,EYE_T,(x-EYE_T/2,PIN_Y,PIN_Z),(1,0,0))
 neck=cyl(2.75,11,(x,PIN_Y-11,PIN_Z))
 stem=cyl(2.5,25,(x,PIN_Y-25,PIN_Z))
 eye=union(eye,neck,stem).cut(cyl(2.5,EYE_T+2,(x-EYE_T/2-1,PIN_Y,PIN_Z),(1,0,0))).removeSplitter()
 add('ASA_metal_eye_'+str(x),eye,'adapter','Stock WDS611-2005 high-tensile black-finished steel swing bolt;5mm eye,10OD,5mm eye thickness,M5;25mm eye-center-to-tip,14mm thread. Simplified catalog envelope with conservative neck allowance.','WDS611-2005')
 # Free-running stem and neck;no printed pin bore or threaded ASA.
 jaw=jaw.cut(cyl(2.8,15,(x,-44,PIN_Z))).cut(cyl(3.25,5.5,(x,-36.33,PIN_Z)))
 jaw=jaw.cut(cyl(7.7,1.3,(x,-43.43,PIN_Z)))
 add('ASA_eye_washer_'+str(x),washer(7.5,2.65,1.2,(x,-43.33,PIN_Z)),'adapter','Stock15ODx1.2 washer recessed1.2mm into jaw underside;transfers eye-bolt tension into thick plate.','DIN9021 M5 15OD x1.2')
 add('ASA_eye_nut_'+str(x),nut(x,-47.33,PIN_Z,8,4,hole=2.5),'adapter','M5 plain nut with metal-only threadlocker;adjust to seat jaw under yoke;2.02mm nominal thread projection. Not a printed thread.','DIN934 M5 A2')
#35mm shoulder spans the33mm outside-to-outside eye envelope with2mm total
# axial freedom. Nut seats on metal shoulder,never squeezes printed material.
pin=cyl(2.5,35,(-17.5,PIN_Y,PIN_Z),(1,0,0)).fuse(cyl(4.5,4,(-21.5,PIN_Y,PIN_Z),(1,0,0))).fuse(cyl(2,5,(17.5,PIN_Y,PIN_Z),(1,0,0)))
add('ASA_yoke_crosspin',pin,'adapter','Stock5mm shoulder x35mm;M4x0.7x5 threaded end;head9ODx4. Smooth shoulder takes yoke and stock eye contact,not threads.','McMaster92981A911')
add('ASA_crosspin_nut',nut(17.5,PIN_Y,PIN_Z,7,3.2,(1,0,0),2),'adapter','M4 plain nut seats on steel shoulder;retain with medium-strength threadlocker.1.8mm thread beyond nut.','DIN934 M4 A2')
# Independent Hall foot on a printed boss outside the left cheek. The sensor
# pocket stays fixed;its attachment no longer shares a front-clamp screw.
HX,HZ=-30.,-32.
jaw=jaw.fuse(cyl(7,13.18,(HX,-31.33,HZ)))
jaw=jaw.cut(cyl(2.3,31,(HX,-44,HZ)))
pocket=nut(HX,-40.55,HZ,7.4,5.4,hole=0).fuse(cyl(6.3,1.2,(HX,-35.15,HZ)))
entry=box(-40,-40.55,HZ-6.3,10,6.6,12.6)
jaw=jaw.cut(pocket.fuse(entry))
cap('ASA_pickup_screw',HX,-14.15,HZ,30,axis=(0,-1,0),group='adapter')
hnut('ASA_pickup_nut',HX,-40.15,HZ,group='adapter')
add('ASA_pickup_spreader',washer(6,2.2,1,(HX,-35.15,HZ)),'adapter','Steel washer above captive nut spreads Hall-foot fixing load.','M4 washer 12OD x1')
jaw=jaw.cut(slot_y(SX,SZ,2.75,6,-45,18)).removeSplitter()
add('ASA_Front_jaw',jaw,'adapter','12mm ASA lower jaw with two bolted-on stock steel eyes and35mm smooth cross-pin. No printed pin holders or pin bores.')
for n in ['Front_slot_bottom_washer','Front_slot_jamnut']:
 items[n]['shape'].translate(V(0,-8.825,0));items[n].pop('native_nominal',None)
carrier=items['Hall_carrier_ASA']['shape']
carrier=carrier.cut(box(-40,-26,-50,25,7.85,25)).cut(box(-25.3,-18.15,-50,10.3,6.15,25))
carrier=carrier.fuse(box(-36,-18.15,-44,10.7,3,16)).cut(cyl(2.3,5,(HX,-19,HZ))).removeSplitter()
items['Hall_carrier_ASA'].update(shape=carrier,note='Independent foot on ASA jaw boss outside cross-pin cheek;Hall sensor and magnet positions unchanged.')
items['Hall_carrier_ASA'].pop('native_nominal',None)
for n in ['Pickup_washer_-22','Pickup_nut_-22']:items.pop(n)
# Rear saddle and hinge pad: thick compression seats with no thin bent sheet.
hanger=box(-33,-25.5,-176.5,66,12,27.5).fuse(box(-12,-25.5,-176.5,24,19,27.5)).cut(cyl(13.7,30,(0,0,-177.5),(0,0,1)))
pad=box(-22,H.y+3.8,H.z-.3,44,24,11);pad.rotate(H,V(1,0,0),-3);hanger=hanger.fuse(pad)
for x in(-27,19):hanger=hanger.fuse(prism_x([(-42,-176),(-25.5,-156),(-25.5,-176)],x,8))
for x in(-17.4625,17.4625):
 hanger=hanger.cut(cyl(3.65,20,(x,-29,-163.5)))
 hanger=hanger.cut(cyl(10,30,(x,-55,-163.5)))
 # The second cut stops at the bottom plate face, preserving the full saddle.
 # Restore the upper seat around the through-hole.
 seat=box(x-11,-25.5,-174.5,22,12,24).cut(cyl(3.65,14,(x,-26,-163.5)))
 hanger=hanger.fuse(seat)
 items['Rear_U_nut_'+str(x)]['shape'].translate(V(0,-10.425,0));items['Rear_U_nut_'+str(x)].pop('native_nominal',None)
 add('ASA_U_washer_'+str(x),washer(9,3.4,1.6,(x,-27.1,-163.5)),'adapter','Wide stock M6 washer under the ASA saddle.','DIN9021 M6 18OD x1.6')
for x in(-9,9):
 cut=cyl(2.4,16,(x,H.y+9,H.z-1),(0,0,1));cut.rotate(H,V(1,0,0),-3);hanger=hanger.cut(cut)
hanger=hanger.removeSplitter();add('ASA_Rear_hanger',hanger,'adapter','12mm ASA saddle with27.4mm concave tube seat and11mm hinge pad,with side gussets; stock U-bolt and hinge retained.')
# Preserve original spring physics and working hardware datums.
P.update(revision='T14 — printed ASA structural box',status='T14 digital working-prototype design;physical commissioning required',body_floor_mm=10,print_material='ASA',custom_CNC_parts=0,custom_metal_parts=0,base_thickness_mm=10,body_wall_mm=7,body_width_mm=90,body_length_mm=164.5,asa_wheel_guard=False,box_roof_thickness_mm=12,cover_architecture='Structural ASA roof with six M4 screws and captive nuts; exposed wheel, no nose guard',spring_architecture='Stock coil bears on local roof pad; bridge carries load to both sidewalls',front_keeper_architecture='Two stock WDS steel eyes bolted through ASA flat jaw;35mm smooth5mm shoulder cross-pin',physical_validation=False,asa_floor_inside_y_mm=F,asa_roof_posts=posts,asa_print_bed_mm=[200,200],asa_roof_gap_mm=.3,asa_rear_saddle_radius_mm=13.7,asa_crosspin_xyz_mm=[0,PIN_Y,PIN_Z],asa_crosspin_bore_y_mm=PIN_Y,asa_crosspin_shoulder_mm=[5,35],asa_crosspin_thread_mm=[4,5],asa_front_eye_centres_x_mm=[-EYE_X,EYE_X],asa_front_eye_thickness_mm=EYE_T,asa_front_eye_outer_x_mm=OUTER,asa_front_eye_bore_mm=5,asa_eye_roof_pocket_bottom_y_mm=-51.35,asa_roof_front_rib_depth_mm=8,asa_pickup_mount_xz_mm=[HX,HZ],asa_collision_threshold_mm3=.025)
for stack in P['drive_mount_stacks']:
 stack.update(base_thickness_mm=10,washer_thickness_mm=1 if stack['part']=='Motor_clamp_37'else 3,screw_length_mm=25 if stack['part']=='Motor_clamp_37'else 20,thread_insertion_mm=4,head_style='DIN912 socket cap with flat washer;length under head')
P.update(motor_architecture='Stock37mm clamp,10mm spacers,M4x25 socket cap with1mm washer;4mm engagement',bearing_architecture='Stock cartridge in bought32mm clamp,3mm spacers,M4x20 socket cap with3x1mm washers;4mm engagement',main_screw='M4 DIN912 and DIN7991 stock screws with steel nuts/washers',head_conduit_location='One rear entry through4.7498mm local ASA seat in11mm rear wall',front_capture_note='Stock WDS steel eye bolts and5mmx35mm shoulder cross-pin on ASA flat jaw;no printed pin supports',cover_fasteners_xz_mm=posts)
# Export exact neutral print masters, their bed-ready orientations and native
# installed assembly. Limit collars use their already-validated T13 masters.
masters={'ASA_Main_tray':('01_chassis',90,'x'),'ASA_Roof_bridge':('02_roof',-90,'x'),'ASA_Front_jaw':('04_front_jaw',90,'x'),'ASA_Rear_hanger':('05_rear_hanger',90,'y'),'Hall_carrier_ASA':('06_pickup_bracket',90,'y')}
for obsolete in('03_nose.stl','03_nose.step','03_nose_installed.step'):
 (R/'print'/obsolete).unlink(missing_ok=True)
print_rows=[]
for n,(file,angle,axis)in masters.items():
 sh=items[n]['shape'];assert sh.isValid()and len(sh.Solids)==1,(n,len(sh.Solids))
 sh.exportStep(str(R/'print'/(file+'_installed.step')))
 pr=sh.copy();pr.rotate(V(),V(1,0,0)if axis=='x'else V(0,1,0),angle);bounds=pr.optimalBoundingBox(False);pr.translate(V(-bounds.XMin,-bounds.YMin,-bounds.ZMin))
 pr.exportStep(str(R/'print'/(file+'.step')))
 mesh=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.12,Relative=False);mesh.write(str(R/'print'/(file+'.stl')))
 bounds=pr.optimalBoundingBox(False);dims=[bounds.XLength,bounds.YLength,bounds.ZLength]
 print_rows.append(dict(name=n,file=file,quantity=1,dimensions_mm=dims,volume_mm3=sh.Volume,rotation_axis=axis,rotation_deg=angle))
for key in('A','B'):
 for ext in('step','stl'):shutil.copyfile(OLD/'print'/('Collar_half_'+key+'.'+ext),R/'print'/('07_collar_'+key+'.'+ext))
 print_rows.append(dict(name='LIMIT_collar_half_'+key,file='07_collar_'+key,quantity=1,dimensions_mm=P['print_dimensions_mm'][key],inherited=True))
# Keep the source capsule print; eight are needed for the existing Hall pickup.
capdir=ROOT/'controls/thread-m5/encoder/print'
for ext in('step','stl'):shutil.copyfile(capdir/('Magnet_capsule_ASA.'+ext),R/'print'/('08_magnet_capsule.'+ext))
print('PRINT_MASTERS',json.dumps(print_rows),flush=True)
# Native assembly and meshes. Imported dynamic lever/flex native shapes remain
# at nominal position; mesh metadata preserves established runtime transforms.
doc=A.newDocument('TransomASABoxT14');obs=[];parts=[]
for n,q in items.items():
 sh=q['shape'].copy()
 if q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 elif 'native_nominal'in q:sh=q['native_nominal']
 ob=doc.addObject('PartDesign::Feature',n);ob.Label=n.replace('_',' ');ob.Shape=sh
 for k,v in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=q.get('spring_moving',False)
 ob.addProperty('App::PropertyBool','BarMoving');ob.BarMoving=q.get('arm_moving',False);obs.append(ob)
 if n in meta and n not in masters and 'native_nominal'in q:
  part=copy.deepcopy(meta[n])
 else:
  me=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
  part={k:q[k]for k in ['name','group','color','opacity','note','sku','spring_moving']}|dict(vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs])
 parts.append(part)
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_asa_t14.step'))
for name,shape in [('ASA_Main_tray_cutaway',tray.cut(box(-46,F+3,BACK+11,24,TOP-F+3,FRONT-BACK-10))),('ASA_Roof_cutaway',roof.common(box(-46,SEAT-1,-77,92,30,33)))]:
 me=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
 parts.append(dict(name=name,group='follower',sku='Display-only section',note='Section of actual print master for viewing; not a printable extra part.',color=[.68,.73,.72],opacity=1,spring_moving=True,vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))

P['asa_prints']=print_rows
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T14',native_sha256=sha(native),source_hashes=source_hashes,custom_parts=list(masters),print_parts=print_rows,removed_names=list(removed),hardware=hardware,physical_validation=False,passed=False)
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(sha(ROOT/p)==h for p,h in source_hashes.items())
print('T14_EXPORTED',len(obs),'objects',flush=True)
