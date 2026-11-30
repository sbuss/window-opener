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
P.update(revision='T6 — adjustable hinge mounting slots',status='Checked digital prototype; supplier preflight and physical commissioning required',
 base_thickness_mm=t,base_inside_radius_mm=ri,base_K_factor=K,
 drawbolt_xz_mm=[-18,-56],drawbolt_head_seat_y_mm=-27,spring_slot_travel_mm=6,spring_slot_z_range_mm=[-59,-53],spring_ledge_under_y_mm=-64,spring_bottom_y_mm=-87.7,
 shell_wall_mm=3,print_material='ASA',temperature_design_target_C=(150-32)*5/9,
 spring_architecture='Coil pushes directly on formed metal shelf; plastic lid carries no spring load',
 motor_architecture='Base mounted with purchased 10mm spacers; no lid-mounted motor',
 head_conduit_location='One rear entry through metal flange at X=-16,Y=-94; ASA cover clearance27mm',gland_center_xy_mm=[-16,-94],conduit_local_wall_mm=t,conduit_mount_rear_z_mm=-165.5,conduit_shell_clearance_diameter_mm=27,
 rear_hinge_axis_mm=[0,-52.5,-165.2],rear_hinge_sku='GN237-AL-30-30-A-EL',rear_spacer_mm=4,coupling_axle_insertion_mm=11,coupling_shaft_gap_mm=1.5,main_screw='M4x20 DIN7991 A2',spring_screw='M5x70 DIN7991 A2',custom_CNC_parts=0,body_width_mm=77.5,shell_outer_width_mm=86.5,shell_outer_length_mm=204.5,drawbolt_cover_hole_mm=9.5)
pose=solve(P,P['nominal_crank_angle_deg']);a=V(*pose['A']);rt=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomHybridRevT6');items=[]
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
left=left.fuse(box(-40,-82,-79,t,shelf_cy+82,43)).fuse(box(-40,-82,-147,t,shelf_cy+82,30))
shelf_bend=annulus_sector((xl,shelf_cy,-79),ri,ri+t,math.pi/2,math.pi,(0,0,1),43)
shelf_bend=shelf_bend.fuse(annulus_sector((xl,shelf_cy,-147),ri,ri+t,math.pi/2,math.pi,(0,0,1),30))
shelf=box(xl,ledge_y,-79,-5-xl,t,43).fuse(box(xl,ledge_y,-147,-5-xl,t,30))
# T6: open rounded corner reliefs cross the floor tangent by5.5mm,
# and the rear flange tangent by6mm. The old along-bend setback alone
# did not provide the required normal-to-bend relief depth.
relief_inset=5.5;relief_extension=6.;relief_root=1.5
for edge,isleft in ((xl,True),(xr,False)):
 start=edge-100 if isleft else edge-relief_inset
 width=100+relief_inset
 floor=floor.cut(xzface(rounded(start,zr-100,width,100+relief_extension,relief_root),F-t-1).extrude(V(0,t+2,0)))
 rearcut=rounded(start,yc-100,width,100+relief_extension,relief_root).extrude(V(0,0,30))
 rearcut.translate(V(0,0,-175))
 rear=rear.cut(rearcut)
def hinge_slot(xx,yy,zz,depth):
 sh=rounded(xx-3.4,yy-2.4,6.8,4.8,2.4).extrude(V(0,0,depth));sh.translate(V(0,0,zz));return sh
base=floor.fuse(left).fuse(right).fuse(rear).fuse(shelf_bend).fuse(shelf)
for xx in (-9,9):base=base.cut(hinge_slot(xx,-61.5,-170,12))
base=base.cut(cyl(8.25,15,(-16,-94,-170)))
x,z=P['drawbolt_xz_mm']
def spring_slot(w,y,h):return xzface(rounded(x-w/2,z-3-w/2,w,6+w,w/2),y).extrude(V(0,h,0))
base=base.cut(spring_slot(8.5,-75,20))
cs_major=.315*25.4;cs_minor=.164*25.4;cs_depth=(cs_major-cs_minor)/2;head_recess=(cs_major-8)/2
mounts=[]
for label,zz,h,L,part in [('motor',-85.85,10,20,'Motor_clamp_88'),('bearing',-29.7,3,12,'Stock_bearing_floor_clamp')]:
 for xx in (-16,16):
  base=base.cut(cyl(cs_minor/2,15,(xx,F-10,zz),(0,1,0)))
  base=base.cut(Part.makeCone(cs_major/2,cs_minor/2,cs_depth,V(xx,F-t,zz),V(0,1,0)))
  add('T_'+label+'_spacer_'+str(xx),washer(3,2,h,(xx,F,zz)),sku=f'1502-0006-{h*10:04d}',note='Purchased metal spacer under stock mounting foot.')
  seat=F-t+head_recess
  add('T_'+label+'_screw_'+str(xx),flat_screw(2,L,(xx,seat,zz),(0,1,0)),sku=f'M4x{L} DIN7991 A2')
  mounts.append(dict(part=part,x=xx,z=zz,spacer_mm=h,screw_length_mm=L,head_recess_mm=head_recess,thread_insertion_mm=L-t-h+head_recess))
