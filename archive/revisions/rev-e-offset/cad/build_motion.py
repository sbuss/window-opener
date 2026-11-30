"""Corrected swivel operator + co-moving drive hypothesis, generated in FreeCAD.
Preserves earlier revisions. Uses rigid housing rotation and a straight sliding screw.
"""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part,MeshPart
from kinematics import solve,body_point,alignment_error
ROOT=Path(__file__).resolve().parent.parent;PROJECT=ROOT.parents[1]
P=json.loads((ROOT/'cad/parameters.json').read_text());V=App.Vector
B=json.loads((PROJECT/'revisions/rev-b/cad/parameters.json').read_text())
doc=App.newDocument('TransomOffsetRevE');items=[]
metal=(.63,.68,.68);old=(.60,.62,.58);dark=(.23,.27,.26);brass=(.68,.51,.27)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)):return Part.makeCylinder(r,h,V(x,y,z),axis)
def ring(ro,ri,h,x=0,y=0,z=0):return cyl(ro,h,x,y,z).cut(cyl(ri,h+2,x,y,z-1))
def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())
def add(name,s,group,color=metal,note='',opacity=1,export=False,spring=False):
 assert s.isValid() and s.Volume>0,name
 ob=None
 if group not in ('rejected','glazing'):
  ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=s
  for prop,val in [('Role',group),('DesignNote',note)]:ob.addProperty('App::PropertyString',prop);setattr(ob,prop,val)
 if ob is not None:ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=spring
 q={'spring_moving':spring,'name':name,'base':s,'group':group,'color':color,'note':note,'opacity':opacity,'ob':ob};items.append(q)
 if export:s.exportStep(str(ROOT/'cad'/(name+'.step')))
 return s
# Retain stationary surrounding structure. Carrier provides the two user-identified pivot axes.
source=App.openDocument(str(PROJECT/'revisions/rev-c-site/cad/transom_site_rev_c.FCStd'))
meta=json.loads((PROJECT/'revisions/rev-c-site/output/model_mesh.json').read_text())
for m in meta:
 if m['group'] not in ('structure','roof','glazing'):continue
 s=source.getObject(m['name']).Shape.copy()
 if m['name'].startswith('Carrier_flange'):
  s=s.cut(cyl(4.3,P['carrier_wall']+4,s.BoundBox.XMin-2,P['housing_pivot_y'],P['housing_pivot_z'],V(1,0,0)))
 add(m['name'],s,m['group'],m['color'],'Stationary carrier/frame in the corrected linkage model. '+m['note'],m['opacity'])
# Operator body parts must share one rotation. Remove Rev C's invented fixed saddles/stems.
for name in ('Existing_pulley','Operator_tube','Tube_cap'):
 m=next(m for m in meta if m['name']==name)
 add(name,source.getObject(name).Shape.copy(),'housing',m['color'],'Swivels with housing about A; pulley spin is a separate freedom. '+m['note'])
# Retain the proven roller/cheeks/spring topology; replace the coaxial motor stack.
cs=B['oring_section_mm']*math.sqrt(B['oring_id_mm']/B['groove_root_diameter_mm'])
cy=-(P['pulley_od']/2+B['groove_root_diameter_mm']/2+cs-B['tire_compression_mm'])
P['roller_center_y_mm']=cy
C=(P['belt_pitch_mm']*P['belt_teeth']-P['belt_pitch_mm']*P['timing_pulley_teeth'])/2
mx=P['motor_offset_x_mm'];my=cy+math.sqrt(C*C-mx*mx)
old_motor_parts={}
for m in meta:
 if m['group'] not in ('drive_moving','drive_fixed'):continue
 s=source.getObject(m['name']).Shape.copy()
 if m['name'] in ('GM37_motor','Motor_shaft','Flexible_coupler_6_to_8'):
  old_motor_parts[m['name']]=s;continue
 if m['name']=='Folded_motor_bracket':
  pad=s.common(box(-25,cy-30,-35,50,25,14));add('Spring_force_pad',pad,'follower',metal,'Short spring force pad retained from former folded motor bracket; carries force into moving cheek.',spring=True);continue
 if m['name']=='Shaft_8x70':continue
 if m['name'].startswith('Metal_cheek_'):
  z=s.BoundBox.ZMin
  for yy in (cy-5,cy+5):s=s.fuse(cyl(2.25,3,30,yy,z)).cut(cyl(2.25,5,29,yy,z-1))
 if m['name'].startswith('Cheek_bridge_'):s.translate(V(-1,0,0))
 add(m['name'],s,'follower',m['color'],m['note']+' Rev E bridge-hole X = 29 mm where applicable.',spring=m['group']=='drive_moving',export=m['name'].startswith('Metal_cheek_'))
