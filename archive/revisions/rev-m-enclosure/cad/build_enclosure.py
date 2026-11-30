"""Rev M: structural enclosure with stock clamps, bearing posts and pivot mounts. Imports Rev I read-only; no historical edits.
FreeCAD Python required. Millimeters; five flat structural panels and one two-bend roof; no tapped custom holes.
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
CY=-(P['pulley_od']/2+25.4-.35);F=CY-27;S=V(57.175,-50,0);ENG=0
P.update(roller_center_y_mm=CY,roller_base_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y,engagement_angle_deg=ENG,clamp_centres_z_mm=[-93.5,-29.5],spring_fixed_eye_mm=[-46,-56,-54.8],spring_moving_eye_base_mm=[-36,F+12,-80])
P.update(revision='M — structural enclosure',status='Vented structural aluminum enclosure study. Heat, humidity, dust performance and mount strength not physically qualified.',plate_thickness_mm=T)
P.update(clamp_centres_z_mm=[-93.5,-29.5,-62],clamp_boss_radius_assumed_mm=35,pivot_eye_thread_engagement_assumed_mm=35+50.8-S.Length,spring_eye_thread_engagement_assumed_mm=35+50.8-math.hypot(46,56),moving_cheek_mm=T,moving_pilot_mm=14.2)
# Undo the nominal housing pose on preserved solids to recover original mechanism coordinates.
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
src=A.openDocument(str(OLD/'cad/transom_load_rev_i.FCStd'));doc=A.newDocument('TransomEnclosureRevM');items=[]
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
# Flat structural enclosure panels: the right wall carries the two stock pivot mounts.
# Local side-panel coordinates are (Z, height above floor). Tabs pass through the base.
base=rect(-35,-166,74,220)
for z in (-88,-24,24):
 for x in (-16,16):base=drill(base,x,z,4.5)
right_joints=(-130,-50,40);left_joints=(-116,-44,40)
roof_high=-48;roof_low=-74
side_outline=[(-162,0),(50,0),(50,roof_low-F),(-36,roof_low-F),(-62,roof_high-F),(-162,roof_high-F)]
def side(joints,right=False):
 pts=[(-162,0)]
 for z in sorted(joints):pts.extend([(z-10,0),(z-10,-3),(z+10,-3),(z+10,0)])
 pts.extend([(50,0),(50,roof_low-F)])
 if right:pts.extend([(-35,roof_low-F),(-35,-28-F),(-75,-28-F),(-75,roof_high-F),(-99,roof_high-F),(-99,-28-F),(-139,-28-F),(-139,roof_high-F)])
 else:pts.extend([(-36,roof_low-F),(-62,roof_high-F)])
 pts.append((-162,roof_high-F));face=poly(pts)
 if right:
  for z in (-119,-55):
   for y in (-66,-34):face=drill(face,z,y-F,4.5)
 for z in joints:face=tslot(face,z,9,22)
 for z,y in ((-153,roof_high),(30,roof_low)):
  h=y-F;face=face.cut(rect(z-2.25,h-21,4.5,21.1)).cut(rect(z-3.75,h-12.6,7.5,3.6))
 for z in (-145,-72,-15,5):face=face.cut(rect(z-4,25,8,3.5))
 if not right:
  face=drill(face,-80,12,4.5)
  face=face.cut(poly([(-64,roof_high-F),(-64,roof_high-F-1.5),(-36,roof_low-F-1.5),(-34,roof_low-F-1.5),(-34,roof_high-F)]))
 return face.removeSplitter()
right=side(right_joints,True);left=side(left_joints)
for x,joints in ((31.5875,right_joints),(-28.4125,left_joints)):
 for z in joints:base=drill(base.cut(rect(x-1.8375,z-10.25,3.675,20.5)),x,z,4.5)
def baffle(top,z):
 pts=[(-26,0)]
 for x in (-18,20):pts.extend([(x-5,0),(x-5,-3),(x+5,-3),(x+5,0)])
 pts.extend([(29,0),(29,top-F),(-26,top-F)]);face=poly(pts)
 for x in (-18,20):
  face=tslot(face,x,7,18)
  global base;base=drill(base.cut(rect(x-5.25,z-.25,10.5,3.675)),x,z+T/2,4.5)
 return face.removeSplitter()
rear=baffle(-51,-162);front=baffle(-77,50)
# Cable egress at rear, with space for edge protection and a separate strain-relief clip.
rear=rear.cut(rect(-7,-61-F,14,11)).removeSplitter()
# Two opposite 45 degree bends, radius and K factor based on SCS .063 inch 5052 chart.
RT=1.6002;RI=.889;K=.42;RM=RI+RT/2;ang=math.pi/4;setback=RM*math.tan(ang/2)
yh=roof_high+RT/2;yl=roof_low+RT/2
p0=(-170,yh);p1=(-62-setback,yh);c1=(p1[0],yh-RM)
p2=(c1[0]+RM/math.sqrt(2),c1[1]+RM/math.sqrt(2))
p3=(-36-setback/math.sqrt(2),yl+setback/math.sqrt(2));c2=(-36+setback,yl+RM);p4=(c2[0],yl);p5=(58,yl)
def pt(p):return V(p[0],p[1],0)
def offsetline(a,b,o):
 dz,dy=b[0]-a[0],b[1]-a[1];ll=math.hypot(dz,dy);n=(-dy/ll,dz/ll)
 return (a[0]+o*n[0],a[1]+o*n[1]),(b[0]+o*n[0],b[1]+o*n[1])
def boundary(o):
 a,b=offsetline(p0,p1,o);c,d=offsetline(p2,p3,o);e,f=offsetline(p4,p5,o)
 mid1=(c1[0]+(RM+o)*math.sin(ang/2),c1[1]+(RM+o)*math.cos(ang/2))
 mid2=(c2[0]-(RM-o)*math.sin(ang/2),c2[1]-(RM-o)*math.cos(ang/2))
 return [Part.makeLine(pt(a),pt(b)),Part.Arc(pt(b),pt(mid1),pt(c)).toShape(),Part.makeLine(pt(c),pt(d)),Part.Arc(pt(d),pt(mid2),pt(e)).toShape(),Part.makeLine(pt(e),pt(f))],a,f
upper,ua,uf=boundary(RT/2);lower,la,lf=boundary(-RT/2)
edges=upper+[Part.makeLine(pt(uf),pt(lf))]
for edge in reversed(lower):edge.reverse();edges.append(edge)
edges.append(Part.makeLine(pt(la),pt(ua)))
roof_section=Part.Face(Part.Wire(edges));roof=roof_section.extrude(V(0,0,73))
roof.Placement=A.Placement(V(38,0,0),A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY'))
# Flat development: straight tangents plus neutral-axis bend allowances.
L1=p1[0]-p0[0];L2=math.dist(p2,p3);L3=p5[0]-p4[0];BA=ang*(RI+K*RT);UL=L1+L2+L3+2*BA
unfold=lambda z:z-p0[0] if z<=p1[0] else L1+2*BA+L2+z-p4[0]
roof_flat=rect(-35,0,73,UL)
# Hinge towers protrude above the roof along its right edge; leave one long relief.
roof=roof.cut(Part.makeBox(15,120,110,V(26,-120,-142)))
roof_flat=roof_flat.cut(rect(26,unfold(-142),15,unfold(-32)-unfold(-142)))
roof=roof.cut(Part.makeBox(13,120,46,V(-35,-120,-78)))
roof_flat=roof_flat.cut(rect(-35,unfold(-78),13,unfold(-32)-unfold(-78)))
roof=roof.cut(Part.makeBox(54,80,34,V(-27,-120,-17)))
roof_flat=roof_flat.cut(rect(-27,unfold(-17),54,34))
for x in (-28.4125,31.5875):
 for z in (-153,30):
  roof=roof.cut(cyl(2.25,120,(x,-130,z),(0,1,0)));roof_flat=drill(roof_flat,x,unfold(z),4.5)
roof=roof.removeSplitter();roof_flat=roof_flat.removeSplitter()
flat_specs=[('M01_base',base,1,T),('M02_hinge_wall',right,1,T),('M03_spring_wall',left,1,T),('M04_rear_baffle',rear,1,T),('M05_front_baffle',front,1,T),('M06_stepped_roof',roof_flat,1,RT)]
def dxf(face,path):
 codes=[]
 def emit(code,val):codes.extend([str(code),str(val)])
 emit(0,'SECTION');emit(2,'HEADER');emit(9,'$ACADVER');emit(1,'AC1015');emit(9,'$INSUNITS');emit(70,4);emit(0,'ENDSEC');emit(0,'SECTION');emit(2,'ENTITIES')
 for edge in face.Edges:
  if type(edge.Curve).__name__=='Circle':
   c=edge.Curve.Center;r=edge.Curve.Radius
   emit(0,'CIRCLE' if edge.isClosed() else 'ARC');emit(8,0);emit(10,c.x);emit(20,c.y);emit(30,0);emit(40,r)
   if not edge.isClosed():
    a,b=edge.FirstParameter,edge.LastParameter
    emit(50,math.degrees(a)%360);emit(51,math.degrees(b)%360)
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
 cutmeta.append(dict(id=name,quantity=qty,thickness_mm=thick,material='5052-H32 aluminum' if name.startswith('M06') else '6061-T6 aluminum',bounds_mm=[flat.BoundBox.XLength,flat.BoundBox.YLength],area_mm2=flat.Area,volume_mm3=flat.Area*thick,mass_g=flat.Area*thick*.0027,dxf=f'{name}.dxf',step=f'{name}.step'))
def flatpart(face,name,pos,rot,thick,moving=True,sku=''):
 sh=face.extrude(V(0,0,thick));sh.Placement=A.Placement(V(*pos),rot)
 custom.append(name);return add(name,sh,'follower' if moving else 'adapter',moving,(.62,.73,.77),sku,'Custom carriage plate; tab-joint fit and strength unqualified.')
I=A.Rotation()
flatpart(base,'Custom_enclosure_base',(0,F,0),A.Rotation(V(1,0,0),90),T,sku='M01')
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
flatpart(right,'Custom_hinge_wall',(33.175,F,0),side_rot,T,sku='M02')
flatpart(left,'Custom_spring_wall',(-26.825,F,0),side_rot,T,sku='M03')
flatpart(rear,'Custom_rear_baffle',(0,F,-162),I,T,sku='M04')
flatpart(front,'Custom_front_baffle',(0,F,50),I,T,sku='M05')
custom.append('Enclosure_roof');add('Enclosure_roof',roof,sku='M06',note='Removable 5052 roof; two opposite45 degree bends. Thermal and dust performance untested.',color=(.78,.80,.78))
roof.exportStep(str(R/'cut-files/M06_stepped_roof_formed.step'))
(R/'cut-files/bend_spec.json').write_text(json.dumps(dict(material='5052-H32',thickness_mm=RT,inside_radius_assumed_mm=RI,k_factor=K,bend_allowance_45_mm=BA,flat_length_mm=UL,bend_centres_from_rear_mm=[L1+BA/2,L1+BA+L2+BA/2],bend_angles_deg=[45,-45],note='Study flat development. Supplier chart radius is for 90 degree bends; supplier must confirm 45 degree tooling, reliefs and development before ordering.'),indent=2))
# Purchased split rings and 2-inch rod-end eyes. Body/boss are packaging envelopes.
# Manufacturer B=29/32 inch axial band width; other detailed dimensions not provided.
def stock_clamp(z,c):
 u=V(c.x,c.y,0).normalize();v=V(-u.y,u.x,0);r=P['tube_od']/2;w=23.01875
 liner=ring(r+2.5,r,w,(0,0,z-w/2));band=ring(r+4,r+2.5,w,(0,0,z-w/2))
 boss=ring(7,4.7625,16,tuple(V(0,0,z)+u*19),tuple(u))
 ends=[cyl(6,w,tuple(V(0,0,z-w/2)+v*(sign*24))) for sign in (-1,1)]
 add('Hybrid_pipe_clamp_'+str(z),Part.makeCompound([band,boss]+ends),'adapter',False,(.7,.72,.73),'nVent CADDY 454005','Stock clamp, EPDM liner. Band width 29/32 inch from manufacturer B dimension. Boss radius35 and closure envelopes assumed; grip/thread depth unverified. Manufacturer page says unavailable; distributor supply pending.')
 add('Hybrid_pipe_liner_'+str(z),liner,'adapter',False,(.12,.13,.13),'included EPDM liner')
 rr=14.2875/math.sqrt(3);pts=[V(rr*math.cos(i*math.pi/3),rr*math.sin(i*math.pi/3),0) for i in range(6)];pts.append(pts[0])
 jam=Part.Face(Part.makePolygon(pts)).extrude(V(0,0,5.55625)).cut(cyl(4.7625,5.55625,(0,0,0)))
 jam.Placement=A.Placement(V(0,0,z)+u*35,A.Rotation(V(0,0,1),u))
 add('Hybrid_eye_jam_'+str(z),jam,'adapter',False,sku='94846A031')
 head=ring(20.6375/2,4.7625,9.525,(c.x,c.y,z-4.7625))
 stem=rod(tuple(c-u*50.8),tuple(c-u*(20.6375/2-2)),4.7625)
 add('Hybrid_stock_eye_'+str(z),head.fuse(stem),'adapter',False,sku='2434K556',note='Stock 3/8-16 solid stainless rod end, 2 inch eye-center length; 3/8 ID and thickness, 13/16 head OD. Simplified transition; running fit with shaft unverified.')
for z in (-93.5,-29.5):stock_clamp(z,V(S.x,S.y,z))
stock_clamp(-62,V(-46,-56,-62))
# Purchased 3/8 inch clamping mounts attach directly to the structural side wall.
qr=A.Rotation(V(0,0,1),-90);origin=V(-22.960413922191947,20.22085737454659,3.9761310762029165)
for z in (-119,-55):
 sh=Part.read(str(PROJECT/'revisions/rev-h-clamp/cad/vendor/1400-0032-0375 assembly.STEP'))
 sh.Placement=A.Placement(V(S.x,S.y,z)-qr.multVec(origin),qr).multiply(sh.Placement)
 add('Stock_pivot_mount_'+str(z),sh,sku='1400-0032-0375',note='Manufacturer STEP; stock two-post clamp mount, feet 24mm from shaft axis.')
# Stock 6-inch pin envelope stays inside the axial envelope of the drive.
add('Compact_pivot_shaft',cyl(4.7625,152.4,(S.x,S.y,-148)),sku='634212',note='ServoCity 3/8 inch x6 inch stainless precision shaft; catalog dimensions, simplified envelope.')
# Two stock collars bracket the FRONT fixed eye; rear eye floats axially.
# Their nominal 0.6mm gaps can be reduced during assembly while retaining free motion.
for label,z in [('rear',-44.8625),('front',-24.1375)]:
 pc=Part.read(str(next((PROJECT/'revisions/rev-h-clamp/cad/vendor').glob('2910-0001-0375*'))));pc.translate(V(S.x,S.y,z)-V(-47.61231924851472,21.765922858198973,5.595241749973866))
 add('Compact_retaining_collar_'+label,pc,sku='2910-0001-0375',note='Stock shaft collar, original manufacturer STEP. Two collars bracket front eye with nominal0.6mm face gaps; adjust for free running. No shim stack.')
# Nominal fasteners are included to show connections, not thread-fit certification.
def screw(name,p,u,length,moving=True):
 b=V(*p);a=V(*u);return add(name,Part.makeCylinder(2,length,b,a).fuse(Part.makeCylinder(3.5,4,b-a*4,a)),'follower' if moving else 'adapter',moving,sku=f'M4 x {length}')
def nut_y(name,x,y,z,moving=True):
 phase=0 if 'rail' in name else math.pi/6
 rr=7/math.sqrt(3);pts=[V(x+rr*math.cos(i*math.pi/3+phase),y,z+rr*math.sin(i*math.pi/3+phase)) for i in range(6)];pts.append(pts[0])
 sh=Part.Face(Part.makePolygon(pts)).extrude(V(0,3.2,0)).cut(cyl(2,3.2,(x,y,z),(0,1,0)))
 return add(name,sh,'follower' if moving else 'adapter',moving,sku='M4 DIN934 plain nut')
for z in (-88,-24,24):
 for x in (-16,16):screw(f'Base_M4_{z}_{x}',(x,F-3.175,z),(0,1,0),18 if z==-88 else 12)
for z in (-119,-55):
 for y in (-66,-34):screw(f'Hinge_M4_{z}_{y}',(30,y,z),(1,0,0),10)
for label,x,joints in [('right',31.5875,right_joints),('left',-28.4125,left_joints)]:
 for z in joints:
  add(f'Joint_washer_rail_{label}_{z}',ring(6,2.15,1,(x,F-4.175,z),(0,1,0)))
  screw(f'Joint_M4_rail_{label}_{z}',(x,F-4.175,z),(0,1,0),25);nut_y(f'Joint_nut_rail_{label}_{z}',x,F+9.2,z)
for label,z in [('rear',-160.4125),('front',51.5875)]:
 for x in (-18,20):
  add(f'Joint_washer_{label}_{x}',ring(6,2.15,1,(x,F-4.175,z),(0,1,0)))
  screw(f'Joint_M4_{label}_{x}',(x,F-4.175,z),(0,1,0),20);nut_y(f'Joint_nut_{label}_{x}',x,F+7.2,z)
for x in (-28.4125,31.5875):
 for z,y in ((-153,roof_high),(30,roof_low)):
  add(f'Enclosure_roof_washer_{x}_{z}',ring(4.5,2.15,1,(x,y+RT,z),(0,1,0)))
  screw(f'Joint_M4_roof_{x}_{z}',(x,y+RT+1,z),(0,-1,0),20)
  nut_y(f'Joint_nut_rail_roof_{x}_{z}',x,y-12.4,z)
# Spring hooks sit on a separate stock eye and the moving rail.
FA=V(*P['spring_fixed_eye_mm']);MA=V(*P['spring_moving_eye_base_mm'])
screw('Compact_spring_fixed_pin',(-46,-56,-68),(0,0,1),25,False)
screw('Compact_spring_moving_pin',(-26.825,F+12,-80),(-1,0,0),20)
for z in (-67.8,-57.2,-53.6):add('Compact_fixed_anchor_washer_'+str(z),ring(6,2.15,1,(-46,-56,z)),'adapter',False,sku='M4 fender washer 12mm OD')
add('Compact_fixed_anchor_nut',ring(4.1,2,5.2,(-46,-56,-52.6)),'adapter',False,sku='M4 nyloc envelope')
for x in (-31,-35,-38):add('Compact_moving_anchor_washer_'+str(x),ring(6,2.15,1,(x,F+12,-80),(1,0,0)),sku='M4 fender washer 12mm OD')
add('Compact_moving_anchor_spacer',ring(3,2.1,3,(-34,F+12,-80),(1,0,0)),sku='1502-0006-0030')
add('Compact_moving_anchor_nut',ring(4.1,2,5.2,(-43.2,F+12,-80),(1,0,0)),sku='M4 nyloc envelope')

def spring_shape(a,b):
 v=b-a;span=v.Length;u=v/span;v1=V(1,0,0);v2=u.cross(v1).normalize();v1=v2.cross(u).normalize();pts=[]
 for i in range(121):
  f=i/120;t=f*math.pi*24;pts.append(a+u*(6+f*(span-12))+(v1*math.cos(t)+v2*math.sin(t))*3.4)
 return Part.makeCompound([rod(tuple(pts[i]),tuple(pts[i+1]),.6) for i in range(120)]+[Part.makeTorus(2.7,.6,a,V(0,0,1)),Part.makeTorus(2.7,.6,b,V(1,0,0))])
add('Extension_spring',spring_shape(FA,MA),'spring',False,(.67,.53,.32),'2915-0001-0002 candidate','Force/length selection unqualified; CAD coil is only an envelope.')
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
doc.recompute();doc.saveAs(str(R/'cad/transom_enclosure_rev_m.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_enclosure_rev_m.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(R/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'cut-files/manifest.json').write_text(json.dumps(dict(units='mm',parts=cutmeta,finish='Deburred bare aluminum; optional clear anodize after fit test',status='Prototype quote files, not approved production release',service='Five flat structural profiles and one 5052 roof with two opposite45 degree bends. Supplier preflight required; no custom tapping or welding.'),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(removed_parts=removed,custom_parts=custom,custom_plate_mass_g=sum(q['mass_g']*q['quantity'] for q in cutmeta),old_model_sha256=hashlib.sha256((OLD/'cad/transom_load_rev_i.FCStd').read_bytes()).hexdigest(),part_count=len(items),old_geometry_preserved=True,previous_revision='L',manufacturing_release=False),indent=2)+'\n')
print('Built Rev M',len(items),'shapes;',len(cutmeta),'unique cut profiles')
