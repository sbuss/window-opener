"""S: formed metal load chassis; independent printable ASA shell and lid.
Read-only R2 baseline; all coordinates are housing-local millimetres.
"""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
from geometry import V,cyl,rod,poly,rounded,xzface,nut,washer,spring_parts
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];OLD=ROOT/'revisions/rev-r2-stock-shaft'
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
baseline=OLD/'cad/transom_hanger_rev_r2.FCStd'
SHA='4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
D=json.loads((OLD/'output/model_data.json').read_text());P=D['parameters'].copy()
CY=P['roller_center_y_mm'];F=CY-27;t=.187*25.4;ri=.250*25.4;K=.43
P.update(revision='T2 — countersunk assembly hardware,stock floor bearing',status='Checked digital prototype; supplier preflight and physical commissioning required',
 base_thickness_mm=t,base_inside_radius_mm=ri,base_K_factor=K,
 drawbolt_xz_mm=[-18,-56],drawbolt_head_seat_y_mm=-27,spring_slot_travel_mm=6,spring_slot_z_range_mm=[-59,-53],spring_ledge_under_y_mm=-64,spring_bottom_y_mm=-87.7,
 shell_wall_mm=3,print_material='ASA',temperature_design_target_C=(150-32)*5/9,
 spring_architecture='Coil pushes directly on formed metal shelf; plastic lid carries no spring load',
 motor_architecture='Base mounted with purchased 10mm spacers; no lid-mounted motor',
 head_conduit_location='One rear entry through metal flange at X=-16,Y=-94; ASA cover clearance27mm',gland_center_xy_mm=[-16,-94],conduit_local_wall_mm=t,conduit_mount_rear_z_mm=-165.5,conduit_shell_clearance_diameter_mm=27,
 rear_hinge_axis_mm=[0,-52.5,-165.2],rear_hinge_sku='GN237-AL-30-30-A-EL',rear_spacer_mm=4,coupling_axle_insertion_mm=11,coupling_shaft_gap_mm=1.5,main_screw='M4x20 DIN7991 A2',spring_screw='M5x70 DIN7991 A2',custom_CNC_parts=0,body_width_mm=77.5,shell_outer_width_mm=86.5,shell_outer_length_mm=204.5,drawbolt_cover_hole_mm=9.5)
pose=solve(P,P['nominal_crank_angle_deg']);a=V(*pose['A']);rt=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomHybridRevT2');items=[]
meta={q['name']:q for q in D['parts']}
def add(name,sh,role='follower',moving=True,sku='',note='',color=(.70,.74,.76)):
 assert sh.isValid() and sh.Volume>0,(name,sh.isValid(),sh.Volume)
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=sh
 for key,val in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:ob.addProperty('App::PropertyString',key);setattr(ob,key,val)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=moving
 items.append(dict(name=name,base=sh,group=role,spring_moving=moving,sku=sku,note=note,color=color,opacity=1,ob=ob));return sh
def finish_washer(sku,seat,outward):
 sh=Part.read(str(R/'research'/(sku+'.step')))
 height=2.5 if sku=='WFNSH4SS' else 3
 sh.translate(V(0,0,height));sh.Placement=A.Placement(V(*seat),A.Rotation(V(0,0,1),V(*outward))).multiply(sh.Placement)
 return sh

def flat_screw(radius,length,face,direction):
 # 90-degree head envelope,full overall length includes its head.
 axis=V(*direction);pt=V(*face)
 sh=cyl(radius,length,face,direction).fuse(Part.makeCone(2*radius,radius,radius,pt,axis))
 af=2.5 if radius==2 else 3.;rr=af/math.sqrt(3)
 pts=[V(rr*math.cos(i*math.pi/3),rr*math.sin(i*math.pi/3),-.01) for i in range(6)]
 recess=Part.Face(Part.Wire(Part.makePolygon(pts+[pts[0]]).Edges)).extrude(V(0,0,1.21))
 recess.Placement=A.Placement(pt,A.Rotation(V(0,0,1),axis))
 return sh.cut(recess)