add('Rear_inner_race_spacer',washer(4,3.05,4,(0,CY,-41.85),(0,0,1)),sku='1521-0008-0040',note='4mm spacer;0.15mm rear inner-ring clearance. Motor/coupling return2mm forward;11mm axle grip.')
# Both enclosure joints are serviced from the top. Metal sleeves bypass
# both printed laps;the screws thread directly into the metal return ledges.
cover_pos=[(-19,-142),(-19,-73.5)]
for xx,zz in cover_pos:
 # SCS sheet-metal M4 tapping prep;threads are represented by the core bore.
 base=base.cut(cyl(3.41/2,12,(xx,ledge_y-3,zz),(0,1,0)))
 add('T_top_upper_sleeve_'+str(zz),washer(3,2,5,(xx,ledge_y+t,zz)),sku='1502-0006-0050')
 face=ledge_y+t+7.5
 add('T_top_screw_'+str(zz),flat_screw(2,12,(xx,face,zz),(0,-1,0)),sku='M4x12 DIN7991 A2',note='Screws directly into M4x0.7 tapped metal return;4.5mm nominal engagement. No nut or underside enclosure fixing.')
 add('T_top_finish_washer_'+str(zz),finish_washer('WFNSH4SS',(xx,ledge_y+t+5,zz),(0,1,0)),sku='WFNSH4SS')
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
 cut=hinge_slot(xx,H.y+9,H.z-2.3,12);cut.rotate(H,V(1,0,0),-3);hanger=hanger.cut(cut)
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
  ww=washer(4.5,2.15,.8,(xx,yy,H.z-.3+grip),(0,0,1))
  nn=nut(xx,yy,H.z-.3+grip+.8,7,3.2,(0,0,1),2)
  if fixed:bolt.rotate(H,V(1,0,0),-3);nn.rotate(H,V(1,0,0),-3);ww.rotate(H,V(1,0,0),-3)
  add('T_hinge_screw_'+str(fixed)+'_'+str(xx),bolt,'adapter' if fixed else 'follower',not fixed,'M4x20 DIN7991 A2')
  add('T_hinge_washer_'+str(fixed)+'_'+str(xx),ww,'adapter' if fixed else 'follower',not fixed,'DIN125 M4 A2 WF4SS','9ODx4.3IDx0.8 stock washer bridges hinge adjustment slot.')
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
add('Spring_stop_sleeve',washer(4,2.65,20,(x,bottom,z)),'adapter',False,'McMaster92871A063')
coil,upper,L=spring_parts(P)
add('Front_compression_spring',coil,'spring',False,'McMaster2006N318',color=(.49,.52,.54))
add('Spring_top_washer',upper,'spring',False,'DIN9021 M5 A2 15ODx1.2','Bears directly on metal return shelf;lid may be removed without unloading this seat.')

