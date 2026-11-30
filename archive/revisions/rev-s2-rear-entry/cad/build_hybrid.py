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
P.update(revision='S2 — rear conduit entry with adjustable spring slot',status='Checked digital prototype; supplier preflight and physical commissioning required',
 base_thickness_mm=t,base_inside_radius_mm=ri,base_K_factor=K,
 drawbolt_xz_mm=[-18,-56],drawbolt_head_seat_y_mm=-29,spring_slot_travel_mm=6,spring_slot_z_range_mm=[-59,-53],spring_ledge_under_y_mm=-64,spring_bottom_y_mm=-87.7,
 shell_wall_mm=3,print_material='ASA',temperature_design_target_C=(150-32)*5/9,
 spring_architecture='Coil pushes directly on formed metal shelf; plastic lid carries no spring load',
 motor_architecture='Base mounted with purchased 10mm spacers; no lid-mounted motor',
 head_conduit_location='One rear entry through metal flange at X=-16,Y=-94; ASA cover clearance27mm',gland_center_xy_mm=[-16,-94],conduit_local_wall_mm=t,conduit_mount_rear_z_mm=-165.5,conduit_shell_clearance_diameter_mm=27,
 custom_CNC_parts=0,body_width_mm=76,shell_outer_width_mm=86,shell_outer_length_mm=204.5,drawbolt_cover_hole_mm=9.5)
pose=solve(P,P['nominal_crank_angle_deg']);a=V(*pose['A']);rt=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomHybridRevS2');items=[]
meta={q['name']:q for q in D['parts']}
def add(name,sh,role='follower',moving=True,sku='',note='',color=(.70,.74,.76)):
 assert sh.isValid() and sh.Volume>0,(name,sh.isValid(),sh.Volume)
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=sh
 for key,val in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:ob.addProperty('App::PropertyString',key);setattr(ob,key,val)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=moving
 items.append(dict(name=name,base=sh,group=role,spring_moving=moving,sku=sku,note=note,color=color,opacity=1,ob=ob));return sh
skip=('Machined_','Q_cover_','R_cover_','Q_drive_','Front_drawbolt','Front_capture_plate','Spring_','Front_compression_spring','Hinge_moving_','Rear_bent_hanger','Access_hole_plug')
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
xl=-40+ri+t;xr=36-ri-t;zr=-165.5+ri+t;zf=29;yc=F+ri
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
right=right.fuse(box(36-t,yc,zr+6,t,-82-yc,zf-zr-6))
# Rear bend section maps local X to global Z and local Z to -global X.
rear=annulus_sector((xr,yc,zr),ri,ri+t,math.pi,1.5*math.pi,(-1,0,0),xr-xl)
# Rotation above maps local X to global +Z; direction verified by bounds.
rear=rear.fuse(box(xl,yc,-165.5,xr-xl,-55-yc,t))
ledge_y=P['spring_ledge_under_y_mm'];shelf_cy=ledge_y-ri
left=left.fuse(box(-40,-82,-78,t,shelf_cy+82,42))
shelf_bend=annulus_sector((xl,shelf_cy,-78),ri,ri+t,math.pi/2,math.pi,(0,0,1),42)
shelf=box(xl,ledge_y,-78,-5-xl,t,42)
base=floor.fuse(left).fuse(right).fuse(rear).fuse(shelf_bend).fuse(shelf)
for xx in (-15,15):base=base.cut(cyl(4,12,(xx,-63.5,-170)))
base=base.cut(cyl(8.25,15,(-16,-94,-170)))
x,z=P['drawbolt_xz_mm']
def spring_slot(w,y,h):return xzface(rounded(x-w/2,z-3-w/2,w,6+w,w/2),y).extrude(V(0,h,0))
base=base.cut(spring_slot(8.5,-75,20))
mounts=[]
for zz,h,L in [(-85.85,10,20),(-29.7,3,14)]:
 for xx in (-16,16):
  base=base.cut(cyl(2.4,15,(xx,F-10,zz),(0,1,0)))
  add('S_drive_spacer_'+str(zz)+'_'+str(xx),washer(3,2,h,(xx,F,zz)),sku=f'1502-0006-{h*10:04d}',note='Purchased 4mm-ID /6mm-OD spacer; metal-to-metal mounting stack.')
  seat=F-t-.8
  bolt=cyl(2,L,(xx,seat,zz),(0,1,0)).fuse(cyl(3.5,4,(xx,seat-4,zz),(0,1,0)))
  add('S_drive_screw_'+str(zz)+'_'+str(xx),bolt,sku=f'2800-0004-{L:04d}',note='Socket head bears through stock0.8mm M4 washer on metal underside; insertion checked.')
  add('S_drive_washer_'+str(zz)+'_'+str(xx),washer(4.5,2.15,.8,(xx,seat,zz)),sku='DIN125 M4 A2 4.3x9x0.8')
  mounts.append(dict(x=xx,z=zz,spacer_mm=h,screw_length_mm=L,thread_insertion_mm=L-t-.8-h))