skip=('Machined_','Q_cover_','R_cover_','Q_drive_','Front_drawbolt','Front_capture_plate','Spring_','Front_compression_spring','Hinge_moving_','Rear_bent_hanger','Access_hole_plug','Stock_rear_hinge','Hinge_fixed_','Front_capture_M4_','Front_capture_nut_','Rear_inner_race_spacer')
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 n=ob.Label.replace(' ','_')
 if n.startswith(skip):continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 if n.startswith('Conduit_'):
  # R2's rear-facing stock fitting stays rear-facing; offset clear of motor.
  sh.translate(V(-16,6,t-3 if n=='Conduit_entry_locknut' else 0))
 if ob.Role=='dynamic':q=dict(sku='existing linkage',note='Preserved existing linkage',color=(.57,.59,.55))
 else:q=meta[n].copy()
 if n.startswith('Conduit_'):q['note']='Rear metal-mounted entry:4.7498mm flange,1.5mm seal,3.5mm defined nut;27mm ASA clearance. Nominal thread projection1.2502mm. Route wires around motor;see rear_entry_checks.json.'
 add(n,sh,ob.Role,ob.SpringMoving,q['sku'],q['note'],q['color'])
A.closeDocument(src.Name)

# Constant-thickness sheet body: floor, two low side flanges, rear hinge
# flange, and one local return on the left carrying the spring washer.
xl=-40+ri+t;xr=37.5-ri-t;zr=-165.5+ri+t;zf=-18;yc=F+ri
def box(x,y,z,dx,dy,dz):return Part.makeBox(dx,dy,dz,V(x,y,z))
def annulus_sector(center,r0,r1,a0,a1,axis,length):
 # Cross-section in XY, then put its local Z extrusion on the bend axis.
 def pt(r,a):return V(r*math.cos(a),r*math.sin(a),0)
 es=[Part.Arc(pt(r1,a0),pt(r1,(a0+a1)/2),pt(r1,a1)).toShape(),Part.makeLine(pt(r1,a1),pt(r0,a1)),Part.Arc(pt(r0,a1),pt(r0,(a0+a1)/2),pt(r0,a0)).toShape(),Part.makeLine(pt(r0,a0),pt(r1,a0))]
 sh=Part.Face(Part.Wire(es)).extrude(V(0,0,length));sh.Placement=A.Placement(V(*center),A.Rotation(V(0,0,1),V(*axis)));return sh
floor=box(xl,F-t,zr,xr-xl,t,zf-zr)
left=annulus_sector((xl,yc,zr+6),ri,ri+t,math.pi,1.5*math.pi,(0,0,1),zf-zr-6)
right=annulus_sector((xr,yc,zr+6),ri,ri+t,-math.pi/2,0,(0,0,1),zf-zr-6)
left=left.fuse(box(-40,yc,zr+6,t,-82-yc,zf-zr-6))
right=right.fuse(box(37.5-t,yc,zr+6,t,-82-yc,zf-zr-6))
# Rear bend section maps local X to global Z and local Z to -global X.
rear=annulus_sector((xr,yc,zr),ri,ri+t,math.pi,1.5*math.pi,(-1,0,0),xr-xl)
# Rotation above maps local X to global +Z; direction verified by bounds.
rear=rear.fuse(box(xl,yc,-165.5,xr-xl,-56.5-yc,t))
ledge_y=P['spring_ledge_under_y_mm'];shelf_cy=ledge_y-ri
left=left.fuse(box(-40,-82,-78,t,shelf_cy+82,42))
shelf_bend=annulus_sector((xl,shelf_cy,-78),ri,ri+t,math.pi/2,math.pi,(0,0,1),42)
shelf=box(xl,ledge_y,-78,-5-xl,t,42)
base=floor.fuse(left).fuse(right).fuse(rear).fuse(shelf_bend).fuse(shelf)
for xx in (-9,9):base=base.cut(cyl(2.4,12,(xx,-61.5,-170)))
base=base.cut(cyl(8.25,15,(-16,-94,-170)))
x,z=P['drawbolt_xz_mm']
def spring_slot(w,y,h):return xzface(rounded(x-w/2,z-3-w/2,w,6+w,w/2),y).extrude(V(0,h,0))
base=base.cut(spring_slot(8.5,-75,20))
mounts=[]
for label,zz,h,L,part in [('motor',-85.85,10,20,'Motor_clamp_88'),('bearing',-29.7,3,12,'Stock_bearing_floor_clamp')]:
 for xx in (-16,16):
  base=base.cut(cyl(2.4,15,(xx,F-10,zz),(0,1,0)))
  base=base.cut(Part.makeCone(4.1,2.4,1.7,V(xx,F-t,zz),V(0,1,0)))
  add('T_'+label+'_spacer_'+str(xx),washer(3,2,h,(xx,F,zz)),sku=f'1502-0006-{h*10:04d}',note='Purchased metal spacer under stock mounting foot.')
  seat=F-t+.1
  add('T_'+label+'_screw_'+str(xx),flat_screw(2,L,(xx,seat,zz),(0,1,0)),sku=f'M4x{L} DIN7991 A2')
  mounts.append(dict(part=part,x=xx,z=zz,spacer_mm=h,screw_length_mm=L,head_recess_mm=.1,thread_insertion_mm=L-t-h+.1))
