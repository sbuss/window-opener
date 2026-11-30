"""T15 overlay of the saved T14: ordinary drilled stock metal and open pickup."""
from pathlib import Path
import sys,json,hashlib,copy,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1]
OLD=ROOT/'revisions/rev-t14-asa-box';V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
sys.path.insert(0,str(ROOT/'revisions/rev-t9-value-drive/cad'));from geometry import washer,nut,rod,xzface,rounded
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_paths=[OLD/'cad/transom_asa_t14.FCStd',OLD/'cad/transom_asa_t14.step',OLD/'output/model_data.json']+list((OLD/'print').glob('*.stl'))
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in source_paths}
assert sha(OLD/'cad/transom_asa_t14.FCStd')==json.loads((OLD/'output/build_report.json').read_text())['native_sha256'],'Preserve native edits'
native=R/'cad/transom_t15.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T15 native edits'
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);meta={q['name']:q for q in D['parts']}
po=solve(P,P['nominal_crank_angle_deg']);pivot=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(pivot-rot.multVec(pivot),rot)
src=A.openDocument(str(OLD/'cad/transom_asa_t14.FCStd'));items={}
for o in src.Objects:
 n=o.Label.replace(' ','_')
 if n not in meta:continue
 q=copy.deepcopy(meta[n]);q['shape']=o.Shape.copy();q['native_nominal']=o.Shape.copy()
 if q['group']in('housing','adapter','follower','spring'):q['shape'].Placement=nom.inverse().multiply(q['shape'].Placement)
 items[n]=q
A.closeDocument(src.Name)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=(0,1,0)):return Part.makeCylinder(r,h,V(*p),V(*u))
def add(n,s,group='adapter',sku='Printed ASA',note='',moving=False):
 assert s.isValid()and len(s.Solids)==1,(n,'invalid')
 items[n]=dict(name=n,shape=s.removeSplitter(),group=group,sku=sku,note=note,color=[.24,.55,.68]if sku=='Printed ASA'else[.73,.76,.79],opacity=1,spring_moving=moving)
def change(n,s,**kw):
 items[n].update(shape=s,**kw);items[n].pop('native_nominal',None)
removed=['ASA_Front_jaw','ASA_Rear_hanger','Hall_carrier_ASA','ASA_pickup_screw','ASA_pickup_screw_washer','ASA_pickup_nut','ASA_pickup_spreader']
for n in removed:items.pop(n)
# Front plate: retain the compression heel contact against the yoke. Dropping
# this surface below the yoke would silently remove the moment reaction.
T=3.175;FTOP=-31.33;FBOT=FTOP-T;SX,SZ=P['drawbolt_xz_mm']
front=box(-26,FBOT,-76,50.8,T,53.975)
for x in(-14.,14.):
 front=front.cut(cyl(3.25,5,(x,FBOT-1,-45.31)))
 add('Stock_front_spacer_'+str(x),washer(4,3,8,(x,FBOT-8,-45.31)),sku='goBILDA1521-0008-0080',note='Stock 6ID x8OD x8mm steel spacer; clears the eye neck.')
 change('ASA_eye_washer_'+str(x),washer(7.5,2.65,1.2,(x,FBOT-9.2,-45.31)))
 change('ASA_eye_nut_'+str(x),nut(x,FBOT-13.2,-45.31,8,4,hole=2.5))
# Rounded adjustment slot, ordinary drilling and hand filing; no tapped holes.
slot=cyl(2.75,5,(SX,FBOT-1,SZ-3)).fuse(cyl(2.75,5,(SX,FBOT-1,SZ+3))).fuse(box(SX-2.75,FBOT-1,SZ-3,5.5,5,6))
front=front.cut(slot)
add('Stock_front_plate',front,sku='OnlineMetals4808 cut53.975mm and drill',note='50.8 x53.975 x3.175mm 1018 stock flat bar. Four drilled positions including a hand-filed drawbolt slot. Deburr and coat.')
# Move only the underside drawbolt lock hardware to the thin plate underside.
for n in ['Front_slot_bottom_washer','Front_slot_jamnut']:
 sh=items[n]['shape'].copy();sh.translate(V(0,12-T,0));change(n,sh)
from thin_lid import apply as apply_thin_lid
apply_thin_lid(A,Part,P,items,add,change,box,cyl,washer,nut,xzface,rounded)
# Put the Hall sensor directly on the structural roof edge at the bottom of
# the magnet circle. No arm, pickup bracket or attachment screws.
roof=items['ASA_Roof_bridge']['shape'].copy()
roof=roof.fuse(box(-4,P['body_roof_seat_y_mm'],-22,8,3,1.87)).removeSplitter()
change('ASA_Roof_bridge',roof,note='3mm nonstructural lid with integral edge Hall pad;separate stock steel spring crossbar;two shared screws and rear tongues.')
sensor=items['DRV5033_body_envelope']['shape'].copy()
sensor.translate(V(48,-51.338,1.8))
change('DRV5033_body_envelope',sensor,group='follower',spring_moving=True,note='Hall pickup bonded to integral roof-edge pad;0.2mm adhesive gap;3.3mm nominal case-to-bare-magnet axial gap.')
cap=box(-2.5,-70,-37,5,7,3.2)
change('Head_100nF_envelope',cap,group='follower',spring_moving=True,note='Decoupling capacitor bonded/potted inside housing;wires enter around the exposed front edge.')
for n in list(items):
 if n.startswith('Magnet_capsule'):items.pop(n);removed.append(n)
 elif n.startswith('N802_magnet'):
  sh=items[n]['shape'].copy();c=sh.CenterOfMass;v=V(c.x,c.y,0);v.normalize();sh.translate(v*2.7+V(0,0,.9));change(n,sh,note='Bare4x3mm magnet at50.7mm radius,bonded to existing pulley face with0.2mm adhesive allowance. No printed capsule.')