# The light shell is captured with clearance around stock spacers. Screw
# preload closes through metal, not through ASA. Two bosses support its weight.
for zz in (-120,22):
 base=base.cut(cyl(2.4,15,(0,F-10,zz),(0,1,0)))
 add('S_shell_limiter_'+str(zz),washer(3,2,3,(0,F-t-3,zz)),sku='1502-0006-0030',note='3mm purchased metal compression limiter;2.5mm ASA flange floats with0.5mm axial allowance.')
 seat=F-t-3-.8
 bolt=cyl(2,14,(0,F,zz),(0,-1,0)).fuse(cyl(3.5,4,(0,F,zz),(0,1,0)))
 add('S_shell_screw_'+str(zz),bolt,sku='2800-0004-0014',note='M4x14 through metal base and limiter. Remove two screws to lower shell; unloaded metal mechanism remains intact.')
 add('S_shell_washer_'+str(zz),washer(4.5,2.15,.8,(0,seat,zz)),sku='DIN125 M4 A2 4.3x9x0.8')
 add('S_shell_thin_nut_'+str(zz),nut(0,seat,zz,7,2.2,(0,-1,0),2),sku='DIN439 M4 A2 2.2mm',note='Stock thin nut;low-strength removable threadlocker. No nylon required.')
base=base.removeSplitter();assert len(base.Solids)==1,('base',len(base.Solids))

# Existing rear hanger is re-formed using SCS's .125-inch304 bend table.
# Its tube/hinge hardpoints stay unchanged;only the circular bend development changes.
ht=3.175;hri=.150*25.4;hk=.38;H=V(*P['rear_hinge_axis_mm']);tilt=math.radians(3);turn=math.radians(93)
normal=(math.cos(tilt),math.sin(tilt));ym=-P['tube_od']/2-ht/2
corner_z=H.z+(-.5+ht/2-(ym-H.y)*math.sin(tilt))/math.cos(tilt)
rm=hri+ht/2;run=rm*math.tan(turn/2);cc=(corner_z+run,ym-rm)
def ap(rad,theta):return(cc[0]+rad*math.cos(theta),cc[1]+rad*math.sin(theta))
def pv(q):return V(-33,q[1],q[0])
a0=math.pi/2;a1=a0+turn;co=(corner_z+(ym+41.5)*math.tan(tilt),-41.5)
ends=[(co[0]-ht/2*normal[0],co[1]-ht/2*normal[1]),(co[0]+ht/2*normal[0],co[1]+ht/2*normal[1])]
es=[Part.makeLine(pv((-137,ym+ht/2)),pv(ap(hri+ht,a0))),Part.Arc(pv(ap(hri+ht,a0)),pv(ap(hri+ht,(a0+a1)/2)),pv(ap(hri+ht,a1))).toShape(),Part.makeLine(pv(ap(hri+ht,a1)),pv(ends[0])),Part.makeLine(pv(ends[0]),pv(ends[1])),Part.makeLine(pv(ends[1]),pv(ap(hri,a1))),Part.Arc(pv(ap(hri,a1)),pv(ap(hri,(a0+a1)/2)),pv(ap(hri,a0))).toShape(),Part.makeLine(pv(ap(hri,a0)),pv((-137,ym-ht/2))),Part.makeLine(pv((-137,ym-ht/2)),pv((-137,ym+ht/2)))]
hanger=Part.Face(Part.Wire(es)).extrude(V(66,0,0))
for xx in (-17.4625,17.4625):hanger=hanger.cut(cyl(3.75,15,(xx,-24,-148.5),(0,1,0)))
hanger=hanger.cut(box(-20,-22,-142,40,15,5))
hn=A.Rotation(V(1,0,0),-3).multVec(V(0,0,1))
for xx in (-15,15):
 pt=H+A.Rotation(V(1,0,0),-3).multVec(V(xx,15,-.5));hanger=hanger.cut(cyl(4,12,tuple(pt-hn*2),tuple(hn)))