add('Rear_inner_race_spacer',washer(4,3.05,4,(0,CY,-41.85),(0,0,1)),sku='1521-0008-0040',note='4mm spacer;0.15mm rear inner-ring clearance. Motor/coupling return2mm forward;11mm axle grip.')
# Ordinary M4 nut limiters retain the metal-only shell clamping stack.
for zz in (-120,-65):
 base=base.cut(cyl(2.4,15,(0,F-10,zz),(0,1,0)))
 back=F-t-3.2;head=back-2.5
 add('T_shell_limiter_nut_'+str(zz),nut(0,F-t,zz,7,3.2,(0,-1,0),2),sku='DIN934 M4 A2')
 add('T_shell_screw_'+str(zz),flat_screw(2,20,(0,head,zz),(0,1,0)),sku='M4x20 DIN7991 A2')
 add('T_shell_finish_washer_'+str(zz),finish_washer('WFNSH4SS',(0,back,zz),(0,-1,0)),sku='WFNSH4SS',note='Stock solid11OD finishing washer. Back seats on metal limiter nut;ASA web remains loose.')
 add('T_shell_nut_'+str(zz),nut(0,F,zz,7,3.2,hole=2),sku='DIN934 M4 A2')
base=base.removeSplitter();assert len(base.Solids)==1,('base',len(base.Solids))

# Existing rear hanger is re-formed using SCS's .125-inch304 bend table.
# Its tube/hinge hardpoints stay unchanged;only the circular bend development changes.
ht=3.175;hri=.150*25.4;hk=.38;H=V(*P['rear_hinge_axis_mm']);tilt=math.radians(3);turn=math.radians(93)
normal=(math.cos(tilt),math.sin(tilt));ym=-P['tube_od']/2-ht/2
corner_z=H.z+(-.3+ht/2-(ym-H.y)*math.sin(tilt))/math.cos(tilt)
rm=hri+ht/2;run=rm*math.tan(turn/2);cc=(corner_z+run,ym-rm)
def ap(rad,theta):return(cc[0]+rad*math.cos(theta),cc[1]+rad*math.sin(theta))
def pv(q):return V(-33,q[1],q[0])
a0=math.pi/2;a1=a0+turn;co=(corner_z+(ym+48.5)*math.tan(tilt),-48.5)
ends=[(co[0]-ht/2*normal[0],co[1]-ht/2*normal[1]),(co[0]+ht/2*normal[0],co[1]+ht/2*normal[1])]
es=[Part.makeLine(pv((-137,ym+ht/2)),pv(ap(hri+ht,a0))),Part.Arc(pv(ap(hri+ht,a0)),pv(ap(hri+ht,(a0+a1)/2)),pv(ap(hri+ht,a1))).toShape(),Part.makeLine(pv(ap(hri+ht,a1)),pv(ends[0])),Part.makeLine(pv(ends[0]),pv(ends[1])),Part.makeLine(pv(ends[1]),pv(ap(hri,a1))),Part.Arc(pv(ap(hri,a1)),pv(ap(hri,(a0+a1)/2)),pv(ap(hri,a0))).toShape(),Part.makeLine(pv(ap(hri,a0)),pv((-137,ym-ht/2))),Part.makeLine(pv((-137,ym-ht/2)),pv((-137,ym+ht/2)))]
hanger=Part.Face(Part.Wire(es)).extrude(V(66,0,0))
for xx in (-17.4625,17.4625):hanger=hanger.cut(cyl(3.75,15,(xx,-24,-148.5),(0,1,0)))
hanger=hanger.cut(box(-20,-22,-142,40,15,5))
hn=A.Rotation(V(1,0,0),-3).multVec(V(0,0,1))
for xx in (-9,9):
 pt=H+A.Rotation(V(1,0,0),-3).multVec(V(xx,9,-.3));hanger=hanger.cut(cyl(2.4,12,tuple(pt-hn*2),tuple(hn)))