App.closeDocument(source.Name);App.setActiveDocument(doc.Name)
W=P['carrier_inside_width']/2;az=P['housing_pivot_z'];ay=P['housing_pivot_y']
# A short transverse trunnion is visible behind the pulley. Stub pins avoid crossing the screw bore.
for sign,side in [(-1,'left'),(1,'right')]:
 add('Housing_trunnion_boss_'+side,cyl(9,12,sign*14,ay,az,V(sign,0,0)).cut(cyl(4.1,15,sign*14,ay,az,V(sign,0,0))),'housing',old,'Schematic housing trunnion lug. User identifies this pivot in the marked photo; exact center and lug dimensions remain unmeasured.')
 add('Fixed_trunnion_stub_'+side,cyl(4,W+3-18,sign*18,ay,az,V(sign,0,0)),'pivot',old,'Two coaxial pivot stubs, fixed to carrier; no solid pin crosses the screw bore. Schematic bearing construction.')
add('Axis_A_housing_swivel',cyl(.9,210,-105,ay,az,V(1,0,0)),'axes',(.75,.23,.60),'A — user-identified housing swivel: short transverse pin, capped-tube side.')
add('Axis_C_output_shaft',cyl(.9,240,-120,P['cross_shaft_y'],P['cross_shaft_z'],V(1,0,0)),'axes',(.22,.46,.80),'C — long cross-shaft axis stays fixed; crank rotates about it.')
add('Cross_shaft',cyl(P['cross_shaft_diameter']/2,420,-210,P['cross_shaft_y'],P['cross_shaft_z'],V(1,0,0)),'output',dark,'Long output shaft; rotates in fixed carrier bearings.')
# Proposed removable body clamps: a geometric mounting hypothesis, not a rated collar design.
for z in P['collar_positions_z']:
 base=ring(22,P['tube_od']/2,P['collar_width'],0,0,z)
 for x in (-32,18):base=base.fuse(box(x,-8,z,14,16,P['collar_width']))
 for x in (-26,26):base=base.cut(cyl(2.25,20,x,-10,z+P['collar_width']/2,V(0,1,0)))
 for side,y,h in [('upper',.2,30),('lower',-30,29.8)]:
  s=base.common(box(-40,y,z-1,80,h,P['collar_width']+2))
  add('Body_clamp_'+str(abs(int(z)))+'_'+side,s,'adapter',metal,'Removable split clamp on non-spinning housing tube; follows the housing swivel. Tube suitability, clamp force and screw lengths unverified.',export=True)
 for x in (-26,26):add('Clamp_bolt_'+str(abs(int(z)))+'_'+str(x).replace('-','m'),cyl(2,24,x,-12,z+6,V(0,1,0)),'adapter',brass,'M4 clamp screw envelope, through split lugs. Preload and grip not established.')