# Three sleeved Hall leads follow the exposed front edge, then turn into
# the existing open interior. No roof hole or separate cable gland.
for i in(-1,0,1):
 pts=[V(i,-52.5,-19.1),V(i,-55.5,-19.1),V(i,-67,-19.1),V(i,-67,-32.9)]
 wire=rod(pts[0],pts[1],.35)
 for a,b in zip(pts[1:-1],pts[2:]):wire=wire.fuse(rod(a,b,.35))
 add('Hall_lead_'+str(i),wire,'follower','Sleeved Hall lead',note='0.7mm lead envelope around front edge to interior decoupling capacitor;strain relief required.',moving=True)
# Rear L-angle. Its two legs are in stock 90 degree relationship. Square the
# fixed hinge leaf, leaving the pin and moving leaf exactly unchanged.
H=V(*P['rear_hinge_axis_mm']);Z=H.z-.3;Y=-13.5;LEG=38.1
rear=box(-25.4,Y-T,Z,50.8,T,LEG).fuse(box(-25.4,Y-LEG,Z,50.8,LEG,T))
# A conservative internal-root fill bounds the rolled-angle fillet.
root=box(-25.4,Y-T-3.175,Z+T,50.8,3.175,3.175)
root=root.cut(cyl(3.175,52,(-26,Y-T-3.175,Z+T+3.175),(1,0,0)))
rear=rear.fuse(root)
# Trim4.47mm from the free vertical-leg edge, preserving5mm edge distance
# below the fixed-leaf holes and clearing the stock hinge barrel.
rear=rear.cut(box(-26,Y-LEG-1,Z-1,52,(H.y+4)-(Y-LEG)+1,T+2))
for x in(-17.4625,17.4625):rear=rear.cut(cyl(3.65,6,(x,Y-T-1,-163.5)))
for x in(-9,9):rear=rear.cut(cyl(2.4,6,(x,H.y+9,Z-1),(0,0,1)))
add('Stock_rear_angle',rear,sku='OnlineMetals9911 cut50.8mm and drill',note='38.1 x38.1 x3.175mm stock steel L-angle x50.8mm long. Four clearance holes and4.47mm trimmed from vertical free edge for hinge-barrel clearance. No printed saddle/gussets.')
for n in ['Stock_rear_hinge_fixed_leaf']:
 sh=items[n]['shape'].copy();sh.rotate(H,V(1,0,0),3);change(n,sh)
for x in(-9,9):
 stem='True_'+str(x);yy=H.y+9;back=H.z-4.3
 bolt=cyl(2,16,(x,yy,back),(0,0,1)).fuse(Part.makeCone(4,2,2,V(x,yy,back),V(0,0,1)))
 change('ASA_hinge_screw_'+stem,bolt,sku='M4x16 DIN7991 A2',note='Shortened fixed-leaf screw for3.175mm steel angle;16mm overall.')
 change('ASA_hinge_washer_'+stem,washer(6,2.2,1,(x,yy,Z+T),(0,0,1)))
 change('ASA_hinge_nut_'+stem,nut(x,yy,Z+T+1,7,5,(0,0,1),2))
for x in(-17.4625,17.4625):
 add('Stock_rear_spacer_'+str(x),washer(5,4,8,(x,Y-T-8,-163.5)),sku='goBILDA1522-0010-0080',note='8IDx10ODx8mm stock spacer clears6.35mm U-bolt. No printed structural spacer.')
 change('ASA_U_washer_'+str(x),washer(9,3.4,1.6,(x,Y-T-9.6,-163.5)))
 sh=items['Rear_U_nut_'+str(x)]['shape'].copy();sh.translate(V(0,.625,0));change('Rear_U_nut_'+str(x),sh)