hanger=hanger.removeSplitter()
# Smaller GN237 30x30 hinge:4mm leaves,4.3mm axis offset,18mm pattern.
H=V(*P['rear_hinge_axis_mm']);back=H.z-4.3
upper=box(-15,H.y+3.5,back,30,11.5,4);lower=box(-15,H.y-15,back,30,11.5,4)
for i in range(5):
 xx=-15+i*6+.1;sh=cyl(3.5,5.8,(xx,H.y,H.z),(1,0,0)).cut(cyl(1.55,6,(xx-.1,H.y,H.z),(1,0,0)))
 strap=box(xx,H.y if i%2==0 else H.y-3.5,back,5.8,3.5,4)
 if i%2==0:upper=upper.fuse(sh).fuse(strap)
 else:lower=lower.fuse(sh).fuse(strap)
for xx in (-9,9):
 for yy in (H.y+9,H.y-9):
  cut=cyl(2.15,6,(xx,yy,back-1)).fuse(Part.makeCone(4.1,2.15,1.95,V(xx,yy,back)))
  if yy>H.y:upper=upper.cut(cut)
  else:lower=lower.cut(cut)
upper=upper.cut(cyl(1.55,32,(-16,H.y,H.z),(1,0,0))).removeSplitter();lower=lower.cut(cyl(1.55,32,(-16,H.y,H.z),(1,0,0))).removeSplitter();upper.rotate(H,V(1,0,0),-3)
add('Stock_rear_hinge_fixed_leaf',upper,'adapter',False,'GN237-AL-30-30-A-EL','Catalog-envelope reconstruction;stock casting fillets simplified.')
add('Stock_rear_hinge_moving_leaf',lower,sku='included hinge')
add('Stock_rear_hinge_pin',cyl(1.5,31,(-15.5,H.y,H.z),(1,0,0)),'adapter',False,'included hinge pin')
for fixed in (False,True):
 for xx in (-9,9):
  yy=H.y+(9 if fixed else -9)
  bolt=flat_screw(2,20,(xx,yy,back),(0,0,1))
  grip=3.175 if fixed else t
  nn=nut(xx,yy,H.z-.3+grip,7,3.2,(0,0,1),2)
  if fixed:bolt.rotate(H,V(1,0,0),-3);nn.rotate(H,V(1,0,0),-3)
  add('T_hinge_screw_'+str(fixed)+'_'+str(xx),bolt,'adapter' if fixed else 'follower',not fixed,'M4x20 DIN7991 A2')
  add('T_hinge_nut_'+str(fixed)+'_'+str(xx),nn,'adapter' if fixed else 'follower',not fixed,'DIN934 M4 A2')
for xx in (-22,22):
 add('Front_capture_M4_'+str(xx),flat_screw(2,20,(xx,-35.675,-36),(0,1,0)),'adapter',False,'M4x20 DIN7991 A2')
 add('Front_capture_finish_washer_'+str(xx),finish_washer('WFNSH4SS',(xx,-33.175,-36),(0,-1,0)),'adapter',False,'WFNSH4SS')
 add('Front_capture_nut_'+str(xx),nut(xx,-22.825,-36,7,3.2,hole=2),'adapter',False,'DIN934 M4 A2')