hanger=hanger.removeSplitter()
# Moving hinge uses same M6x16 as fixed leaf;only sheet thickness is gripped.
for xx in (-15,15):
 pt=V(xx,-63.5,H.z-6.5)
 add('Hinge_moving_M6_'+str(xx),cyl(3,16,tuple(pt)).fuse(Part.makeCone(5.965,3,2.965,pt)),sku='M6x16 DIN7991 A2')
 add('Hinge_moving_nut_'+str(xx),nut(xx,-63.5,-165.5+t,10,3.2,(0,0,1),3),sku='DIN439 M6 A2 3.2mm')

# Existing lower-yoke jaw remains sheet metal. Its draw-bolt hole shifts7mm
# toward the tube to clear the larger bend radius of the new base shelf.
front=xzface(rounded(-38,-65,66,45,3),-33.175).extrude(V(0,3.175,0))
for xx in (-22,22):front=front.cut(cyl(2.4,7,(xx,-36,-36),(0,1,0)))
front=front.cut(spring_slot(5.5,-36,8)).removeSplitter()
add('Front_drawbolt',cyl(2.5,70,(x,-99,z),(0,1,0)).fuse(nut(x,-29,z,8,3.5,hole=.01)),'adapter',False,'M5x70 DIN933 A2','Stock bolt:6mm longitudinal adjustment. Two10OD washers and a thin jam nut lock the jaw position;lower nut independently sets spring preload.')
add('Front_slot_top_washer',washer(5,2.65,1,(x,-30,z)),'adapter',False,'DIN125 M5 A2 5.3x10x1')
add('Front_slot_bottom_washer',washer(5,2.65,1,(x,-34.175,z)),'adapter',False,'DIN125 M5 A2 5.3x10x1')
add('Front_slot_jamnut',nut(x,-36.875,z,8,2.7,hole=2.5),'adapter',False,'DIN439 M5 A2 2.7mm')
bottom=P['spring_bottom_y_mm'];wt=P['spring_washer_thickness_mm']
add('Spring_bottom_washer',washer(7.5,2.65,wt,(x,bottom-wt,z)),'adapter',False,'DIN9021 M5 A2 15ODx1.2')
add('Spring_adjust_locknut',nut(x,bottom-wt,z,8,6,(0,-1,0)),'adapter',False,'DIN980 M5 A2 height<=6')
add('Spring_stop_sleeve',washer(4,2.65,20,(x,bottom,z)),'adapter',False,'RAF M0609-5-SS')
coil,upper,L=spring_parts(P)
add('Front_compression_spring',coil,'spring',False,'McMaster2006N318',color=(.49,.52,.54))
add('Spring_top_washer',upper,'spring',False,'DIN9021 M5 A2 15ODx1.2','Bears directly on metal return shelf;lid may be removed without unloading this seat.')

