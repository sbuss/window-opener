"""Rev N: integrated short saddle, internal hinge and torsion preload. Imports Rev I read-only; no historical edits.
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
CY=-(P['pulley_od']/2+25.4-.35);F=CY-27;S=V(18,-47,0);ENG=0
P.update(revision='N — integrated saddle and torsion cradle',status='Architecture prototype; torsion spring selection, detailed shell fabrication and clamp qualification pending.',roller_center_y_mm=CY,roller_base_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y,engagement_angle_deg=0,clamp_centres_z_mm=[-145,-40],hinge_stations_z_mm=[-162,-54],plate_thickness_mm=T,clamp_boss_radius_assumed_mm=35,torsion_preload_total_Nmm=1650,torsion_rate_total_Nmm_per_degree=22,cover_thickness_mm=1.6)
for k in ['spring_fixed_eye_mm','spring_moving_eye_base_mm']:P.pop(k,None)
# Undo the nominal housing pose on preserved solids to recover original mechanism coordinates.
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
src=A.openDocument(str(OLD/'cad/transom_load_rev_i.FCStd'));doc=A.newDocument('TransomIntegratedRevN');items=[]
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
# Two direct pipe attachments carry a short flat backbone. No eyes, third clamp or long shaft.
spine=rect(-31,-168,65,138)
for z in (-145,-40):spine=drill(spine,0,z,10)
for z in (-149,-71):spine=drill(spine,-12,z,4.5)
# Stock-clamp grip dimensions retained as a candidate, but its connection is completely changed.
for z in (-145,-40):
 rr=P['tube_od']/2;w=23.01875
 liner=ring(rr+2.5,rr,w,(0,0,z-w/2));band=ring(rr+4,rr+2.5,w,(0,0,z-w/2))
 boss=ring(7,4.7625,16,(0,-19,z),(0,-1,0))
 ends=[cyl(6,w,(x,0,z-w/2)) for x in (-24,24)]
 add('Direct_pipe_clamp_'+str(z),Part.makeCompound([band,boss]+ends),'adapter',False,sku='CADDY454005 candidate',note='Only two clamps. Existing vendor range but envelope boss/closure dimensions; supply and torque grip unqualified.')
 add('Direct_pipe_liner_'+str(z),liner,'adapter',False,(.12,.13,.13),sku='included liner')
 # 3/8-16 short mounting bolt through spine into female clamp boss. No eye/standoff.
 sh=cyl(4.7625,16,(0,-38.175,z),(0,1,0)).fuse(cyl(7,5,(0,-43.175,z),(0,1,0)))
 add('Direct_mount_bolt_'+str(z),sh,'adapter',False,sku='3/8-16 x5/8 bolt envelope',note='Assumes12.825mm female engagement; actual depth must be checked.')
# Broad fixed ears reach only12mm below the spine to the hinge axis.
fixed=poly([(-23,-3),(27,-3),(27,0),(30,0),(30,25),(-23,25)])
# Local heights point down from spine; shaft center at12mm.
fixed=drill(fixed,18,8.825,8.1)
for x in (-14,-1):fixed=tslot(fixed,x,7,18)
for z in (-162,-54):
 spine=spine.cut(rect(-23.25,z-.25,50.5,3.675))
 for x in (-14,-1):spine=drill(spine,x,z+T/2,4.5)
# Moving base remains narrow; two cross ribs connect its drive to the internal hinge.
base=poly([(-29,-159),(29,-159),(29,39),(20,47),(-20,47),(-29,39)])
for z in (-88,-24,24):
 for x in (-16,16):base=drill(base,x,z,4.5)
# The pivot is above and close to the drive, rather than far to its side.
move=poly([(-24,0),(-23,0),(-23,-3),(25,-3),(25,0),(28,0),(28,72),(23,76),(13,76),(8,72),(8,43),(-24,43)])
move=drill(drill(drill(move,18,-47-F,8.1),0,27,28),22,-74-F,4.5)
for x in (-12,18):move=tslot(move,x,9,22)
for z in (-156,-48):
 base=base.cut(rect(-23.25,z-.25,48.5,3.675))
 for x in (-12,18):base=drill(base,x,z+T/2,4.5)
# Smooth side silhouette. Covers move with cradle; fixed backbone forms the high roof.
# No load is assigned to the thin cover skin. This shell is a packaging study pending sheet development.
outline=[(-166,-48),(-160,-42),(-41,-42),(-15,-75),(47,-75),(53,-81),(53,-119),(46,-127),(-158,-127),(-166,-119)]
coverface=poly(outline)
for z in (-142,-113,-40,31):
 for y in (-112,):coverface=drill(coverface,z,y,3.5)
# Bottom/rear/front wrap from outer-minus-inner profile; two flat cheeks close its sides.
inner=coverface # side holes are separate; obtain continuous inner offset from the unperforated wire
outer=poly(outline)
inside=outer.makeOffset2D(-1.6)
# offset sign can depend on orientation: choose the smaller face explicitly.
if inside.Area>outer.Area:inside=outer.makeOffset2D(1.6)
wrap=outer.cut(inside).extrude(V(0,0,64))
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
wrap.Placement=A.Placement(V(32,0,0),side_rot)
# Open high roof: fixed structural spine above it provides coverage, with a ventilation overlap.
wrap=wrap.cut(Part.makeBox(80,40,126,V(-40,-65,-167)))
wrap=wrap.cut(cyl(8.5,40,(0,-70,-40),(0,1,0)))
# Wheel aperture also opens through the nose's upper surface, clear of the original pulley.
wrap=wrap.cut(Part.makeBox(56,55,36,V(-28,-90,-18)))
# Rear cable exit; final grommet and restraint will follow the cable selection.
wrap=wrap.cut(Part.makeBox(14,11,5,V(-7,-67,-168)))
# Side panels taper at both ends and conceal all springs and hinge hardware.
flat_specs=[('N01_spine',spine,1,T),('N02_fixed_ear',fixed,2,T),('N03_cradle',base,1,T),('N04_moving_rib',move,2,T),('N05_side_skin',coverface,2,1.6)]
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
 cutmeta.append(dict(id=name,quantity=qty,thickness_mm=thick,material='5052-H32 aluminum' if name.startswith('N05') else '6061-T6 aluminum',bounds_mm=[flat.BoundBox.XLength,flat.BoundBox.YLength],area_mm2=flat.Area,volume_mm3=flat.Area*thick,mass_g=flat.Area*thick*.0027,dxf=f'{name}.dxf',step=f'{name}.step'))
def flatpart(face,name,pos,rot,thick,moving=True,sku=''):
 sh=face.extrude(V(0,0,thick));sh.Placement=A.Placement(V(*pos),rot)
 custom.append(name);return add(name,sh,'follower' if moving else 'adapter',moving,(.62,.73,.77),sku,'Custom carriage plate; tab-joint fit and strength unqualified.')
I=A.Rotation()
flatpart(spine,'Custom_fixed_backbone',(0,-35,0),A.Rotation(V(1,0,0),90),T,False,'N01')
# fixed ear local +Y downward, +Z thickness forward.
for z in (-162,-54):flatpart(fixed,'Custom_fixed_ear_'+str(z),(0,-38.175,z+T),A.Rotation(V(1,0,0),180),T,False,'N02')
flatpart(base,'Custom_motor_cradle',(0,F,0),A.Rotation(V(1,0,0),90),T,True,'N03')
for z in (-156,-48):flatpart(move,'Custom_moving_rib_'+str(z),(0,F,z),I,T,True,'N04')
for x in (-32,33.6):
 sh=coverface.extrude(V(0,0,1.6));sh.Placement=A.Placement(V(x,0,0),side_rot)
 add('Enclosure_side_'+str(x),sh,sku='N05',color=(.76,.77,.75),note='Flat aluminum skin; attachment layout provisional.')
add('Enclosure_wrap',wrap,sku='formed skin concept',color=(.76,.77,.75),note='Tapered wrapping skin; formed STEP only. Bend development, seams and fastening not released.')
wrap.exportStep(str(R/'cut-files/N06_wrap_concept.step'))
# Short independent pins replace the long3/8 shaft, shaft collars and separate pivot blocks.
for z in (-162,-54):
 add('Internal_pivot_pin_'+str(z),cyl(3,29,(18,-47,z-2 if z==-162 else -73)), 'adapter',False,sku='6mm shoulder pin envelope',note='Short6mm pin; axial retainers and exact catalog shoulder length pending.')
 for bz in (z,z+6):
  add('Internal_pivot_bush_'+str(bz),ring(4,3.05,T,(18,-47,bz)), 'adapter' if bz==z else 'follower',bz!=z,sku='6mm ID x8mm OD sleeve envelope',note='Candidate stock sleeve fit; axial retention and bearing material unqualified.')
# Hinge coaxial torsion coils: no exposed extension spring or separate spring clamp.
# The coil envelope is catalog-informed; free angle/winding/preload selection remains engineering work.
for z in (-149,-71):
 pts=[]
 for i in range(157):
  a=i/156*math.pi*13;pts.append(V(18+5.5*math.cos(a),-47+5.5*math.sin(a),z+i/156*14))
 coil=Part.makeCompound([rod(tuple(pts[i]),tuple(pts[i+1]),1) for i in range(156)])
 add('Internal_torsion_coil_'+str(z),coil,'spring',False,(.53,.55,.54),sku='Lee Spring2mm wire13mm OD family candidate',note='Two internal torsion springs; torque target825Nmm each. Coil envelope only, not a selected stock spring.')
 # Seat pins show where reaction enters fixed spine and moving ribs; leg paths are reservations.
 add('Torsion_fixed_seat_'+str(z),cyl(2,10,(-12,-35,z),(0,-1,0)).fuse(cyl(3.5,4,(-12,-35,z),(0,1,0))), 'adapter',False,sku='M4x10 seat screw envelope')
 add('Torsion_fixed_seat_nut_'+str(z),ring(4.1,2,3.2,(-12,-41.5,z),(0,1,0)), 'adapter',False,sku='M4 nut envelope')
 rz=-156 if z==-149 else -48+T;direction=1 if z==-149 else -1
 add('Torsion_moving_seat_'+str(z),cyl(2,25,(22,-74,rz),(0,0,direction)).fuse(cyl(3.5,4,(22,-74,rz-4*direction),(0,0,direction))),sku='M4x25 seat screw envelope')
 nz=rz+T if direction==1 else rz-T-3.2
 add('Torsion_moving_seat_nut_'+str(z),ring(4.1,2,3.2,(22,-74,nz)),sku='M4 nut envelope')
# Six drive-mount screws retained; broad tabs attach fixed and moving ribs.
def screw(name,p,u,length,moving=True):
 b=V(*p);a=V(*u);return add(name,Part.makeCylinder(2,length,b,a).fuse(Part.makeCylinder(3.5,4,b-a*4,a)),'follower' if moving else 'adapter',moving,sku=f'M4 x {length}')
def nut_y(name,x,y,z,moving=True):
 rr=7/math.sqrt(3);pts=[V(x+rr*math.cos(i*math.pi/3+math.pi/6),y,z+rr*math.sin(i*math.pi/3+math.pi/6)) for i in range(6)];pts.append(pts[0])
 return add(name,Part.Face(Part.makePolygon(pts)).extrude(V(0,3.2,0)).cut(cyl(2,3.2,(x,y,z),(0,1,0))),'follower' if moving else 'adapter',moving,sku='M4 DIN934 plain nut')
for z in (-88,-24,24):
 for x in (-16,16):screw(f'Base_M4_{z}_{x}',(x,F-T,z),(0,1,0),18 if z==-88 else 12)
for z in (-156,-48):
 for x in (-12,18):
  zz=z+T/2;add(f'Joint_washer_m_{z}_{x}',ring(6,2.15,1,(x,F-T-1,zz),(0,1,0)))
  screw(f'Joint_M4_m_{z}_{x}',(x,F-T-1,zz),(0,1,0),25);nut_y(f'Joint_nut_m_{z}_{x}',x,F+9.2,zz)
for z in (-162,-54):
 for x in (-14,-1):
  zz=z+T/2;add(f'Joint_washer_f_{z}_{x}',ring(4.5,2.15,1,(x,-35,zz),(0,1,0)),'adapter',False)
  screw(f'Joint_M4_f_{z}_{x}',(x,-34,zz),(0,-1,0),20,False);nut_y(f'Joint_nut_f_{z}_{x}',x,-48.575,zz,False)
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
doc.recompute();doc.saveAs(str(R/'cad/transom_integrated_rev_n.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_integrated_rev_n.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(R/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'cut-files/manifest.json').write_text(json.dumps(dict(units='mm',parts=cutmeta,finish='Deburred bare aluminum; optional clear anodize after fit test',status='Prototype quote files, not approved production release',service='Flat structure and side-skin profiles only. Wrap is an undeveloped formed-shell concept. Not a fabrication package.'),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(removed_parts=removed,custom_parts=custom,custom_plate_mass_g=sum(q['mass_g']*q['quantity'] for q in cutmeta),old_model_sha256=hashlib.sha256((OLD/'cad/transom_load_rev_i.FCStd').read_bytes()).hexdigest(),part_count=len(items),old_geometry_preserved=True,previous_revision='M',manufacturing_release=False),indent=2)+'\n')
print('Built Rev N',len(items),'shapes;',len(cutmeta),'unique cut profiles')