# Existing lower-yoke jaw remains sheet metal. Its draw-bolt hole shifts7mm
# toward the tube to clear the larger bend radius of the new base shelf.
front=xzface(rounded(-38,-65,66,45,3),-33.175).extrude(V(0,3.175,0))
for xx in (-22,22):front=front.cut(cyl(2.4,7,(xx,-36,-36),(0,1,0)))
front=front.cut(spring_slot(5.5,-36,8)).removeSplitter()
add('Front_drawbolt',flat_screw(2.5,70,(x,-27,z),(0,-1,0)),'adapter',False,'M5x70 DIN7991 A2','Stock countersunk spring adjuster with WFNSH5SS metal finishing washer. Slot/preload adjustment retained.')
add('Front_slot_top_washer',finish_washer('WFNSH5SS',(x,-30,z),(0,1,0)),'adapter',False,'WFNSH5SS')
add('Front_slot_bottom_washer',washer(7.5,2.65,1.2,(x,-34.375,z)),'adapter',False,'DIN9021 M5 A2 5.3x15x1.2')
add('Front_slot_jamnut',nut(x,-38.375,z,8,4,hole=2.5),'adapter',False,'DIN980 M5 A2 AML5SS')
bottom=P['spring_bottom_y_mm'];wt=P['spring_washer_thickness_mm']
add('Spring_bottom_washer',washer(7.5,2.65,wt,(x,bottom-wt,z)),'adapter',False,'DIN9021 M5 A2 15ODx1.2')
add('Spring_adjust_locknut',nut(x,bottom-wt,z,8,4,(0,-1,0)),'adapter',False,'DIN980 M5 A2 AML5SS')
add('Spring_stop_sleeve',washer(4,2.65,20,(x,bottom,z)),'adapter',False,'RAF M0609-5-SS')
coil,upper,L=spring_parts(P)
add('Front_compression_spring',coil,'spring',False,'McMaster2006N318',color=(.49,.52,.54))
add('Spring_top_washer',upper,'spring',False,'DIN9021 M5 A2 15ODx1.2','Bears directly on metal return shelf;lid may be removed without unloading this seat.')

# Printable enclosure: open bottom skirt around metal chassis, two isolated
# mounting webs, four captive-nut lid bosses, and rear clearance for the metal-mounted entry.
def top(zz):return -56.5 if zz<=-38 else (-73.5 if zz>=-18 else -56.5-(zz+38)*17/20)
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
outer=rounded(-45,-170.5,86.5,204.5,6);inner=rounded(-42,-167.5,80.5,198.5,3)
shell=xzface(outer,F-t-2.75).extrude(V(0,-56.5-(F-t-2.75),0)).cut(xzface(inner,F-t-4).extrude(V(0,100,0)))
cap=poly([(-38,-56.5),(-18,-73.5),(60,-73.5),(60,10),(-38,10)]).extrude(V(0,0,110));cap.Placement=A.Placement(V(55,0,0),side_rot);shell=shell.cut(cap)
for zz in (-120,-65):
 web=box(-42,F-t-2.75,zz-7,80.5,2.5,14).cut(xzface(rounded(-4.5,zz-6,9,12,4.5),F-t-6).extrude(V(0,8,0)))
 shell=shell.fuse(web)
lid_pos=[(-37,-115),(33,25)]
for xx,zz in lid_pos:
 yy=top(zz);boss=cyl(7,18.5,(xx,yy-18.5,zz),(0,1,0))
 boss=boss.cut(cyl(2.4,22,(xx,yy-20,zz),(0,1,0)))
 pocket=nut(xx,yy-13.1,zz,7.3,3.6,hole=.01)
 slot=box(xx if xx<0 else xx-10,yy-13.1,zz-4,10,3.6,8)
 shell=shell.fuse(boss).cut(pocket.fuse(slot))
 add('T_lid_nut_'+str(xx),nut(xx,yy-12.7,zz,7,3.2,hole=2),sku='DIN934 M4 A2')
 add('T_lid_finish_washer_'+str(xx),finish_washer('WFNSH4SS',(xx,yy+3,zz),(0,1,0)),sku='WFNSH4SS',note='Flat-backed solid finishing washer spreads the light cover-retention load;no tapered seat cut in ASA.')
 add('T_lid_screw_'+str(xx),flat_screw(2,20,(xx,yy+5.5,zz),(0,-1,0)),sku='M4x20 DIN7991 A2')
shell=shell.cut(box(-31,-78,-174,61,50,10))
# Clearance only:the fitting seats/seals against metal,not plastic.
shell=shell.cut(cyl(13.5,15,(-16,-94,-177)))
shell=shell.removeSplitter()
section=poly([(-170.5,-56.5),(-38,-56.5),(-18,-73.5),(34,-73.5),(34,-70.5),(-18,-70.5),(-38,-53.5),(-170.5,-53.5)]).extrude(V(0,0,86.5));section.Placement=A.Placement(V(41.5,0,0),side_rot)
lid=section.common(xzface(outer,-135).extrude(V(0,120,0)))
lid=lid.cut(xzface(rounded(-28,-17,56,34,6),-135).extrude(V(0,120,0)))
lid=lid.cut(box(-31,-90,-174,61,50,16))
lid=lid.cut(spring_slot(9.5,-65,15))
for xx,zz in lid_pos:lid=lid.cut(cyl(2.4,12,(xx,top(zz)-3,zz),(0,1,0)))
lid=lid.removeSplitter()
assert len(shell.Solids)==len(lid.Solids)==1,('plastic solids',len(shell.Solids),len(lid.Solids))