# Solid-bottom enclosure blank. Split into two lateral service halves below.
def top(zz):return -56.5 if zz<=-38 else (-73.5 if zz>=-18 else -56.5-(zz+38)*17/20)
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
outer=rounded(-45,-170.5,86.5,204.5,6);inner=rounded(-42,-167.5,80.5,198.5,3)
B=F-t-4.5
shell=xzface(outer,B).extrude(V(0,-56.5-B,0)).cut(xzface(inner,B+3).extrude(V(0,100,0)))
cap=poly([(-38,-56.5),(-18,-73.5),(60,-73.5),(60,10),(-38,10)]).extrude(V(0,0,110));cap.Placement=A.Placement(V(55,0,0),side_rot);shell=shell.cut(cap)
shell=shell.cut(box(-31,-78,-174,61,50,10))
# Clearance only:the fitting seats/seals against metal,not plastic.
shell=shell.cut(cyl(13.5,15,(-16,-94,-177)))
shell=shell.removeSplitter()
section=poly([(-170.5,-56.5),(-38,-56.5),(-18,-73.5),(34,-73.5),(34,-70.5),(-18,-70.5),(-38,-53.5),(-170.5,-53.5)]).extrude(V(0,0,86.5));section.Placement=A.Placement(V(41.5,0,0),side_rot)
lid=section.common(xzface(outer,-135).extrude(V(0,120,0)))
lid=lid.cut(xzface(rounded(-28,-17,56,34,6),-135).extrude(V(0,120,0)))
lid=lid.cut(box(-31,-90,-174,61,50,16))
lid=lid.cut(spring_slot(9.5,-65,15))
# One enclosure divided into two lateral service halves. Both screws cross
# local half-laps in the top;the solid floor also has an overlapping seam.
hood=shell.fuse(lid)
for xx,zz in cover_pos:
 hood=hood.fuse(box(-26,-58.75,zz-8,17,2.25,16))
 hood=hood.cut(cyl(4,20,(xx,-65,zz),(0,1,0)))
 hood=hood.cut(cyl(6,4,(xx,-54.95,zz),(0,1,0)))
leftmask=box(-100,-150,-200,81.9,180,260)
rightmask=box(-17.9,-150,-200,117.9,180,260)
# Upper half of each local top lap belongs to left;lower half to right.
for xx,zz in cover_pos:
 leftmask=leftmask.fuse(box(-26,-56.8,zz-8,14,40,16)).cut(box(-26,-70,zz-8,14,13.1,16))
 rightmask=rightmask.fuse(box(-26,-70,zz-8,14,13.1,16)).cut(box(-26,-56.8,zz-8,14,40,16))
# Bottom seam:lower half left,upper half right,0.1mm assembly clearance.
leftmask=leftmask.fuse(box(-26,B-1,-175,14,2.45,215)).cut(box(-26,B+1.55,-175,14,3,215))
rightmask=rightmask.fuse(box(-26,B+1.55,-175,14,3,215)).cut(box(-26,B-1,-175,14,2.45,215))
shell=hood.common(leftmask).removeSplitter()
lid=hood.common(rightmask).removeSplitter()
assert len(shell.Solids)==len(lid.Solids)==1,('printed halves',len(shell.Solids),len(lid.Solids))

custom=[('S_metal_base',base,'S01_base','5052-H32',t,'Laser cutting + five bends + four countersinks + two M4 taps',True),('Rear_bent_hanger',hanger,'S02_rear_hanger','304 stainless',ht,'Laser cutting + one bend',False),('Front_capture_plate',front,'S03_front_plate','6061-T6',3.175,'Flat laser cutting',False)]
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
   fill=Part.makeCone(cs_major/2,cs_minor/2,cs_depth,pt,V(0,1,0)).cut(cyl(cs_minor/2,cs_depth,tuple(pt),(0,1,0)))
   quote=quote.fuse(fill)
  quote=quote.removeSplitter()
 quote.exportStep(str(R/'machining'/f'{id}.step'));sh.exportStep(str(R/'machining'/f'{id}_finished_reference.step'))
 b=sh.BoundBox;manifest.append(dict(id=id,name=name,material=mat,thickness_mm=thick,quantity=1,process=process,quote_step=id+'.step',finished_reference=id+'_finished_reference.step',volume_mm3=sh.Volume,mass_g=sh.Volume*(.0079 if mat=='304 stainless' else .0027),dimensions_mm=[b.XLength,b.YLength,b.ZLength]))
