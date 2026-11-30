"""Rev J: flat laser-cut carriage. Imports Rev I read-only; no historical edits.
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
F=P['roller_base_center_y_mm']-27;S=V(P['hinge_x'],P['hinge_y'],0);ENG=P['engagement_angle_deg']
P.update(revision='J — SendCutSend flat-plate carriage',status='Custom-cut comparison prototype; laser-cut joints and physical loads remain unqualified.',plate_thickness_mm=T,hinge_laminate_thickness_mm=2*T)
# Undo the nominal housing pose on preserved solids to recover original mechanism coordinates.
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
src=A.openDocument(str(OLD/'cad/transom_load_rev_i.FCStd'));doc=A.newDocument('TransomCustomRevJ');items=[]
meta={q['name']:q for q in D['parts']};removed=[];custom=[]
def add(name,shape,role='follower',moving=True,color=(.70,.74,.77),sku='',note=''):
 assert shape.isValid() and shape.Volume>0,name
 o=doc.addObject('PartDesign::Feature',name);o.Label=name.replace('_',' ');o.Shape=shape
 for k,val in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:o.addProperty('App::PropertyString',k);setattr(o,k,val)
 o.addProperty('App::PropertyBool','SpringMoving');o.SpringMoving=moving
 items.append(dict(name=name,base=shape,group=role,spring_moving=moving,color=color,sku=sku,note=note,opacity=1,ob=o))
 return shape
remove_prefix=('Stock_motor_channel','Hinge_support_plate_','Plate_M4_','Plate_washer_','Plate_nut_','Pivot_mount_M4_','Motor_M4_','Bearing_M4_','Moving_spring_M4_anchor')
for o in src.Objects:
 if not o.isDerivedFrom('Part::Feature') or o.Role=='dynamic':continue
 name=o.Label.replace(' ','_');q=meta[name]
 if name.startswith(remove_prefix):removed.append(name);continue
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 if o.SpringMoving:sh.rotate(S,V(0,0,1),-ENG)
 add(name,sh,o.Role,o.SpringMoving,q['color'],q['sku'],q['note'])
A.closeDocument(src.Name)
def poly(points):return Part.Face(Part.makePolygon([V(x,y,0) for x,y in points+[points[0]]]))
def rect(x,y,w,h):return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def drill(face,x,y,d):return face.cut(Part.Face(Part.Wire(Part.makeCircle(d/2,V(x,y,0)))))
def tslot(face,u,nut_bottom=9,tip=22):
 # Open notch from tab end, cross-pocket for standard M4 hex nut, and tip clearance.
 return face.cut(rect(u-2.25,-4,4.5,tip+4).fuse(rect(u-3.75,nut_bottom,7.5,3.6))).removeSplitter()
# A broad tab carries shear; a perpendicular screw/washer seats the shoulders.
# The hinge plates laminate to 6.35mm. Joint positions avoid transverse pivot screws.
base_points=[(-23.5,-155),(23.5,-155),(36,-140),(36,-92),(27,-80),(27,-62),(36,-52),(36,-4),(23.5,8),(23.5,26),(15.5,34),(-15.5,34),(-23.5,26),(-23.5,-28),(-31.5,-32),(-31.5,-124),(-23.5,-132)]
base=poly(base_points)
for z in (-88,-24,24):
 for x in (-16,16):base=drill(base,x,z,4.5)
for u in (-116,-28):base=base.cut(rect(26.825-3.425,u-20.25,6.85,40.5))
for u in (-108,-72,-48):base=base.cut(rect(-22.4125-1.8375,u-10.25,3.675,20.5))
for u in (-108,-48):base=base.cut(rect(-22.4125-2.25,u-2.25,4.5,4.5))
# Optional lightening aperture kept clear of stock bearing and motor mounting pads.
base=base.cut(poly([(-7,-143),(8,-143),(11,-140),(11,-113),(8,-110),(-7,-110),(-10,-113),(-10,-140)]))
spine=poly([(-136,0),(-136,12),(-119,25),(-116,46.5),(-92,46.5),(-78,23),(-66,23),(-52,46.5),(-28,46.5),(-8,12),(-8,-3),(-48,-3),(-48,0),(-96,0),(-96,-3),(-136,-3)])

for u in (-104,-40):
 for v in (5.5,37.5):spine=drill(spine,u,v,4.5)
for u in (-116,-28):spine=tslot(spine,u)
spine=spine.removeSplitter()
ear=poly([(-120,0),(-120,19),(-114,25),(-100,25),(-84,13),(-72,13),(-60,25),(-42,25),(-36,19),(-36,0),(-38,0),(-38,-3),(-58,-3),(-58,0),(-62,0),(-62,-3),(-82,-3),(-82,0),(-98,0),(-98,-3),(-118,-3),(-118,0)])

for u in (-108,-48):ear=tslot(ear,u,5,18)
ear=drill(ear,-72,5.5,4.5).removeSplitter()
flat_specs=[('J01_base',base,1,'Base: motor/bearing pads and five tab slots'),('J02_hinge_cheek',spine,2,'Two identical plates laminated; 64 mm hinge support spacing'),('J03_spring_side',ear,1,'Low side rail and spring anchor')]
# Save an editable sketch + extrusion per unique part in the native assembly.
import Sketcher
cutmeta=[]
def dxf(face,path):
 codes=[]
 def emit(code,val):codes.extend([str(code),str(val)])
 emit(0,'SECTION');emit(2,'HEADER');emit(9,'$ACADVER');emit(1,'AC1015');emit(9,'$INSUNITS');emit(70,4);emit(0,'ENDSEC');emit(0,'SECTION');emit(2,'ENTITIES')
 for edge in face.Edges:
  if type(edge.Curve).__name__=='Circle':
   c=edge.Curve.Center;r=edge.Curve.Radius
   assert edge.isClosed(),'Partial arcs not used in these flat patterns'
   emit(0,'CIRCLE');emit(8,0);emit(10,c.x);emit(20,c.y);emit(30,0);emit(40,r)
  else:
   a,b=edge.Vertexes[0].Point,edge.Vertexes[-1].Point
   emit(0,'LINE');emit(8,0)
   for code,val in [(10,a.x),(20,a.y),(30,0),(11,b.x),(21,b.y),(31,0)]:emit(code,val)
 emit(0,'ENDSEC');emit(0,'EOF');path.write_text('\n'.join(codes)+'\n')
for name,face,qty,note in flat_specs:
 assert face.isValid() and len(face.Faces)==1,(name,face.isValid(),len(face.Faces))
 # Translate flat profile to positive coordinates, without changing assembled part.
 flat=face.copy();flat.translate(V(-flat.BoundBox.XMin,-flat.BoundBox.YMin,0))
 dxf(flat,R/'cut-files'/f'{name}.dxf')
 flat.extrude(V(0,0,T)).exportStep(str(R/'cut-files'/f'{name}.step'))
 sk=doc.addObject('Sketcher::SketchObject',name+'_profile')
 for e in flat.Edges:
  if type(e.Curve).__name__=='Circle':sk.addGeometry(Part.Circle(e.Curve.Center,V(0,0,1),e.Curve.Radius),False)
  else:sk.addGeometry(Part.LineSegment(e.Vertexes[0].Point,e.Vertexes[-1].Point),False)
 for i in range(sk.GeometryCount):sk.addConstraint(Sketcher.Constraint('Block',i))
 sk.addProperty('App::PropertyString','ManufacturingNote');sk.ManufacturingNote='Millimeters; 3.175mm 6061-T6; flat cutting only. Source script controls dimensions.'
 if A.GuiUp:sk.Visibility=False
 cutmeta.append(dict(id=name,quantity=qty,thickness_mm=T,material='6061-T6 aluminum',bounds_mm=[flat.BoundBox.XLength,flat.BoundBox.YLength],area_mm2=flat.Area,volume_mm3=flat.Area*T,mass_g=flat.Area*T*.0027,contours=len(flat.Wires),min_internal_feature_mm=3.6 if name!='J01_base' else 3.675,note=note,dxf=f'{name}.dxf',step=f'{name}.step'))
customcolor=(.62,.73,.77)
def placeflat(face,name,pos,rot,sku):
 sh=face.extrude(V(0,0,T));sh.Placement=A.Placement(V(*pos),rot)
 custom.append(name);return add(name,sh,color=customcolor,sku=sku,note='Custom flat laser-cut 3.175 mm 6061-T6; deburr. Bolted tab joints, no bends/welds. Fit and load require prototype check.')
base_shape=placeflat(base,'Custom_base',(0,F,0),A.Rotation(V(1,0,0),90),'J01')
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
placeflat(spine,'Custom_hinge_inner',(26.825,F,0),side_rot,'J02 qty2')
placeflat(spine,'Custom_hinge_outer',(30,F,0),side_rot,'J02 qty2')
placeflat(ear,'Custom_spring_side',(-20.825,F,0),side_rot,'J03')
def cyl(r,h,p,u):return Part.makeCylinder(r,h,V(*p),V(*u))
def screw(name,p,u,length):
 b=V(*p);a=V(*u);return add(name,Part.makeCylinder(2,length,b,a).fuse(Part.makeCylinder(3.5,4,b-a*4,a)),sku=f'M4 x {length} socket screw',note='Nominal fastener envelope; no modeled thread. Verify engagement and tightening access.')
def washer(name,p,u):return add(name,cyl(6,1,p,u).cut(cyl(2.15,1,p,u)),sku='M4 large washer 12mm OD x1mm',note='Bridges the tab slot; verify flat seating before torque.')
def nut(name,x,y,z):
 # M4 plain hex nut: across flats7, thickness3.2; axisY. XZ corners protrude beyond laminate.
 rr=7/math.sqrt(3);pts=[V(x+rr*math.cos(i*math.pi/3),y,z+rr*math.sin(i*math.pi/3)) for i in range(6)];pts.append(pts[0])
 sh=Part.Face(Part.makePolygon(pts)).extrude(V(0,3.2,0)).cut(cyl(2,3.2,(x,y,z),(0,1,0)))
 return add(name,sh,sku='M4 DIN934 plain hex nut',note='Captured in open 7.5 x3.6mm pocket. Use removable threadlocker; not a nyloc envelope.')
for z in (-88,-24,24):
 for x in (-16,16):screw(f'Base_M4_{z}_{x}',(x,F-T,z),(0,1,0),18 if z==-88 else 12)
for z in (-104,-40):
 for y in (F+5.5,F+37.5):screw(f'Hinge_M4_{z}_{y:.2f}',(23.65,y,z),(1,0,0),12)
for x,z,nb,length in [(26.825,-116,9,25),(26.825,-28,9,25),(-22.4125,-108,5,20),(-22.4125,-48,5,20)]:
 key=f'{z}_{x}'
 washer('Joint_washer_'+key,(x,F-T-1,z),(0,1,0));screw('Joint_M4_'+key,(x,F-T-1,z),(0,1,0),length);nut('Joint_nut_'+key,x,F+nb+.2,z)
screw('Moving_spring_M4_anchor',(-20.825,F+5.5,-72),(-1,0,0),18)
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
doc.recompute();doc.saveAs(str(R/'cad/transom_custom_rev_j.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_custom_rev_j.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(R/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'cut-files/manifest.json').write_text(json.dumps(dict(units='mm',parts=cutmeta,finish='Deburred bare aluminum; optional clear anodize after fit test',status='Prototype quote files, not approved production release',service='Flat laser cutting only; no tapping, bends, welding, or kerf compensation'),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(removed_parts=removed,custom_parts=custom,custom_plate_mass_g=sum(q['mass_g']*q['quantity'] for q in cutmeta),old_model_sha256=hashlib.sha256((OLD/'cad/transom_load_rev_i.FCStd').read_bytes()).hexdigest(),part_count=len(items),old_geometry_preserved=True),indent=2)+'\n')
print('Built Rev J',len(items),'shapes;',len(cutmeta),'unique cut profiles')