custom=[('S_metal_base',base,'S01_base','5052-H32',t,'Laser cutting + four bends + four countersinks',True),('Rear_bent_hanger',hanger,'S02_rear_hanger','304 stainless',ht,'Laser cutting + one bend',False),('Front_capture_plate',front,'S03_front_plate','6061-T6',3.175,'Flat laser cutting',False)]
keeper=next(q['base'] for q in items if q['name']=='Front_capture_keeper')
custom.append(('Front_capture_keeper',keeper,'S04_keeper','6061-T6',3.175,'Flat laser cutting',False))
manifest=[]
for name,sh,id,mat,thick,process,moving in custom:
 assert sh.isValid() and len(sh.Solids)==1,(name,len(sh.Solids))
 if name!='Front_capture_keeper':add(name,sh,'follower' if moving else 'adapter',moving,id,process)
 quote=sh.copy()
 if id=='S01_base':
  # Supplier requests minor holes only in upload geometry;finished reference
  # and assembly retain the actual countersinks. Configure CS in checkout.
  for q in mounts:
   pt=V(q['x'],F-t,q['z'])
   fill=Part.makeCone(4.1,2.4,1.7,pt,V(0,1,0)).cut(cyl(2.4,1.7,tuple(pt),(0,1,0)))
   quote=quote.fuse(fill)
  quote=quote.removeSplitter()
 quote.exportStep(str(R/'machining'/f'{id}.step'));sh.exportStep(str(R/'machining'/f'{id}_finished_reference.step'))
 b=sh.BoundBox;manifest.append(dict(id=id,name=name,material=mat,thickness_mm=thick,quantity=1,process=process,quote_step=id+'.step',finished_reference=id+'_finished_reference.step',volume_mm3=sh.Volume,mass_g=sh.Volume*(.0079 if mat=='304 stainless' else .0027),dimensions_mm=[b.XLength,b.YLength,b.ZLength]))
for name,sh,id in [('S_printed_shell',shell,'S05_shell'),('S_printed_lid',lid,'S06_lid')]:
 add(name,sh,sku='Printed ASA',note='Protective cover only;no drive/spring/hinge load. See PRINTING.md.',color=(.88,.88,.82))
 sh.exportStep(str(R/'print'/f'{id}.step'))
 mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.12,AngularDeflection=.18,Relative=False);mesh.write(str(R/'print'/f'{id}.stl'))
 # Lid printed on its long edge: constant profile is built vertically.
 orient=sh.copy()
 if id=='S06_lid':orient.rotate(V(),V(0,0,1),90)
 bb=orient.BoundBox
 # GlobalY is the print-up direction for shell; STL convention is Z up.
 if id=='S05_shell':orient.rotate(V(),V(1,0,0),90)
 else:orient.rotate(V(),V(1,0,0),90)
 bb=orient.BoundBox;orient.translate(V(-bb.XMin,-bb.YMin,-bb.ZMin))
 mm=MeshPart.meshFromShape(Shape=orient,LinearDeflection=.12,AngularDeflection=.18,Relative=False);mm.write(str(R/'print'/f'{id}_print_oriented.stl'))

# Deterministic flat development,using the supplier's published material rules.
# Continuous faces are unfolded by their neutral-axis arc lengths.
BA=math.pi/2*(ri+K*t);side_len=zf-zr-6;hb=-82-yc;hs=shelf_cy-yc;sl=-5-xl
ul=xl-BA-hb;ur=xr+BA+hb;ule=xl-2*BA-hs-sl;vr=zr-BA-(-56.5-yc)
outline=[(xl,vr),(xr,vr),(xr,zr+6),(ur,zr+6),(ur,zf),(xr,zf),(xl,zf),(ul,zf),(ul,-36),(ule,-36),(ule,-78),(ul,-78),(ul,zr+6),(xl,zr+6)]
flat=poly(outline)
holes=[]
for row in mounts:holes.append((row['x'],row['z'],2.4))
for zz in (-120,-65):holes.append((0,zz,2.4))
for xx in (-9,9):holes.append((xx,zr-BA-(-61.5-yc),2.4))
holes.append((-16,zr-BA-(-94-yc),8.25))
# In unfolded return,the far edge atX=-5 maps to the smallest U.
slots=[dict(center_mm=[xl-2*BA-hs-(x-xl),z],width_mm=8.5,travel_mm=6)]
assert len(flat.Faces)==1
for u,v,r in holes:flat=flat.cut(Part.Face(Part.Wire([Part.makeCircle(r,V(u,v,0))])))
for ss in slots:
 u,v=ss['center_mm'];w=ss['width_mm'];flat=flat.cut(rounded(u-w/2,v-3-w/2,w,6+w,w/2))