# Printable enclosure: open bottom skirt around metal chassis, two isolated
# mounting webs, four captive-nut lid bosses, and rear clearance for the metal-mounted entry.
def top(zz):return -56.5 if zz<=-38 else (-73.5 if zz>=-18 else -56.5-(zz+38)*17/20)
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
outer=rounded(-45,-170.5,86,204.5,6);inner=rounded(-42,-167.5,80,198.5,3)
shell=xzface(outer,F-t-2.75).extrude(V(0,-56.5-(F-t-2.75),0)).cut(xzface(inner,F-t-4).extrude(V(0,100,0)))
cap=poly([(-38,-56.5),(-18,-73.5),(60,-73.5),(60,10),(-38,10)]).extrude(V(0,0,110));cap.Placement=A.Placement(V(55,0,0),side_rot);shell=shell.cut(cap)
for zz in (-120,22):
 web=box(-42,F-t-2.75,zz-7,80,2.5,14).cut(xzface(rounded(-3.3,zz-5,6.6,10,3.3),F-t-6).extrude(V(0,8,0)))
 shell=shell.fuse(web)
lid_pos=[(-38,-115),(34,-115),(-38,22),(34,22)]
for xx,zz in lid_pos:
 yy=top(zz);boss=cyl(4.75,6.5,(xx,yy-6.5,zz),(0,1,0))
 boss=boss.cut(cyl(1.7,10,(xx,yy-8,zz),(0,1,0)))
 pocket=nut(xx,yy-5.8,zz,5.75,2.8,hole=.01)
 # Nut-loading slot opens toward inside,not outside wall.
 slot=box(xx if xx<0 else xx-8,yy-5.8,zz-3,8,2.8,6)
 shell=shell.fuse(boss).cut(pocket.fuse(slot))
 add('S_lid_nut_'+str(xx)+'_'+str(zz),nut(xx,yy-5.4,zz,5.5,2.4,hole=1.5),sku='DIN934 M3 A2 5.5AFx2.4',note='Captured ordinary nut;cosmetic lid fastener only.')
 add('S_lid_screw_'+str(xx)+'_'+str(zz),cyl(1.5,10,(xx,yy+3,zz),(0,-1,0)).fuse(cyl(2.85,1.65,(xx,yy+3,zz),(0,1,0))),sku='ISO7380 M3x10 A2')
shell=shell.cut(box(-31,-78,-174,61,50,10))
# Clearance only:the fitting seats/seals against metal,not plastic.
shell=shell.cut(cyl(13.5,15,(-16,-94,-177)))
shell=shell.removeSplitter()
section=poly([(-170.5,-56.5),(-38,-56.5),(-18,-73.5),(34,-73.5),(34,-70.5),(-18,-70.5),(-38,-53.5),(-170.5,-53.5)]).extrude(V(0,0,86));section.Placement=A.Placement(V(41,0,0),side_rot)
lid=section.common(xzface(outer,-135).extrude(V(0,120,0)))
lid=lid.cut(xzface(rounded(-28,-17,56,34,6),-135).extrude(V(0,120,0)))
lid=lid.cut(box(-31,-90,-174,61,50,16))
lid=lid.cut(spring_slot(9.5,-65,15))
for xx,zz in lid_pos:lid=lid.cut(cyl(1.8,12,(xx,top(zz)-3,zz),(0,1,0)))
lid=lid.removeSplitter()
assert len(shell.Solids)==len(lid.Solids)==1,('plastic solids',len(shell.Solids),len(lid.Solids))

