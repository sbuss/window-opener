"""Rev P: value-engineered internal extension springs and shortened retained pivots. Imports Rev I read-only; no historical edits.
FreeCAD Python required. Millimeters; eight flat panel profiles plus fit coupon; no tapped custom holes.
"""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1]; PROJECT=R.parents[1]; OLD=PROJECT/'revisions/rev-i-load-path';V=A.Vector
sys.path.insert(0,str(PROJECT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
D=json.loads((OLD/'output/model_data.json').read_text());P=D['parameters'].copy();T=3.175
OLD_CY=P['roller_base_center_y_mm'];OLD_S=V(P['hinge_x'],P['hinge_y'],0);OLD_ENG=P['engagement_angle_deg']
CY=-(P['pulley_od']/2+25.4-.35);F=CY-27;S=V(18,-54,0);ENG=0
P.update(revision='P — internal extension springs and short pivots',status='Prototype fabrication package; physical clamp fit and commissioning required.',roller_center_y_mm=CY,roller_base_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y,engagement_angle_deg=0,clamp_centres_z_mm=[-145,-40],hinge_stations_z_mm=[-166,-54],hinge_support_spacing_mm=112,plate_thickness_mm=T,clamp_boss_radius_assumed_mm=35,target_preload_total_Nmm=1713.6,spring_sku='2915-0001-0002',spring_fixed_xy_mm=[-26,-47],spring_moving_xy_mm=[-26,-102],spring_anchor_y_range_mm=[-107,-95],spring_eye_plane_offsets_mm=[-5.5,19.675],cover_thickness_mm=1.6)
for k in ['spring_fixed_eye_mm','spring_moving_eye_base_mm','hinge_block_thickness_mm','pivot_eye_thread_engagement_assumed_mm','spring_eye_thread_engagement_assumed_mm']:P.pop(k,None)
# Undo the nominal housing pose on preserved solids to recover original mechanism coordinates.
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
src=A.openDocument(str(OLD/'cad/transom_load_rev_i.FCStd'));doc=A.newDocument('TransomValueRevP');items=[]
meta={q['name']:q for q in D['parts']};removed=[];custom=[]
def add(name,shape,role='follower',moving=True,color=(.70,.74,.77),sku='',note=''):
 assert shape.isValid() and shape.Volume>0,name
 o=doc.addObject('PartDesign::Feature',name);o.Label=name.replace('_',' ');o.Shape=shape
 for k,val in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:o.addProperty('App::PropertyString',k);setattr(o,k,val)
 o.addProperty('App::PropertyBool','SpringMoving');o.SpringMoving=moving
 items.append(dict(name=name,base=shape,group=role,spring_moving=moving,color=color,sku=sku,note=note,opacity=1,ob=o))
 return shape
remove_prefix=('Stock_motor_channel','Hinge_support_plate_','Plate_M4_','Plate_washer_','Plate_nut_','Pivot_mount_M4_','Motor_M4_','Bearing_M4_','Moving_spring_','Moving_anchor_','Stock_pivot_mount_','Common_pivot_shaft','Pivot_retaining_collar','Pipe_clamp','Pipe_liner','Eye_jam','Threaded_pivot','Fixed_spring','Extension_spring')
for o in src.Objects:
 if 'Role' not in o.PropertiesList or o.Role=='dynamic':continue
 name=o.Label.replace(' ','_');q=meta[name]
 if name.startswith(remove_prefix):removed.append(name);continue
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 if o.SpringMoving:
  sh.rotate(OLD_S,V(0,0,1),-OLD_ENG);sh.translate(V(0,CY-OLD_CY,0))
 if name=='GM37_motor_envelope':
  # E-S Motor drawing retrieved 2026-10-14: 7mm eccentricity, L=26.5,
  # 47mm body+encoder, and a 12mm-diameter boss projecting 6mm (not2).
  boss=Part.makeCylinder(6,6,V(0,CY,-78),V(0,0,1)).cut(Part.makeCylinder(3,6,V(0,CY,-78),V(0,0,1)))
  sh=sh.fuse(boss).removeSplitter()
  q=q|{'note':'E-S Motor 37SG-3530-270K-EN drawing archived in research/interface-audit-2026-10-14/motor_drawing.pdf. Verified7mm eccentricity,26.5mm gearbox,47mm rear length and12mm-diameter x6mm boss. Rear connector/wire sweep remains unmodeled.'}
 if name=='GM37_output_shaft':
  sh=Part.makeCylinder(3,21.5,V(0,CY,-78),V(0,0,1)).cut(Part.makeBox(8,2,12.1,V(-4,CY+2.5,-68.5)))
  q=q|{'note':'Manufacturer drawing:6mm D shaft,21.5+/-0.5mm projection,12mm flat from tip. Nominal shaft-end gap1.5mm; tolerance range1–2mm. Coupler insertion12–13mm on motor side.'}
 if name=='Motor_clamp_88':
  # Rev I inverted this clamp about its bore. Restore the supplier mounting
  # orientation: feet DOWN, 24 mm below the bore, onto the 10 mm spacers.
  # Use full-precision STEP datums rather than accumulating legacy transforms.
  sh=Part.read(str(PROJECT/'revisions/rev-g-catalog/cad/vendor/1400-0032-0037 assembly.STEP'))
  origin=V(-1.9497408796570819,21.288738027109744,-13.60181501615898)
  sh.translate(V(0,CY+7,-88)-origin)
  q=q|{'note':'37 mm stock clamp, feet down on two 10 mm spacers. Bore is 24 mm above feet; motor body is 7 mm above output axis. M4x18 screws engage nominally 4.825 mm. Corrected inverted legacy placement; see motor_mount_checks.json.'}
 add(name,sh,o.Role,o.SpringMoving,q['color'],q['sku'],q['note'])
A.closeDocument(src.Name)
def poly(points):return Part.Face(Part.makePolygon([V(x,y,0) for x,y in points+[points[0]]]))
def rect(x,y,w,h):return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def drill(face,x,y,d):return face.cut(Part.Face(Part.Wire(Part.makeCircle(d/2,V(x,y,0)))))
def tslot(face,u,nut_bottom=9,tip=22):
 # Open notch from tab end, cross-pocket for standard M4 hex nut, and tip clearance.
 return face.cut(rect(u-2.25,-4,4.5,tip+4).fuse(rect(u-3.75,nut_bottom,7.5,3.6))).removeSplitter()
def cyl(r,h,p,u=(0,0,1)):return Part.makeCylinder(r,h,V(*p),V(*u))
def ring(ro,ri,h,p,u=(0,0,1)):return cyl(ro,h,p,u).cut(cyl(ri,h,p,u))
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a;return Part.makeCylinder(r,u.Length,a,u.normalize())
# Two direct pipe attachments carry a short flat backbone. No eyes, third clamp or long shaft.
spine=rect(-31,-190,65,160)
for z in (-145,-40):spine=drill(spine,0,z,10)
# Spring reaction enters extended fixed ears, not the roof skin.
# Stock-clamp grip dimensions retained as a candidate, but its connection is completely changed.
for z in (-145,-40):
 rr=P['tube_od']/2;w=23.01875
 liner=ring(rr+2.5,rr,w,(0,0,z-w/2));band=ring(rr+4,rr+2.5,w,(0,0,z-w/2))
 # Schematic factory-welded nut attachment. Derive its root from the band
 # radius; the former hard-coded19mm root left a1.313mm air gap.
 # These are continuity/envelope assumptions, NOT supplier dimensions.
 boss_root=rr+3
 boss=ring(7,4.7625,35-boss_root,(0,-boss_root,z),(0,-1,0))
 ends=[cyl(6,w,(x,0,z-w/2)) for x in (-24,24)]
 webs=[Part.makeBox(24-boss_root,4,w,V(x,-2,z-w/2)) for x in (boss_root,-24)]
 clamp=band.multiFuse([boss]+ends+webs).removeSplitter()
 assert len(clamp.Solids)==1,'Disconnected schematic clamp attachment'
 add('Direct_pipe_clamp_'+str(z),clamp,'adapter',False,sku='CADDY454005 candidate',note='SCHEMATIC STOCK CLAMP ENVELOPE, NOT VENDOR CAD. Factory-welded cap-nut connection and closure webs represented continuously. Their shapes,35mm seating offset, thread depth and closure dimensions are assumptions; no custom welding instructed. Confirm actual part before ordering plates. Supply and torque grip unqualified.')
 add('Direct_pipe_liner_'+str(z),liner,'adapter',False,(.12,.13,.13),sku='included liner')
 # 3/8-16 short mounting bolt through spine into female clamp boss. No eye/standoff.
 sh=cyl(4.7625,16,(0,-38.175,z),(0,1,0)).fuse(cyl(7,5,(0,-43.175,z),(0,1,0)))
 add('Direct_mount_bolt_'+str(z),sh,'adapter',False,sku='3/8-16 x5/8 bolt envelope',note='Assumes12.825mm female engagement; actual depth must be checked.')
# Broad fixed ears reach only12mm below the spine to the hinge axis.
fixed=poly([(-23,-3),(27,-3),(27,0),(30,0),(30,50),(11,50),(11,25),(-23,25),(-31,12),(-31,0),(-23,0)])
# Local heights point down from spine; shaft center at12mm.
fixed=drill(fixed,18,15.825,7.8) # Finish-ream 8 H7 after laser cutting; CAD assembly uses finished hole.
for x in (-14,-1):fixed=tslot(fixed,x,7,18)
for z in (-166,-54):
 spine=spine.cut(rect(-23.25,z-.25,50.5,3.675))
 for x in (-14,-1):spine=drill(spine,x,z+T/2,4.5)
# Moving base remains narrow; two cross ribs connect its drive to the internal hinge.
base=rect(-32,-189,64,236)
for z in (-88,-24,24):
 for x in (-16,16):base=drill(base,x,z,4.5)
# The pivot is above and close to the drive, rather than far to its side.
move=poly([(-32,0),(-23,0),(-23,-3),(25,-3),(25,0),(28,0),(28,72),(23,76),(13,76),(8,72),(8,57),(-12,57),(-12,43),(-32,43)])
move=drill(drill(move,18,S.y-F,7.8),0,27,28)
for x in (-12,18):move=tslot(move,x,9,22)
for z in (-160,-48):
 base=base.cut(rect(-23.25,z-.25,48.5,3.675))
 for x in (-12,18):base=drill(base,x,z+T/2,4.5)
# Extension spring anchors: fixed round hole, adjustable moving eye on left edge.
FIX=V(-26,-47,0);MOV=V(-26,-102,0)
def arcslot(cx,cy,rad,a,b,w):
 def pt(r,t):return V(cx+r*math.cos(t),cy+r*math.sin(t),0)
 oa,ob=pt(rad+w/2,a),pt(rad+w/2,b);ia,ib=pt(rad-w/2,a),pt(rad-w/2,b)
 cb=pt(rad,b);ca=pt(rad,a)
 eb=cb+V(-math.sin(b),math.cos(b),0)*w/2;ea=ca-V(-math.sin(a),math.cos(a),0)*w/2
 return Part.Face(Part.Wire([Part.Arc(oa,pt(rad+w/2,(a+b)/2),ob).toShape(),Part.Arc(ob,eb,ib).toShape(),Part.Arc(ib,pt(rad-w/2,(a+b)/2),ia).toShape(),Part.Arc(ia,ea,oa).toShape()]))
fixed=drill(fixed,FIX.x,-38.175-FIX.y,4.5)
# Adjustment now at moving eye:48–60mm nominal eye separation.
move=move.cut(rect(-28.25,-107-F,4.5,12).fuse(Part.Face(Part.Wire(Part.makeCircle(2.25,V(-26,-107-F,0))))).fuse(Part.Face(Part.Wire(Part.makeCircle(2.25,V(-26,-95-F,0)))))).removeSplitter()
# Stock sleeved stop pin in an arc slot limits manual release; no spring over-winding.
STOP=S+V(4,-17,0);stopa=math.atan2(-17,4);stopr=math.hypot(4,17)
fixed=drill(fixed,STOP.x,-38.175-STOP.y,4.5)
move=move.cut(arcslot(S.x,S.y-F,stopr,stopa-math.radians(8),stopa,6.5))
# Swept coupler relief in fixed ear, including 1mm radial clearance beyond10mm envelope.
for degrees in range(10):
 t=math.radians(degrees);dx=-S.x;dy=CY-S.y
 cx=S.x+dx*math.cos(t)-dy*math.sin(t);cy=S.y+dx*math.sin(t)+dy*math.cos(t)
 fixed=drill(fixed,cx,-38.175-cy,22)
fixed=fixed.removeSplitter()
# Enclosure: all flat pieces, no undeveloped bending assumptions.
outline=[(-194,-49),(-188,-43),(-41,-43),(-15,-75),(50.175,-75),(50.175,-127),(-194,-127)]
coverface=poly(outline)
for z in (-140,0):coverface=drill(coverface,z,F-T/2,4.5)
# Side skins locate on end-panel tabs, and screw into captured nuts in base edge pockets.
for z in (-192.175,47):
 for y in (-105,-88):coverface=coverface.cut(rect(z-.25,y-.25,3.675,8.5))
def edge_slot(face,x,z,axis,sign):
 # Open T slot, 20 mm deep, M4 nut 10 mm in from edge.
 pts=[(0,-2.25),(20,-2.25),(20,2.25),(0,2.25)]
 def xf(u,v):return (x+sign*u,z+v) if axis=='x' else (x+v,z+sign*u)
 q=poly([xf(u,v) for u,v in pts]);r=poly([xf(u,v) for u,v in [(8.2,-3.75),(11.8,-3.75),(11.8,3.75),(8.2,3.75)]])
 return face.cut(q.fuse(r))
for z in (-140,0):
 for x,sgn in ((-32,1),(32,-1)):base=edge_slot(base,x,z,'x',sgn)
for x in (-16,16):
 for z,sgn in ((-189,1),(47,-1)):base=edge_slot(base,x,z,'z',sgn)
def end_panel(top):
 pts=[(-32,-127),(32,-127)]
 for y in (-105,-88):pts.extend([(32,y),(33.4,y),(33.4,y+8),(32,y+8)])
 pts.extend([(32,top),(-32,top)])
 for y in (-88,-105):pts.extend([(-32,y+8),(-33.4,y+8),(-33.4,y),(-32,y)])
 q=poly(pts)
 for x in (-16,16):q=drill(q,x,F-T/2,4.5)
 return q
rear=end_panel(-43);front=end_panel(-75)
# Rear cable grommet: M12 cable gland, 12.5 mm hole, below the spring and clear of motor.
rear=drill(rear,-18,-108,12.5)
# Front roof is a short flat cantilever fastened to the nose end panel.
for x in (-20,20):
 # Same captured-nut edge joint, rotated into XY plane.
 front=edge_slot(front,x,-75,'z',-1)
nose=rect(-32,20,64,34)
for x in (-20,20):nose=drill(nose,x,48.5875,4.5)
flat_specs=[('P01_backbone',spine,1,T),('P02_fixed_ear',fixed,2,T),('P03_cradle',base,1,T),('P04_moving_rib',move,2,T),('P05_side_skin',coverface,2,1.6002),('P06_rear',rear,1,T),('P07_front',front,1,T),('P08_nose_roof',nose,1,1.6002)]
# Matching fit coupon: check tab clearance, nut pocket and finish-ream operation first.
coupon=rect(0,0,90,38)
for x,d in ((10,4.5),(28,7.8),(46,10),(62,6.4)):coupon=drill(coupon,x,12,d)
coupon=coupon.cut(rect(8,23,28,3.675));coupon=tslot(coupon,80,9,22)
flat_specs.append(('P09_fit_coupon',coupon,1,T))
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
def dxf(face,path):
 codes=[]
 def emit(code,val):codes.extend([str(code),str(val)])
 emit(0,'SECTION');emit(2,'HEADER');emit(9,'$ACADVER');emit(1,'AC1015');emit(9,'$INSUNITS');emit(70,4);emit(0,'ENDSEC');emit(0,'SECTION');emit(2,'ENTITIES')
 for edge in face.Edges:
  if type(edge.Curve).__name__=='Circle':
   c=edge.Curve.Center;r=edge.Curve.Radius
   emit(0,'CIRCLE' if edge.isClosed() else 'ARC');emit(8,0);emit(10,c.x);emit(20,c.y);emit(30,0);emit(40,r)
   if not edge.isClosed():
    p0=edge.valueAt(edge.FirstParameter);p1=edge.valueAt(edge.LastParameter);pm=edge.valueAt((edge.FirstParameter+edge.LastParameter)/2)
    a=math.atan2(p0.y-c.y,p0.x-c.x)%(2*math.pi);b=math.atan2(p1.y-c.y,p1.x-c.x)%(2*math.pi);m=math.atan2(pm.y-c.y,pm.x-c.x)%(2*math.pi)
    if (m-a)%(2*math.pi)>(b-a)%(2*math.pi):a,b=b,a
    emit(50,math.degrees(a));emit(51,math.degrees(b))
  else:
   a,b=edge.Vertexes[0].Point,edge.Vertexes[-1].Point
   emit(0,'LINE');emit(8,0)
   for code,val in [(10,a.x),(20,a.y),(30,0),(11,b.x),(21,b.y),(31,0)]:emit(code,val)
 emit(0,'ENDSEC');emit(0,'EOF');path.write_text('\n'.join(codes)+'\n')
cutmeta=[]
for name,face,qty,thick in flat_specs:
 assert face.isValid() and len(face.Faces)==1,(name,len(face.Faces))
 flat=face.copy();flat.translate(V(-flat.BoundBox.XMin,-flat.BoundBox.YMin,0))
 dxf(flat,R/'cut-files'/f'{name}.dxf');flat.extrude(V(0,0,thick)).exportStep(str(R/'cut-files'/f'{name}.step'))
 cutmeta.append(dict(id=name,quantity=qty,thickness_mm=thick,material='5052-H32 aluminum' if name in ('P05_side_skin','P08_nose_roof') else '6061-T6 aluminum',bounds_mm=[flat.BoundBox.XLength,flat.BoundBox.YLength],area_mm2=flat.Area,volume_mm3=flat.Area*thick,mass_g=flat.Area*thick*.0027,dxf=f'{name}.dxf',step=f'{name}.step'))
def flatpart(face,name,pos,rot,thick,moving=True,sku=''):
 sh=face.extrude(V(0,0,thick));sh.Placement=A.Placement(V(*pos),rot)
 custom.append(name);return add(name,sh,'follower' if moving else 'adapter',moving,(.62,.73,.77),sku,'Custom carriage plate; tab-joint fit and strength unqualified.')
I=A.Rotation()
flatpart(spine,'Custom_fixed_backbone',(0,-35,0),A.Rotation(V(1,0,0),90),T,False,'P01')
# fixed ear local +Y downward, +Z thickness forward.
for z in (-166,-54):flatpart(drill(fixed,18,15.825,8),'Custom_fixed_ear_'+str(z),(0,-38.175,z+T),A.Rotation(V(1,0,0),180),T,False,'P02')
flatpart(base,'Custom_motor_cradle',(0,F,0),A.Rotation(V(1,0,0),90),T,True,'P03')
for z in (-160,-48):flatpart(drill(move,18,S.y-F,8),'Custom_moving_rib_'+str(z),(0,F,z),I,T,True,'P04')
for x in (-32,33.6002):
 sh=coverface.extrude(V(0,0,1.6002));sh.Placement=A.Placement(V(x,0,0),side_rot)
 add('Enclosure_side_'+str(x),sh,sku='P05',color=(.76,.77,.75),note='Flat skin with base-edge bolts and end-panel locating tabs.')
flatpart(rear,'Enclosure_rear',(0,0,-192.175),I,T,True,'P06')
flatpart(front,'Enclosure_front',(0,0,47),I,T,True,'P07')
flatpart(nose,'Enclosure_nose',(0,-73.3998,0),A.Rotation(V(1,0,0),90),1.6002,True,'P08')
# Catalog 6x20 shoulder screws with M5 nuts, bushings and shimmed axial retention.
# No torsion-spring mandrel; forward axial-retention spacer only.
for z in (-166,-54):
 start=z-1;end=start+20
 add('Internal_pivot_pin_'+str(z),cyl(3,20,(18,S.y,start)).fuse(cyl(5,3,(18,S.y,start-3))).fuse(cyl(2.5,6,(18,S.y,end))), 'adapter',False,sku='90323A338')
 add('Internal_M5_endwasher_'+str(z),ring(5,2.65,1,(18,S.y,end)),'adapter',False,sku='DIN125 M5')
 add('Internal_M5_locknut_'+str(z),ring(4.62,2.5,5,(18,S.y,end+1)),'adapter',False,sku='DIN985 M5')
 # QFM-0608-03: 3 total length incl 1 flange, 2 mm cylindrical bearing engagement.
 add('Internal_fixed_bush_'+str(z),ring(6,3.025,1,(18,S.y,z-1)).fuse(ring(4,3.025,2,(18,S.y,z))), 'adapter',False,sku='QFM-0608-03')
 add('Internal_moving_bush_'+str(z),ring(4,3.025,2,(18,S.y,z+6+T-2)).fuse(ring(6,3.025,1,(18,S.y,z+6+T))), sku='QFM-0608-03')
 # Fixed flange against head. Moving flange, 8mm spacer and 0.5mm shim leave0.325mm nominal endplay.
 for k,(pos,length) in enumerate(((z+6+T+1,8),(z+6+T+9,.5))):
  add(f'Internal_shaft_spacer_{z}_{k}',ring(4.5 if length==.5 else 4,3.05,length,(18,S.y,pos)),'adapter',False,sku='2807-0609-0500' if length==.5 else '1521-0008-0080')
 # Release stop: stationary M4 pin and stock 8mm sleeve through moving arc slot.
 stopsh=cyl(2,16,(STOP.x,STOP.y,z)).fuse(cyl(3.8,2.2,(STOP.x,STOP.y,z-2.2)))
 add('Internal_stop_screw_'+str(z),stopsh,'adapter',False,sku='M4x16 ISO7380')
 add('Internal_stop_sleeve_'+str(z),ring(3,2.1,8,(STOP.x,STOP.y,z+T)),'adapter',False,sku='1502-0006-0080')
 add('Internal_stop_nut_'+str(z),ring(4.04,2,3.2,(STOP.x,STOP.y,z+T+8)),'adapter',False,sku='DIN934 M4; threadlocker')
 # Rear eye pins extend behind the rear ear; front pins extend toward the wheel,
 # locating the front spring in the gap between coupling and rear bearing post.
 for j,(pt,platez) in enumerate(((FIX,z),(MOV,z+6))):
  tag=f'Extension_anchor_{z}_{j}';role='adapter' if j==0 else 'follower';moving=j==1
  if z==-166:
   L=20 if j==0 else 25
   add(tag+'_screw',cyl(2,L,(pt.x,pt.y,platez+T),(0,0,-1)).fuse(cyl(3.8,2.2,(pt.x,pt.y,platez+T))),role,moving,sku=f'ISO7380-1 M4x{L}')
   add(tag+'_clampnut',ring(4.04,2,3.2,(pt.x,pt.y,platez-3.2)),role,moving,sku='DIN934 M4')
   if j:add(tag+'_spacer',ring(3,2.1,6,(pt.x,pt.y,z-3.2)),role,moving,sku='1502-0006-0060')
   positions=(z-4.2,z-7.8);retz=z-11;eye_z=z-5.5
  else:
   L=30 if j==0 else 20;length=11 if j==0 else 5
   add(tag+'_screw',cyl(2,L,(pt.x,pt.y,platez)).fuse(cyl(3.8,2.2,(pt.x,pt.y,platez-2.2))),role,moving,sku=f'ISO7380-1 M4x{L}')
   add(tag+'_spacer',ring(3,2.1,length,(pt.x,pt.y,platez+T)),role,moving,sku=f'1502-0006-{length*10:04}')
   # Nut locks the spacer/bolt to the plate. Its forward face seats the inner washer.
   # Front fixed11 and moving5 spacers give identical nut / eye planes.
   add(tag+'_clampnut',ring(4.04,2,3.2,(pt.x,pt.y,platez+T+length)),role,moving,sku='DIN934 M4')
   positions=(z+17.375,z+20.975);retz=z+21.975;eye_z=z+19.675
  for k,zz in enumerate(positions):add(tag+'_washer_'+str(k),ring(4.5,2.15,1,(pt.x,pt.y,zz)),role,moving,sku='DIN125A M4')
  add(tag+'_retainer',ring(4.04,2,3.2,(pt.x,pt.y,retz)),role,moving,sku='DIN934 M4; threadlocker')
 sys.path.insert(0,str(R/'cad'))
 from spring_geometry import spring_shape
 sh=spring_shape((-26,-47,eye_z),(-26,-102,eye_z))
 add('Extension_spring_'+str(z),sh,'spring',False,(.53,.55,.54),sku='2915-0001-0002',note='8mm OD;48–80mm eyes;1.2mm wire/4.2mm eye ID from vendor STEP. Nominal loaded envelope; set preload using purchased spring calibration.')
# Six drive-mount screws retained; broad tabs attach fixed and moving ribs.
def screw(name,p,u,length,moving=True):
 b=V(*p);a=V(*u);return add(name,Part.makeCylinder(2,length,b,a).fuse(Part.makeCylinder(3.5,4,b-a*4,a)),'follower' if moving else 'adapter',moving,sku=f'M4 x {length}')
def nut_y(name,x,y,z,moving=True):
 rr=7/math.sqrt(3);pts=[V(x+rr*math.cos(i*math.pi/3+math.pi/6),y,z+rr*math.sin(i*math.pi/3+math.pi/6)) for i in range(6)];pts.append(pts[0])
 return add(name,Part.Face(Part.makePolygon(pts)).extrude(V(0,3.2,0)).cut(cyl(2,3.2,(x,y,z),(0,1,0))),'follower' if moving else 'adapter',moving,sku='M4 DIN934 plain nut')
for z in (-88,-24,24):
 for x in (-16,16):screw(f'Base_M4_{z}_{x}',(x,F-T,z),(0,1,0),18 if z==-88 else 12)
for z in (-160,-48):
 for x in (-12,18):
  zz=z+T/2;add(f'Joint_washer_m_{z}_{x}',ring(6,2.15,1,(x,F-T-1,zz),(0,1,0)))
  screw(f'Joint_M4_m_{z}_{x}',(x,F-T-1,zz),(0,1,0),25);nut_y(f'Joint_nut_m_{z}_{x}',x,F+9.2,zz)
for z in (-166,-54):
 for x in (-14,-1):
  zz=z+T/2;add(f'Joint_washer_f_{z}_{x}',ring(4.5,2.15,1,(x,-35,zz),(0,1,0)),'adapter',False)
  screw(f'Joint_M4_f_{z}_{x}',(x,-34,zz),(0,-1,0),20,False);nut_y(f'Joint_nut_f_{z}_{x}',x,-48.575,zz,False)
# Enclosure fasteners: edge screws and captured M4 nuts. No glue or welding.
def hardware_axis(name,p,u,L,offset=10.0002):
 u=V(*u);b=V(*p)
 add(name+'_screw',Part.makeCylinder(2,L,b,u).fuse(Part.makeCylinder(3.5,4,b-u*4,u)),sku=f'M4x{L} ISO4762')
 # Nut orientation has flat faces parallel to the thin plate; transverse protrusion is intentional.
 rot=A.Rotation(V(0,1,0),u);phase=0 if abs(u.x)>.5 else math.pi/6;n=Part.makePolygon([V(7/math.sqrt(3)*math.cos(i*math.pi/3+phase),0,7/math.sqrt(3)*math.sin(i*math.pi/3+phase)) for i in range(7)])
 sh=Part.Face(n).extrude(V(0,3.2,0)).cut(cyl(2,3.2,(0,0,0),(0,1,0)));sh.Placement=A.Placement(b+u*offset,rot)
 add(name+'_nut',sh,sku='DIN934 M4')
for z in (-140,0):
 for sign in (-1,1):hardware_axis(f'Enclosure_side_bolt_{z}_{sign}',(sign*33.6002,F-T/2,z),(-sign,0,0),16)
# End bolts start flush on outer faces; nut station specified independently by edge depth.
for x in (-16,16):
 hardware_axis(f'Enclosure_rear_bolt_{x}',(x,F-T/2,-192.175),(0,0,1),20,11.575)
 hardware_axis(f'Enclosure_front_bolt_{x}',(x,F-T/2,50.175),(0,0,-1),20,11.575)
for x in (-20,20):hardware_axis(f'Enclosure_roof_bolt_{x}',(x,-73.3998,48.5875),(0,-1,0),16)
# Pose all solids exactly as Rev I; retain straight screw and housing swivel.
pose,placement=bodyplace(P['nominal_crank_angle_deg'])
for q in items:
 sh=q['base'].copy()
 if q['spring_moving']:sh.rotate(S,V(0,0,1),ENG)
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=placement.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color'];q['ob'].Visibility=q['group']!='glazing'
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a;return Part.makeCylinder(r,u.Length,a,u.normalize())
b,c=pose['B'],pose['C']
for x in (-16,16):add('Crank_'+str(x).replace('-','m'),rod((x,c[1],c[2]),(x,b[1],b[2]),8),'dynamic',False,(.57,.59,.55))
add('Crank_pin',rod((-20,b[1],b[2]),(20,b[1],b[2]),5),'dynamic',False)
add('Straight_screw',rod(body_point(P,pose,(0,0,P['pulley_width']/2)),b,6.35),'dynamic',False)
for role in set(q['group'] for q in items):
 group=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:group.addObject(q['ob'])
doc.recompute();doc.saveAs(str(R/'cad/transom_value_rev_p.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_value_rev_p.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(R/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'cut-files/manifest.json').write_text(json.dumps(dict(units='mm',parts=cutmeta,finish='Deburred bare aluminum; optional clear anodize after fit test',status='Prototype quote package; physical fit gates apply',service='All profiles flat. No bending, countersinking or tapping. P02/P04 require finish-reaming 8 H7 pivot holes after cutting; DXFs contain 7.8mm pilots.'),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(removed_parts=removed,custom_parts=custom,custom_plate_mass_g=sum(q['mass_g']*q['quantity'] for q in cutmeta),old_model_sha256=hashlib.sha256((OLD/'cad/transom_load_rev_i.FCStd').read_bytes()).hexdigest(),part_count=len(items),old_geometry_preserved=True,previous_revision='O',manufacturing_release=False),indent=2)+'\n')
print('Built Rev P',len(items),'shapes;',len(cutmeta),'unique cut profiles')