for name,sh,id in [('S_printed_left_half',shell,'S05_left_half'),('S_printed_right_half',lid,'S06_right_half')]:
 add(name,sh,sku='Printed ASA',note='Protective cover only;no drive/spring/hinge load. See PRINTING.md.',color=(.88,.88,.82))
 sh.exportStep(str(R/'print'/f'{id}.step'))
 mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.12,AngularDeflection=.18,Relative=False);mesh.write(str(R/'print'/f'{id}.stl'))
 # Each printed half rests on its long outer side in the oriented STL.
 orient=sh.copy()
 # Orient each half on its outer long side;localX becomes print-up.
 if id=='S05_left_half':orient.rotate(V(),V(0,0,1),90)
 else:orient.rotate(V(),V(0,0,1),-90)
 bb=orient.BoundBox
 # GlobalY is the print-up direction for shell; STL convention is Z up.
 orient.rotate(V(),V(1,0,0),90)
 bb=orient.BoundBox;orient.translate(V(-bb.XMin,-bb.YMin,-bb.ZMin))
 mm=MeshPart.meshFromShape(Shape=orient,LinearDeflection=.12,AngularDeflection=.18,Relative=False);mm.write(str(R/'print'/f'{id}_print_oriented.stl'))

# Deterministic flat development,using the supplier's published material rules.
# Continuous faces are unfolded by their neutral-axis arc lengths.
BA=math.pi/2*(ri+K*t);side_len=zf-zr-6;hb=-82-yc;hs=shelf_cy-yc;sl=-5-xl
ul=xl-BA-hb;ur=xr+BA+hb;ule=xl-2*BA-hs-sl;vr=zr-BA-(-56.5-yc)
outline=[(xl,vr),(xr,vr),(xr,zr+6),(ur,zr+6),(ur,zf),(xr,zf),(xl,zf),(ul,zf),(ul,-36),(ule,-36),(ule,-79),(ul,-79),(ul,-117),(ule,-117),(ule,-147),(ul,-147),(ul,zr+6),(xl,zr+6)]
flat=poly(outline)
for edge,isleft in ((xl,True),(xr,False)):
 start=edge-100 if isleft else edge-relief_inset
 flat=flat.cut(rounded(start,zr-BA-relief_extension,100+relief_inset,BA+2*relief_extension,relief_root))
# Save the actual relieved outer wire, including round-root DXF bulges.
outline=[];outline_bulges=[]
wire=flat.Faces[0].OuterWire
verts=wire.OrderedVertexes
for i,edge in enumerate(wire.OrderedEdges):
 p0=verts[i].Point;p1=verts[(i+1)%len(verts)].Point
 outline.append((p0.x,p0.y))
 if type(edge.Curve).__name__=='Circle':
  mid=edge.valueAt((edge.FirstParameter+edge.LastParameter)/2)
  chord=p1-p0;cross=chord.x*(mid.y-p0.y)-chord.y*(mid.x-p0.x)
  outline_bulges.append((-1 if cross>0 else 1)*math.tan((edge.LastParameter-edge.FirstParameter)/4))
 else:outline_bulges.append(0.)
holes=[]
for row in mounts:holes.append((row['x'],row['z'],cs_minor/2))
for xx,zz in cover_pos:holes.append((xl-2*BA-hs-(xx-xl),zz,3.41/2))
hinge_flat_slots=[dict(center_mm=[xx,zr-BA-(-61.5-yc)],width_mm=4.8,travel_mm=2,axis='x',purpose='hinge') for xx in (-9,9)]
holes.append((-16,zr-BA-(-94-yc),8.25))
# In unfolded return,the far edge atX=-5 maps to the smallest U.
slots=[dict(center_mm=[xl-2*BA-hs-(x-xl),z],width_mm=8.5,travel_mm=6)]+hinge_flat_slots
assert len(flat.Faces)==1
for u,v,r in holes:flat=flat.cut(Part.Face(Part.Wire([Part.makeCircle(r,V(u,v,0))])))
for ss in slots:
 u,v=ss['center_mm'];w=ss['width_mm'];travel=ss['travel_mm']
 if ss.get('axis')=='x':slot=rounded(u-(w+travel)/2,v-w/2,w+travel,w,w/2)
 else:slot=rounded(u-w/2,v-(w+travel)/2,w,w+travel,w/2)
 flat=flat.cut(slot)
flat=flat.removeSplitter();assert len(flat.Faces)==1
flat.extrude(V(0,0,t)).exportStep(str(R/'machining/S01_base_flat_reference.step'))
manifest[0].update(quote_geometry='minor_holes_only',countersinks=[dict(x_mm=q['x'],z_mm=q['z'],axis=[0,1,0],entry_y_mm=F-t,flat_center_mm=[q['x'],q['z']],outer_diameter_mm=cs_major,minor_diameter_mm=cs_minor,angle_deg=90,depth_mm=cs_depth) for q in mounts],flat_dxf='S01_base_0p187_5052.dxf',flat_outline_mm=outline,flat_outline_bulges=outline_bulges,flat_holes_mm=holes,flat_slots=slots,bend=dict(inside_radius_mm=ri,K_factor=K,rotation_deg=90,count=5,neutral_allowance_mm=BA),tapped_holes=[dict(x_mm=xx,z_mm=zz,thread='M4x0.7',prep_diameter_mm=3.41,axis=[0,1,0]) for xx,zz in cover_pos],flat_reference='S01_base_flat_reference.step')