P.pop('asa_pickup_mount_xz_mm',None);P.pop('asa_rear_saddle_radius_mm',None)
P.update(revision='T15.1 — thin lid and two screws',status='T15.1 digital prototype;physical commissioning required',front_capture_note='3.175mm stock drilled steel plate with retained steel eyes and shoulder pin',custom_metal_parts=3,
 front_mount_material='1018 steel3.175mm',front_mount_stock_size_mm=[50.8,53.975,T],
 rear_mount_material='A36 steel3.175mm',rear_mount_stock_size_mm=[38.1,38.1,50.8,T],
 rear_hinge_fixed_tilt_deg=0,hinge_nominal_open_deg=180,
 front_keeper_architecture='Stock steel flat bar drilled;stock eyes,pin,8mm metal spacers',
 pickup_mount='Integral housing edge',pickup_radius_mm=50.7,pickup_bond_gap_mm=.2,pickup_bare_magnet_case_gap_mm=3.3,pickup_pulse_count=8,
 print_architecture='Four ASA prints;housing-edge Hall sensor;stock drilled steel front plate and rear L-angle',
 physical_validation=False)
masters={'ASA_Main_tray':('01_chassis',90,'x'),'ASA_Roof_bridge':('02_roof',-90,'x'),}
print_rows=[]
for f in(R/'print').glob('06_pickup_bracket*'):f.unlink()
for n,(file,angle,axis)in masters.items():
 sh=items[n]['shape'];sh.exportStep(str(R/'print'/(file+'_installed.step')))
 pr=sh.copy();pr.rotate(V(),V(1,0,0),angle);b=pr.optimalBoundingBox(False);pr.translate(V(-b.XMin,-b.YMin,-b.ZMin))
 pr.exportStep(str(R/'print'/(file+'.step')));MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.12,Relative=False).write(str(R/'print'/(file+'.stl')))
 b=pr.optimalBoundingBox(False);print_rows.append(dict(name=n,file=file,quantity=1,dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=sh.Volume,rotation_axis=axis,rotation_deg=angle))
for key in('A','B'):
 n='LIMIT_collar_half_'+key;sh=items[n]['shape'].copy()
 # Undo nominal bar pose before exporting the existing collar print master.
 sh=Part.read(str(OLD/'print'/('07_collar_'+key+'.step')))
 sh.exportStep(str(R/'print'/('07_collar_'+key+'_installed.step')))
 pr=sh.copy();pr.rotate(V(),V(0,1,0),90);b=pr.optimalBoundingBox(False);pr.translate(V(-b.XMin,-b.YMin,-b.ZMin))
 pr.exportStep(str(R/'print'/('07_collar_'+key+'.step')));MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.12,Relative=False).write(str(R/'print'/('07_collar_'+key+'.stl')))
 b=pr.optimalBoundingBox(False);print_rows.append(dict(name=n,file='07_collar_'+key,quantity=1,dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=sh.Volume,inherited=True))
for n in('Stock_front_plate','Stock_rear_angle','Stock_spring_crossbar'):items[n]['shape'].exportStep(str(R/'templates'/(n+'.step')))
# Native installed assembly; retained dynamic metadata remains immutable.
doc=A.newDocument('TransomT15');obs=[];parts=[]
for n,q in items.items():
 sh=q['shape'].copy()
 if q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 elif 'native_nominal'in q:sh=q['native_nominal']
 ob=doc.addObject('PartDesign::Feature',n);ob.Label=n.replace('_',' ');ob.Shape=sh
 for k,val in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,val)
 for k,val in [('SpringMoving',q.get('spring_moving',False)),('BarMoving',q.get('arm_moving',False))]:ob.addProperty('App::PropertyBool',k);setattr(ob,k,val)
 obs.append(ob)
 if 'native_nominal'in q:part=copy.deepcopy(meta[n])
 else:
  me=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
  part={k:q[k]for k in ['name','group','sku','note','color','opacity','spring_moving']}|dict(vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs])
 parts.append(part)
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_t15.step'))
# Tray section remains valid;roof section retains the load bridge and new pad.
F=P['floor_inside_y_mm'];tray=items['ASA_Main_tray']['shape'];cut=tray.cut(box(-46,F+3,-169.5,24,P['body_roof_seat_y_mm']-F+3,154.5))
me=MeshPart.meshFromShape(Shape=cut,LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
parts.append(dict(name='ASA_Main_tray_cutaway',group='follower',sku='Display-only section',note='Current chassis section;not a print part',color=[.24,.55,.68],opacity=1,spring_moving=True,vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
cut=roof.common(box(-46,-72,-77,92,30,57))
me=MeshPart.meshFromShape(Shape=cut,LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
parts.append(dict(name='ASA_Roof_cutaway',group='follower',sku='Display-only section',note='Section of current roof;not a print part',color=[.24,.55,.68],opacity=1,spring_moving=True,vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
P['asa_prints']=print_rows
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T15.1',native_sha256=sha(native),source_hashes=source_hashes,custom_parts=list(masters)+['Stock_front_plate','Stock_rear_angle','Stock_spring_crossbar','DRV5033_body_envelope','Head_100nF_envelope']+['Hall_lead_'+str(i)for i in(-1,0,1)]+[n for n in items if n.startswith('Bridge_')],print_parts=print_rows,removed_names=removed,physical_validation=False,passed=False)
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(sha(ROOT/p)==h for p,h in source_hashes.items())
print('T15_EXPORTED',len(obs),'objects',flush=True)