custom=[('S_metal_base',base,'S01_base','5052-H32',t,'Laser cutting + four bends',True),('Rear_bent_hanger',hanger,'S02_rear_hanger','304 stainless',ht,'Laser cutting + one bend',False),('Front_capture_plate',front,'S03_front_plate','6061-T6',3.175,'Flat laser cutting',False)]
keeper=next(q['base'] for q in items if q['name']=='Front_capture_keeper')
custom.append(('Front_capture_keeper',keeper,'S04_keeper','6061-T6',3.175,'Flat laser cutting',False))
manifest=[]
for name,sh,id,mat,thick,process,moving in custom:
 assert sh.isValid() and len(sh.Solids)==1,(name,len(sh.Solids))
 if name!='Front_capture_keeper':add(name,sh,'follower' if moving else 'adapter',moving,id,process)
 sh.exportStep(str(R/'machining'/f'{id}.step'));sh.exportStep(str(R/'machining'/f'{id}_finished_reference.step'))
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
ul=xl-BA-hb;ur=xr+BA+hb;ule=xl-2*BA-hs-sl;vr=zr-BA-(-55-yc)
outline=[(xl,vr),(xr,vr),(xr,zr+6),(ur,zr+6),(ur,zf),(ul,zf),(ul,-36),(ule,-36),(ule,-78),(ul,-78),(ul,zr+6),(xl,zr+6)]
flat=poly(outline)
holes=[]
for row in mounts:holes.append((row['x'],row['z'],2.4))
for zz in (-120,22):holes.append((0,zz,2.4))
for xx in (-15,15):holes.append((xx,zr-BA-(-63.5-yc),4))
holes.append((-16,zr-BA-(-94-yc),8.25))
# In unfolded return,the far edge atX=-5 maps to the smallest U.
slots=[dict(center_mm=[xl-2*BA-hs-(x-xl),z],width_mm=8.5,travel_mm=6)]
assert len(flat.Faces)==1
for u,v,r in holes:flat=flat.cut(Part.Face(Part.Wire([Part.makeCircle(r,V(u,v,0))])))
for ss in slots:
 u,v=ss['center_mm'];w=ss['width_mm'];flat=flat.cut(rounded(u-w/2,v-3-w/2,w,6+w,w/2))
flat=flat.removeSplitter();assert len(flat.Faces)==1
flat.extrude(V(0,0,t)).exportStep(str(R/'machining/S01_base_flat_reference.step'))
manifest[0].update(flat_dxf='S01_base_0p187_5052.dxf',flat_outline_mm=outline,flat_holes_mm=holes,flat_slots=slots,bend=dict(inside_radius_mm=ri,K_factor=K,rotation_deg=90,count=4,neutral_allowance_mm=BA),flat_reference='S01_base_flat_reference.step')

# Rear developed blank:finished hardpoints match the existing tube/hinge.
tangent=(cc[0]+rm*math.cos(a1),cc[1]+rm*math.sin(a1));sa=-137-cc[0];sb=math.hypot(co[0]-tangent[0],co[1]-tangent[1]);hba=turn*(hri+hk*ht);hL=sa+hba+sb
fixed_y=H.y+15*math.cos(tilt)+(-.5+ht/2)*math.sin(tilt);along=(-(fixed_y-tangent[1])*math.cos(tilt))/math.cos(tilt)**2
manifest[1].update(flat_dxf='S02_hanger_0p125_304.dxf',flat_outline_mm=[(0,0),(13,0),(13,5),(53,5),(53,0),(66,0),(66,hL),(0,hL)],flat_holes_mm=[(33-17.4625,11.5,3.75),(33+17.4625,11.5,3.75),(18,sa+hba+along,4),(48,sa+hba+along,4)],bend=dict(inside_radius_mm=hri,K_factor=hk,rotation_deg=93,count=1,neutral_allowance_mm=hba,bend_center_from_front_mm=sa+hba/2))
for q in items:
 sh=q['base'].copy()
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();native=R/'cad/transom_hybrid_rev_s2.FCStd';doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_hybrid_rev_s2.step'))
def mesh_data(sh):
 mm=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.4,AngularDeflection=.3,Relative=False);vs,fs=mm.Topology
 return dict(vertices=[[round(c,4) for c in v] for v in vs],faces=[list(f) for f in fs])
parts=[{k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|mesh_data(q['base']) for q in items if q['group']!='dynamic']
P['spring_nominal_length_mm']=L;P['drive_mount_stacks']=mounts;P['floor_inside_y_mm']=F
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'machining/manifest.json').write_text(json.dumps(dict(revision='S2',native_file='cad/transom_hybrid_rev_s2.FCStd',assembly_step='cad/transom_hybrid_rev_s2.step',parts=manifest,units='mm',manufacturing_release=False),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),baseline_sha256=SHA,component_count=len(items),CNC_parts=0,metal_custom_parts=4,printed_parts=2,physical_validation=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
print('Built S:',len(items),'components;four sheet-metal pieces,two ASA prints;zero CNC enclosure parts.',flush=True)