# Rear developed blank:finished hardpoints match the existing tube/hinge.
tangent=(cc[0]+rm*math.cos(a1),cc[1]+rm*math.sin(a1));sa=-137-cc[0];sb=math.hypot(co[0]-tangent[0],co[1]-tangent[1]);hba=turn*(hri+hk*ht);hL=sa+hba+sb
fixed_y=H.y+9*math.cos(tilt)+(-.3+ht/2)*math.sin(tilt);along=(-(fixed_y-tangent[1])*math.cos(tilt))/math.cos(tilt)**2
manifest[1].update(flat_dxf='S02_hanger_0p125_304.dxf',flat_outline_mm=[(0,0),(13,0),(13,5),(53,5),(53,0),(66,0),(66,hL),(0,hL)],flat_holes_mm=[(33-17.4625,11.5,3.75),(33+17.4625,11.5,3.75)],flat_slots=[dict(center_mm=[xx,sa+hba+along],width_mm=4.8,travel_mm=2,axis='x',purpose='hinge') for xx in (24,42)],bend=dict(inside_radius_mm=hri,K_factor=hk,rotation_deg=93,count=1,neutral_allowance_mm=hba,bend_center_from_front_mm=sa+hba/2))
for q in items:
 sh=q['base'].copy()
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();native=R/'cad/transom_hybrid_rev_t6.FCStd';doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_hybrid_rev_t6.step'))
def mesh_data(sh):
 mm=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.4,AngularDeflection=.3,Relative=False);vs,fs=mm.Topology
 return dict(vertices=[[round(c,4) for c in v] for v in vs],faces=[list(f) for f in fs])
parts=[{k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|mesh_data(q['base']) for q in items if q['group']!='dynamic']
P['hinge_slot_width_mm']=4.8;P['hinge_slot_length_mm']=6.8;P['hinge_setup_slide_x_mm']=[-1,1];P['hinge_slot_rule']='Setup adjustment only;tighten both leaves before operation;no M4 hinge tapping';P['base_corner_relief_inset_mm']=relief_inset;P['base_corner_relief_extension_mm']=relief_extension;P['base_corner_relief_root_radius_mm']=relief_root;P['drive_countersink_major_mm']=cs_major;P['drive_countersink_minor_mm']=cs_minor;P['drive_countersink_depth_mm']=cs_depth;P['drive_head_recess_mm']=head_recess;P['motor_forward_shift_mm']=.15;P['motor_mount_z_mm']=-85.85;P['coupler_front_z_mm']=-41.85;P['bearing_mount_screw_count']=2;P['bearing_floor_pad_height_mm']=3;P['bearing_architecture']='Stock cartridge in purchased32mm floor clamp,with two3mm stock spacers';P['spring_nominal_length_mm']=L;P['drive_mount_stacks']=mounts;P['floor_inside_y_mm']=F;P['base_front_edge_z_mm']=zf;P['cover_fasteners_xz_mm']=cover_pos;P['cover_architecture']='Two top-onlyM4x12 screws,5mm upper metal sleeves,tapped returns,two lateral half-lap ASA halves,solid3mm bottom';P['printed_floor_y_mm']=B;P['printed_floor_thickness_mm']=3;P['cover_split_x_mm']=-18;P['top_joint_print_span_mm']=3.7;P['top_joint_metal_span_mm']=5
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'machining/manifest.json').write_text(json.dumps(dict(revision='T6',native_file='cad/transom_hybrid_rev_t6.FCStd',assembly_step='cad/transom_hybrid_rev_t6.step',parts=manifest,units='mm',manufacturing_release=False),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),baseline_sha256=SHA,component_count=len(items),CNC_parts=0,metal_custom_parts=4,printed_parts=2,physical_validation=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
print('Built T6:',len(items),'components;four sheet-metal pieces,two ASA prints;zero CNC enclosure parts.',flush=True)