# Offset transmission and braced support are separate source modules.
exec(compile((ROOT/'cad/offset_hardware.py').read_text(),str(ROOT/'cad/offset_hardware.py'),'exec'))
# Geometry of links at each crank angle. The screw is a single straight coaxial segment.
def pose_shapes(theta,release=0):
 pose=solve(P,theta);result={};a=V(*pose['A']);rot=App.Rotation(V(1,0,0),pose['housing_angle_deg']);place=App.Placement(a-rot.multVec(a),rot)
 for q in items:
  s=q['base'].copy()
  if q['spring_moving']:s.rotate(V(44,cy,0),V(0,0,1),release)
  if q['group'] in ('housing','follower','adapter'):s.Placement=place.multiply(s.Placement)
  result[q['name']]=s
 c=pose['C'];b=pose['B']
 for x,side in [(-16,'left'),(16,'right')]:result['Crank_cheek_'+side]=rod((x,c[1],c[2]),(x,b[1],b[2]),8)
 result['Crank_pin']=cyl(5,40,-20,b[1],b[2],V(1,0,0))
 start=body_point(P,pose,(0,0,P['pulley_width']/2))
 result['Straight_exposed_screw']=rod(start,b,6.35)
 return pose,result
nominal,geom=pose_shapes(P['nominal_crank_angle_deg'])
for name in ('Crank_cheek_left','Crank_cheek_right','Crank_pin','Straight_exposed_screw'):
 add(name,geom[name],'dynamic',old if 'cheek' in name else dark,'B — pin joins straight sliding screw to the rotating crank. Its position is solved from the crank angle.')
# pose_shapes also carries dynamic objects, then overwrites them each call.
nominal,geom=pose_shapes(P['nominal_crank_angle_deg'])
pr=doc.addObject('App::FeaturePython','MotionParameters')
for name,val in [('CrankAngleDegrees',P['nominal_crank_angle_deg']),('HousingAngleDegrees',nominal['housing_angle_deg']),('PivotAZ',az),('PivotAY',ay),('ReleaseAngleDegrees',0)]:pr.addProperty('App::PropertyFloat',name);setattr(pr,name,val)
pr.addProperty('App::PropertyString','Status');pr.Status=P['status']
pr.addProperty('App::PropertyString','PoseInstructions');pr.PoseInstructions='Use pose_in_freecad.FCMacro, or change nominal_crank_angle_deg in parameters.json and regenerate. These properties are a snapshot.'
groups={}
for q in items:
 if q['ob'] is None:continue
 g=groups.get(q['group'])
 if g is None:g=doc.addObject('App::DocumentObjectGroup','Group_'+q['group']);g.Label=q['group'].replace('_',' ').title();groups[q['group']]=g
 g.addObject(q['ob']);q['ob'].Shape=geom[q['name']]
 if App.GuiUp:q['ob'].ViewObject.ShapeColor=tuple(q['color']);q['ob'].ViewObject.Visibility=q['group'] not in ('rejected','axes','glazing')
doc.recompute();doc.saveAs(str(ROOT/'cad/transom_offset_rev_e.FCStd'))
Part.export([q['ob'] for q in items if q['group'] not in ('rejected','axes','glazing')],str(ROOT/'cad/transom_offset_rev_e.step'))
# Base mesh is transformed by the same solver in the viewer; dynamics are separate sampled meshes.
def mesh(s):
 m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.45,AngularDeflection=.32,Relative=False);v,f=m.Topology
 return {'vertices':[[round(c,4) for c in p] for p in v],'faces':[list(t) for t in f]}