flat=flat.removeSplitter();assert len(flat.Faces)==1
flat.extrude(V(0,0,t)).exportStep(str(R/'machining/S01_base_flat_reference.step'))
manifest[0].update(quote_geometry='minor_holes_only',countersinks=[dict(x_mm=q['x'],z_mm=q['z'],axis=[0,1,0],entry_y_mm=F-t,flat_center_mm=[q['x'],q['z']],outer_diameter_mm=8.2,minor_diameter_mm=4.8,angle_deg=90,depth_mm=1.7) for q in mounts],flat_dxf='S01_base_0p187_5052.dxf',flat_outline_mm=outline,flat_holes_mm=holes,flat_slots=slots,bend=dict(inside_radius_mm=ri,K_factor=K,rotation_deg=90,count=4,neutral_allowance_mm=BA),flat_reference='S01_base_flat_reference.step')

# Rear developed blank:finished hardpoints match the existing tube/hinge.
tangent=(cc[0]+rm*math.cos(a1),cc[1]+rm*math.sin(a1));sa=-137-cc[0];sb=math.hypot(co[0]-tangent[0],co[1]-tangent[1]);hba=turn*(hri+hk*ht);hL=sa+hba+sb
fixed_y=H.y+9*math.cos(tilt)+(-.3+ht/2)*math.sin(tilt);along=(-(fixed_y-tangent[1])*math.cos(tilt))/math.cos(tilt)**2
manifest[1].update(flat_dxf='S02_hanger_0p125_304.dxf',flat_outline_mm=[(0,0),(13,0),(13,5),(53,5),(53,0),(66,0),(66,hL),(0,hL)],flat_holes_mm=[(33-17.4625,11.5,3.75),(33+17.4625,11.5,3.75),(24,sa+hba+along,2.4),(42,sa+hba+along,2.4)],bend=dict(inside_radius_mm=hri,K_factor=hk,rotation_deg=93,count=1,neutral_allowance_mm=hba,bend_center_from_front_mm=sa+hba/2))
for q in items:
 sh=q['base'].copy()
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();native=R/'cad/transom_hybrid_rev_t2.FCStd';doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_hybrid_rev_t2.step'))
def mesh_data(sh):
 mm=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.4,AngularDeflection=.3,Relative=False);vs,fs=mm.Topology
 return dict(vertices=[[round(c,4) for c in v] for v in vs],faces=[list(f) for f in fs])
parts=[{k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|mesh_data(q['base']) for q in items if q['group']!='dynamic']
P['motor_forward_shift_mm']=.15;P['motor_mount_z_mm']=-85.85;P['coupler_front_z_mm']=-41.85;P['bearing_mount_screw_count']=2;P['bearing_floor_pad_height_mm']=3;P['bearing_architecture']='Stock cartridge in purchased32mm floor clamp,with two3mm stock spacers';P['spring_nominal_length_mm']=L;P['drive_mount_stacks']=mounts;P['floor_inside_y_mm']=F;P['base_front_edge_z_mm']=zf
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'machining/manifest.json').write_text(json.dumps(dict(revision='T2',native_file='cad/transom_hybrid_rev_t2.FCStd',assembly_step='cad/transom_hybrid_rev_t2.step',parts=manifest,units='mm',manufacturing_release=False),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),baseline_sha256=SHA,component_count=len(items),CNC_parts=0,metal_custom_parts=4,printed_parts=2,physical_validation=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
print('Built T2:',len(items),'components;four sheet-metal pieces,two ASA prints;zero CNC enclosure parts.',flush=True)
