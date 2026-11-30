"""Rev L: stock clamps and a compact laser-cut carriage. Imports Rev I read-only; no historical edits.
FreeCAD Python required. Millimeters; flat patterns have no bends or tapped holes.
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
CY=-(P['pulley_od']/2+25.4-.35);F=CY-27;S=V(40,-64,0);ENG=0
P.update(roller_center_y_mm=CY,roller_base_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y,engagement_angle_deg=ENG,clamp_centres_z_mm=[-93.5,-29.5],spring_fixed_eye_mm=[-46,-56,-54.8],spring_moving_eye_base_mm=[-29.75,F+9,-80])
P.update(revision='L — hybrid stock clamps',status='Stock pipe clamps and short stock eyes; compact custom carriage. Clamp grip, boss dimensions and pivot running fit remain unqualified.',plate_thickness_mm=T)
P.update(clamp_centres_z_mm=[-93.5,-29.5,-62],clamp_boss_radius_assumed_mm=35,pivot_eye_thread_engagement_assumed_mm=35+50.8-S.Length,spring_eye_thread_engagement_assumed_mm=35+50.8-math.hypot(46,56),moving_cheek_mm=T,moving_pilot_mm=14.2)
# Undo the nominal housing pose on preserved solids to recover original mechanism coordinates.
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
src=A.openDocument(str(OLD/'cad/transom_load_rev_i.FCStd'));doc=A.newDocument('TransomHybridRevL');items=[]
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
# Compact moving tray retains purchased bearing posts and motor clamp.
base=poly([(-28,-140),(24,-140),(24,-132),(53,-125),(53,-107),(25,-101),(25,-67),(53,-61),(53,-43),(25,-37),(25,26),(18,32),(-18,32),(-28,26)])
for z in (-88,-24,24):
 for x in (-16,16):base=drill(base,x,z,4.5)
# Two broad XY pivot cheeks attach to the base with M4 captured-nut joints.
ear=poly([(27,-3),(53,-3),(53,47),(49,63),(31,63),(27,47)])
ear=drill(ear,40,-64-F,14.2)
for x in (32,48):
 for y in (-72,-56):ear=drill(ear,x,y-F,4.5)
ear=tslot(ear,40,9,22)
for z in (-119,-55):base=drill(base.cut(rect(26.75,z-.25,26.5,3.675)),40,z+1.5875,4.5)
# Low spring rail follows the motor, with a short flat tab at each end.
rail=poly([(-108,-3),(-98,-3),(-98,0),(-72,0),(-72,-3),(-62,-3),(-62,0),(-62,15),(-69,21),(-101,21),(-108,15)])
rail=drill(rail,-80,9,4.5)
for z in (-103,-67):rail=tslot(rail,z,7,17);base=base.cut(rect(-24.25,z-5.25,3.675,10.5)).cut(rect(-24.66,z-2.25,4.5,4.5))
flat_specs=[('L01_base',base,1,3.175),('L02_moving_cheek',ear,2,3.175),('L03_spring_rail',rail,1,3.175)]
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
 cutmeta.append(dict(id=name,quantity=qty,thickness_mm=thick,material='6061-T6 aluminum',bounds_mm=[flat.BoundBox.XLength,flat.BoundBox.YLength],area_mm2=flat.Area,volume_mm3=flat.Area*thick,mass_g=flat.Area*thick*.0027,dxf=f'{name}.dxf',step=f'{name}.step'))
def flatpart(face,name,pos,rot,thick,moving=True,sku=''):
 sh=face.extrude(V(0,0,thick));sh.Placement=A.Placement(V(*pos),rot)
 custom.append(name);return add(name,sh,'follower' if moving else 'adapter',moving,(.62,.73,.77),sku,'Custom carriage plate; tab-joint fit and strength unqualified.')
I=A.Rotation()
flatpart(base,'Custom_compact_base',(0,F,0),A.Rotation(V(1,0,0),90),3.175,sku='L01')
for z in (-119,-55):flatpart(ear,'Custom_moving_cheek_'+str(z),(0,F,z),I,3.175,sku='L02')
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
flatpart(rail,'Custom_spring_rail',(-20.575,F,0),side_rot,3.175,sku='L03')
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
# Manufacturer hyper hubs: Y axis -> -Z, pilot nose faces the moving plate.
hub=Part.read(str(PROJECT/'revisions/rev-k-compact/cad/vendor/1310-0016-0375 assembly.STEP'))
# Remove internal thread detail only, avoiding an invalid STEP trim after pose export.
hbody=hub.Solids[0]
for dx in (-8,8):
 for dz in (-8,8):hbody=hbody.cut(cyl(2.05,40,(-41.60500038824466+dx,10,2.8423552098647624+dz),(0,1,0)))
for x in (-49.10500038824466,-34.10500038824466):hbody=hbody.cut(cyl(2.05,40,(x,32.48409791420508,-15),(0,0,1)))
hub=Part.makeCompound([hbody]+hub.Solids[1:])
rot=A.Rotation(V(1,0,0),-90);origin=V(-41.60500038824466,16.884097914205086,2.8423552098647624)
for z in (-119,-55):
 sh=hub.copy();sh.Placement=A.Placement(V(40,-64,z)-rot.multVec(origin),rot).multiply(sh.Placement)
 add('Compact_hyper_hub_'+str(z),sh,sku='1310-0016-0375',note='Manufacturer STEP with internal thread detail suppressed for robust export; face holes +/-8mm square, 14mm pilot.')
# Stock 6-inch pin envelope stays inside the axial envelope of the drive.
add('Compact_pivot_shaft',cyl(4.7625,152.4,(40,-64,-148)),sku='634212',note='ServoCity 3/8 inch x6 inch stainless precision shaft; catalog dimensions, simplified envelope.')
# Two stock collars bracket the FRONT fixed eye; rear eye floats axially.
# Their nominal 0.6mm gaps can be reduced during assembly while retaining free motion.
for label,z in [('rear',-44.8625),('front',-24.1375)]:
 pc=Part.read(str(next((PROJECT/'revisions/rev-h-clamp/cad/vendor').glob('2910-0001-0375*'))));pc.translate(V(40,-64,z)-V(-47.61231924851472,21.765922858198973,5.595241749973866))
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
 for x in (32,48):
  for y in (-72,-56):screw(f'Compact_hub_bolt_{z}_{x}_{y}',(x,y,z+3.175),(0,0,-1),10)
 # One broad tab clamped with a washer bridging the slot.
 zz=z+1.5875
 add('Joint_washer_'+str(z),ring(6,2.15,1,(40,F-4.175,zz),(0,1,0)))
 screw('Joint_M4_'+str(z),(40,F-4.175,zz),(0,1,0),25);nut_y('Joint_nut_'+str(z),40,F+9.2,zz)
for z in (-103,-67):
 x=-22.1625;add('Joint_washer_rail_'+str(z),ring(6,2.15,1,(x,F-4.175,z),(0,1,0)))
 screw('Joint_M4_rail_'+str(z),(x,F-4.175,z),(0,1,0),20);nut_y('Joint_nut_rail_'+str(z),x,F+7.2,z)
# Spring hooks sit on a separate stock eye and the moving rail.
FA=V(*P['spring_fixed_eye_mm']);MA=V(*P['spring_moving_eye_base_mm'])
screw('Compact_spring_fixed_pin',(-46,-56,-68),(0,0,1),25,False)
screw('Compact_spring_moving_pin',(-20.575,F+9,-80),(-1,0,0),20)
for z in (-67.8,-57.2,-53.6):add('Compact_fixed_anchor_washer_'+str(z),ring(6,2.15,1,(-46,-56,z)),'adapter',False,sku='M4 fender washer 12mm OD')
add('Compact_fixed_anchor_nut',ring(4.1,2,5.2,(-46,-56,-52.6)),'adapter',False,sku='M4 nyloc envelope')
for x in (-24.75,-28.75,-31.75):add('Compact_moving_anchor_washer_'+str(x),ring(6,2.15,1,(x,F+9,-80),(1,0,0)),sku='M4 fender washer 12mm OD')
add('Compact_moving_anchor_spacer',ring(3,2.1,3,(-27.75,F+9,-80),(1,0,0)),sku='1502-0006-0030')
add('Compact_moving_anchor_nut',ring(4.1,2,5.2,(-36.95,F+9,-80),(1,0,0)),sku='M4 nyloc envelope')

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
doc.recompute();doc.saveAs(str(R/'cad/transom_hybrid_rev_l.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_hybrid_rev_l.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(R/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'cut-files/manifest.json').write_text(json.dumps(dict(units='mm',parts=cutmeta,finish='Deburred bare aluminum; optional clear anodize after fit test',status='Prototype quote files, not approved production release',service='Flat laser cutting only; no tapping, bends, welding, or kerf compensation'),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(removed_parts=removed,custom_parts=custom,custom_plate_mass_g=sum(q['mass_g']*q['quantity'] for q in cutmeta),old_model_sha256=hashlib.sha256((OLD/'cad/transom_load_rev_i.FCStd').read_bytes()).hexdigest(),part_count=len(items),old_geometry_preserved=True,previous_revision='K',manufacturing_release=False),indent=2)+'\n')
print('Built Rev L',len(items),'shapes;',len(cutmeta),'unique cut profiles')