static=[{k:q[k] for k in ('name','group','color','note','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
samples=[];checks=[];collisions=[]
angles=list(range(int(P['crank_angle_min_deg']),int(P['crank_angle_max_deg'])+1,int(P['motion_sample_step_deg'])))
if P['crank_angle_max_deg'] not in angles:angles.append(P['crank_angle_max_deg'])
# Closed-form axis closure uses dense sampling independently of CAD collision sampling.
for theta in [P['crank_angle_min_deg']+i*(P['crank_angle_max_deg']-P['crank_angle_min_deg'])/1000 for i in range(1001)]:
 pose=solve(P,theta);assert alignment_error(P,pose)<1e-9
for theta in angles:
 pose,sh=pose_shapes(theta);checks.append({'crank_deg':theta,'screw_coordinate_mm':round(pose['screw_coordinate_mm'],5),'housing_deg':round(pose['housing_angle_deg'],5),'length_AB_mm':round(pose['length_AB_mm'],5),'axis_error_mm':alignment_error(P,pose)})
 samples.append({'theta':theta,'dynamic':[{'name':n,'group':'dynamic','color':old if 'cheek' in n else dark,'note':'Solved crank/screw geometry.','opacity':1}|mesh(sh[n]) for n in ('Crank_cheek_left','Crank_cheek_right','Crank_pin','Straight_exposed_screw')]})
 # Relevant physical question: moving assembly against fixed site and the output mechanism.
 fixed=[q for q in items if q['group'] in ('structure','roof','output')]
 moving=[q for q in items if q['group'] in ('housing','follower','adapter')]
 for q in moving:
  for e in fixed:
   ov=sh[q['name']].common(sh[e['name']]).Volume if sh[q['name']].BoundBox.intersect(sh[e['name']].BoundBox) else 0
   if ov>.1:collisions.append({'crank_deg':theta,'moving':q['name'],'fixed':e['name'],'overlap_mm3':round(ov,3)})
 for q in [q for q in moving if q['group'] in ('follower','adapter')]:
  for name in ('Crank_cheek_left','Crank_cheek_right','Crank_pin','Straight_exposed_screw'):
   ov=sh[q['name']].common(sh[name]).Volume if sh[q['name']].BoundBox.intersect(sh[name].BoundBox) else 0
   if ov>.1:collisions.append({'crank_deg':theta,'moving':q['name'],'fixed':name,'overlap_mm3':round(ov,3)})
 # Kinematic consequence of the old mount: pulley-to-roller axial and radial displacement.
 pp=body_point(P,pose,(0,0,0));u=pose['axis_unit'];cs=B['oring_section_mm']*math.sqrt(B['oring_id_mm']/B['groove_root_diameter_mm']);cy=-(P['pulley_od']/2+B['groove_root_diameter_mm']/2+cs-B['tire_compression_mm'])
 rel=V(0,cy,0)-V(*pp);axial=rel.dot(V(*u));radial=math.sqrt(max(0,rel.Length**2-axial**2))
 f=V(*body_point(P,pose,(0,cy,0)))-V(*pp)
 follower_axial=f.dot(V(*u));assert abs(follower_axial)<1e-8 and abs(f.Length-abs(cy))<1e-8
 checks[-1].update({'follower_axial_error_mm':round(abs(follower_axial),10),'follower_center_distance_mm':round(f.Length,5),'old_fixed_roller_axial_offset_mm':round(axial,3),'old_fixed_roller_center_distance_mm':round(radial,3)})
(ROOT/'output/model_data.json').write_text(json.dumps({'parts':static,'parameters':P,'samples':samples},separators=(',',':')))
files={}
for path in sorted((ROOT/'cad').glob('*.step')):
 s=Part.read(str(path));assert s.isValid() and s.Volume>0;files[path.name]={'valid':True,'solids':len(s.Solids)}
report={'revision':'E offset belt / braced mount','native_component_shapes':sum(q['ob'] is not None for q in items),'native_valid':all(q['ob'].Shape.isValid() for q in items if q['ob'] is not None),'exports':files,'axis_closure_samples':1001,'cad_motion_samples':len(angles),'motion_checks':checks,'site_collisions':collisions,'scope':'User identified the housing pivot at the short tube-side pin and the output axis at the long shaft. Stroke endpoints, trunnion position and site dimensions assumed. Zero axis error is a solver check, not a measured fit. CAD collision checks are sampled and exclude spring release motion, thread geometry and structural load capacity.'}
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'native_shapes':sum(q['ob'] is not None for q in items),'axis_samples':1001,'cad_poses':len(angles),'collisions':collisions[:12],'collision_count':len(collisions)},indent=2))

exec(compile((ROOT/'cad/check_offset.py').read_text(),str(ROOT/'cad/check_offset.py'),'exec'))
assert not collisions, 'Resolve motion interference before presenting the mounting candidate.'
