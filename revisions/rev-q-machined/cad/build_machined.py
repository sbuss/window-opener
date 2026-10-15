"""Rev Q machining study. Read P3 only; mill a structural tub and fixed bridge.
Units mm. Precision pivot bores require secondary finishing, not standard SCS tolerance.
"""
import sys,json,math,hashlib,ast
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];PR=R.parents[1];OLD=PR/'revisions/rev-p-value';V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
D=json.loads((OLD/'output/model_data.json').read_text());P=D['parameters'].copy()
P.update(revision='Q9 — independent direct pivot drops',status='Comparative machining study; NOT a fabrication release',body_floor_mm=5,body_wall_mm=5,cover_thickness_mm=3,body_bottom_radius_mm=2,cover_outer_radius_mm=.5,bridge_outer_radius_mm=1)
P['spring_eye_plane_offsets_mm']=[19.675,19.675]
P['body_rear_z_mm']=-163.5
P['body_length_mm']=192.5
P['motor_forward_shift_mm']=2.15
P['hinge_stations_z_mm']=[-151.5,-54]
P['hinge_support_spacing_mm']=97.5
P['shaft_length_mm']=60
P['integral_bearing_centres_z_mm']=[-36.7,-24.7]
P['bearing_model']='F626-2RS'
P['pivot_shoulder_length_mm']=10
P['wheel_overhang_mm']=24.7
P['shaft_axial_endplay_mm']=0.15
P['rear_shaft_collar_removed']=True
P['front_bearing_reversed']=False
P['floor_screen_load_N']=150
P['body_width_mm']=71
P['rear_end_wall_mm']=8
P['front_end_wall_mm']=8
P['rear_spring_forward_shift_mm']=25.175
P['baseline_P_preload_reference_Nmm']=P['target_preload_total_Nmm']
P['contact_overtravel_deg']=2
P['gland_center_xy_mm']=[-12.5,-104.5]
P['gland_sku']='LAPP 53111200'
P['gland_thread_length_mm']=8
P['shaft_material']='17-4PH H1025, certified wrought stock'
P['shaft_journal_diameter_mm']=5.985
P['rear_bearing_outer_float_mm']=.15
P['clamp_centres_z_mm']=[-155.0]
P['rear_drop_shim_nominal_mm']=.5
P['rear_drop_adjustment_xy_mm']=[1.0,.5]
P['longitudinal_fixed_bridge_removed']=True
P['front_capture_z_mm']=-31.0
P['existing_yoke_plane']='YZ, vertical above/below tube; user-corrected'
P['existing_yoke_strip_width_mm']=30.0
P['existing_yoke_strip_width_basis']='User confirmed about30mm on2026-10-15'
P['existing_yoke_mouth_height_mm']=60.0
P['existing_yoke_strip_thickness_mm']=4.0
P['lower_gap_finger_thickness_mm']=4.0
P['lower_gap_thickness_basis']='4mm strap and4mm finger are provisional;photo mouth height~60,collarOD41 give5.5mm local gap before finger'
P['keeper_width_mm']=56.0
P['keeper_length_mm']=22.0
P['keeper_bolt_x_mm']=22.0
P['keeper_bolt_length_mm']=16.0
P['front_capture_note']='User-selected lower-gap attachment to the vertical gear-tube C-yoke,plusone rearpipeclamp. Capturesone lowerleg only;30mm stripwidth user-confirmed. Other contact dimensionsphoto-estimated;physicalfitrequireschecking.'
P['clear_tube_mount_zone_estimate_z_mm']=[-195,-140]
P['rear_bare_tube_photo_reading_mm']=80.0
P['site_structure_source']='User7408/7410/7411/7412:vertical C-yoke,roughly60mm mouth,20mm tail-to-swivel gap,80mm cap-side baretube;readingsnot metrology. AbsoluteZstations remain provisional.'
P['clamp_sku']='Walraven CR3379028'
P['clamp_boss_radius_mm']=25.4
P['clamp_boss_radius_assumed_mm']=25.4
P['integral_bearing_centres_z_mm']=[-36.85,-24.7]
P['preload_note']='Inherited P reference only; Q conditional spring requirement is calculated in output/comparison_metrics.json.'
CY=P['roller_center_y_mm'];F=CY-27;S=V(18,-54,0);T=3.175
p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
path=OLD/'cad/transom_value_rev_p.FCStd';baseline_sha=hashlib.sha256(path.read_bytes()).hexdigest()
src=A.openDocument(str(path));doc=A.newDocument('TransomMachinedRevQ');items=[];old={};meta={q['name']:q for q in D['parts']}
def add(name,sh,role='follower',moving=True,color=(.72,.75,.76),sku='',note=''):
 assert sh.isValid() and sh.Volume>0,name
 o=doc.addObject('PartDesign::Feature',name);o.Label=name.replace('_',' ');o.Shape=sh
 for k,v in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:o.addProperty('App::PropertyString',k);setattr(o,k,v)
 o.addProperty('App::PropertyBool','SpringMoving');o.SpringMoving=moving
 items.append(dict(name=name,base=sh,group=role,spring_moving=moving,color=color,sku=sku,note=note,opacity=1,ob=o));return sh
remove=('Custom_','Joint_','Enclosure_','Base_M4_','Spacer_88_','Bearing_riser_','Direct_mount_bolt_')
removed=[]
for o in src.Objects:
 if 'Role' not in o.PropertiesList or o.Role=='dynamic':continue
 n=o.Label.replace(' ','_');sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 old[n]=sh
 if n.startswith(remove):removed.append(n);continue
 if n.startswith(('Bearing_post_','Internal_pivot_pin_','Internal_fixed_bush_','Internal_shaft_spacer_','Internal_M5_')) or n=='Shaft_collar_front':removed.append(n);continue
 if n.startswith('Direct_pipe_liner_') or n=='Direct_pipe_clamp_-40':continue
 if n.startswith('Extension_anchor_-166_') or n=='Extension_spring_-166' or n in ('Shaft_collar_rear','Front_inner_race_spacer'):continue
 if n in ('GM37_motor_envelope','GM37_output_shaft','Motor_clamp_88','Flexible_6_to_6_coupler'):sh.translate(V(0,0,2.15))
 if n.startswith('Internal_') and '-166' in n:sh.translate(V(0,0,14.5))
 if n=='Bearing_post_24':sh.rotate(V(0,CY,24),V(0,1,0),180)
 if n=='Stock_6mm_D_shaft':
  sh=Part.makeCylinder(5.985/2,60,V(0,CY,-52.85))
  level=5.45-5.985/2
  cut=Part.makeBox(20,12,30,V(-10,level,-19.7))
  cut=cut.fuse(Part.makeCylinder(2,20,V(-10,level+2,-19.7),V(1,0,0)))
  cut.rotate(V(0,0,0),V(0,0,1),45);cut.translate(V(0,CY,0))
  sh=sh.cut(cut)
 if n.startswith('Direct_pipe_clamp_'):
  z={-145:-155.0}[int(n.split('_')[-1])];center=V(0,0,z-10)
  sh=Part.makeCylinder(17.437325106,20,center).cut(Part.makeCylinder(P['tube_od']/2+2.5,20,center))
  sh=sh.fuse(Part.makeCylinder(9,8.1,V(0,-25.4,z),V(0,1,0)))
  for x in (-29.21,16):sh=sh.fuse(Part.makeBox(13.21,7,20,V(x,-3.5,z-10)))
  sh=sh.cut(Part.makeCylinder(P['tube_od']/2+2.5,20,center)).cut(Part.makeCylinder(4.7625,12,V(0,-25.4,z),V(0,1,0))).removeSplitter()
 q=meta[n];sku=q['sku'];note=q['note']
 if n=='Stock_6mm_D_shaft':sku='Q04_axle';note='Specified 17-4PH H1025 axle,60mm long; full-round5.985+/-0.002mm journals,forward5.45+/-0.025mm D-flat and R2 runout. See Q9_INTERFACE_CONTROL.md;150N static calculation is not a fatigue proof.'
 if n.startswith('Direct_pipe_clamp_'):sku='Walraven CR3379028';note='Current BISMAT Flash25-28mm,3/8-16 connection;58.42mm width,43.18mm height,20mm band,h25.4mm. Catalog outer envelope and simplified boss/latch; no detailed latch/tool geometry claimed.'
 if n=='Motor_clamp_88':note='Q5 motor clamp at Z=-85.85; feet seat on integral 10 mm pedestals. M4x20 gives 6 mm nominal engagement.'
 if n=='Flexible_6_to_6_coupler':note='Q5 25 mm coupling; rear axial stop via 2 mm spacer. Rear spacer meets coupling; nominal0.15mm free gap is at the rear OUTER bearing flange. Opposing inner-ring stop is wheel hub via second2mm spacer.'
 if n=='Bearing_post_24':note='Q4 front bearing post rotated180 degrees about vertical axis. Protruding inner race now faces front collar directly; deletes separate front spacer.'
 if n.startswith('Direct_pipe_clamp_'):n='Direct_pipe_clamp_'+str(z)
 add(n,sh,o.Role,o.SpringMoving,q['color'],sku,note)
A.closeDocument(src.Name)
for n,sh in old.items():
 if not (n.startswith('Extension_anchor_-54_') or n=='Extension_spring_-54'):continue
 q=meta[n];shifted=sh.copy();shifted.translate(V(0,0,-97.5))
 add(n.replace('-54','-166'),shifted,q['group'],q['spring_moving'],q['color'],q['sku'],'Q4 rear station moved14.5mm; spring/anchor uses the front assembly on the wheel side of the ear; '+q['note'])
def cyl(r,h,p,u=(0,0,1)):return Part.makeCylinder(r,h,V(*p),V(*u))
# The existing stock2mm spacer is reused at the rear bearing.
for name,z in [('Rear_inner_race_spacer',-41.85),('Front_inner_race_spacer',-21.7)]:
 add(name,cyl(4,2,(0,CY,z)).cut(cyl(3.05,2,(0,CY,z))),sku='1521-0008-0020',note='Stock 2 mm spacer touches inner ring only; Rear bearing/spacer shift0.15mm back:rear outer ring floats axially with0.15mm flange gap;locating front ring retained. See Q9_INTERFACE_CONTROL.md.')
# Catalog boundary envelopes; races and seals are simplified, no internal balls modeled.
for name,z,front in [('Integral_bearing_rear',-39.85,False),('Integral_bearing_front',-27.7,True)]:
 sh=cyl(9.5,6,(0,CY,z)).cut(cyl(3,6,(0,CY,z)))
 flangez=z+4.5 if front else z
 sh=sh.fuse(cyl(11,1.5,(0,CY,flangez)).cut(cyl(3,1.5,(0,CY,flangez))))
 add(name,sh,color=(.38,.40,.41),sku='SMB F626-2RS',note='Catalog envelope 6x19x6 mm, flange 22x1.5 mm included in width. Opposed bearings;rear outer flange has0.15mm free gap,front bearing locates. Slip-bonded inner journals;outer rear seat remains unbonded for thermal movement.')
# Reverse insertion: head on moving-ear side, shoulder seats in threaded fixed boss.
for ident,z in [(-166,-151.5),(-54,-54)]:
 shoulder_end=z+.475;headseat=shoulder_end+10
 sh=cyl(3,10,(18,-54,shoulder_end)).fuse(cyl(5,3,(18,-54,headseat))).fuse(cyl(2.5,6,(18,-54,shoulder_end-6)))
 add('Internal_pivot_pin_'+str(ident),sh,'adapter',False,sku='90323A335',note='6x10 low-head shoulder screw, M5x6 thread, reversed insertion into fixed bridge. 0.30 mm nominal moving-bushing endplay; no spacer, fixed bushing, nut or washer.')
# Complete existing operator casing/cover flanges are obstacles, not a bare tube.
# These are conservative photo-derived envelopes;measured sizes remain pending.
for z in P['clamp_centres_z_mm']:
 add('Direct_pipe_liner_'+str(z),cyl(P['tube_od']/2+2.5,20,(0,0,z-10)).cut(cyl(P['tube_od']/2,20,(0,0,z-10))),'adapter',False,color=(.12,.12,.12),sku='CR3379028 included EPDM liner',note='20mm band on photo-estimated clear tube;no clamp may pass over cast flanges/swivelpad.')
# The gear-tube C-yoke is a vertical formed strip, not horizontal side flanges.
# Its30mm transverse width is user-confirmed;4mm thickness/profile stations remain provisional.
case=cyl(20.5,19,(0,0,-39)).cut(cyl(P['tube_od']/2,19,(0,0,-39)))
add('Existing_worm_head_casting',case,'housing',False,color=(.31,.29,.25),note='Dark collar envelope from7410;OD41,length19 are photo estimates. New jaw clears it;no attachment to this collar.')
W=P['existing_yoke_strip_width_mm']
for side in (-1,1):
 profile=[(-100,14),(-47,14),(-43,26),(-15,26),(-15,30),(-46,30),(-50,18),(-100,18)]
 pts=[V(-W/2,side*y,z) for z,y in profile]
 flange=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(W,0,0))
 add('Existing_cover_flange_'+str(side),flange,'housing',False,color=(.59,.53,.41),note='Vertical upper/lower C-yoke legs bolted to gear tube;30mm stripwidth user-confirmed. Mouthheight60,thickness4 and steppedprofile are photo-derived provisional dimensions.')
 for z in (-55,-85):
  sh=cyl(6.5,5,(0,side*18,z),(0,side,0))
  add('Existing_cover_bolt_'+str(side)+'_'+str(z),sh,'housing',False,color=(.43,.41,.34),note='Existing yoke bolts point vertically;keptclearanduntouched. Photo-derivedstations,not new fasteners.')
web=Part.makeBox(W,60,4,V(-W/2,-30,-19))
add('Existing_yoke_front_return',web,'housing',False,color=(.59,.53,.41),note='Vertical front return joins upper/lower legs behindpulley. Local shape is a clearance proxy;not a new part.')
pad=cyl(17.5,30,(0,0,-132)).cut(cyl(P['tube_od']/2,30,(0,0,-132)))
add('Existing_swivel_pad',pad,'housing',False,color=(.63,.62,.55),note='Existing integral swivel pad joins tube to transversetrunnion;photo-based keepoutextends toZ=-140.')
def poly(ps):return Part.Face(Part.makePolygon([V(x,y,0) for x,y in ps+[ps[0]]]))
def rounded(x,y,w,h,r):
 # Exact tangent arcs; supported inside corners, not cosmetic mesh smoothing.
 pieces=[]
 if w>2*r+1e-8:pieces.append(Part.makeBox(w-2*r,h,1,V(x+r,y,0)))
 if h>2*r+1e-8:pieces.append(Part.makeBox(w,h-2*r,1,V(x,y+r,0)))
 b=pieces[0] if pieces else cyl(r,1,(x+r,y+r,0))
 for piece in pieces[1:]:b=b.fuse(piece)
 for xx in (x+r,x+w-r):
  for yy in (y+r,y+h-r):b=b.fuse(cyl(r,1,(xx,yy,0)))
 b=b.removeSplitter();return max([f for f in b.Faces if abs(f.CenterOfMass.z)<1e-7],key=lambda f:f.Area)
def xzface(face,y):
 s=face.copy();s.Placement=A.Placement(V(0,y,0),A.Rotation(V(1,0,0),90));return s
# Top-open tub: one pocket,R12 inside plan corners,5mm side walls/floor and8mm end walls.
# x=-38..33; z=-163.5..52. Front roof drops away from the existing pulley.
outer=rounded(-38,-163.5,71,192.5,17);inner=rounded(-33,-155.5,61,176.5,12)
blank=xzface(outer,F-5).extrude(V(0,-58-(F-5),0))
# Round only the exposed underside perimeter; floor and cover seating remain flat.
bottom_edges=[e for e in blank.Edges if e.BoundBox.YLength<1e-6 and abs(e.BoundBox.YMin-(F-5))<1e-6]
assert len(bottom_edges)==8
blank=blank.makeFillet(P['body_bottom_radius_mm'],bottom_edges)
pocket=xzface(inner,F).extrude(V(0,90,0))
body=blank.cut(pocket)
# Cut height above a ramp: z=-38 -> y=-58, z=-18 -> y=-75.
cap=poly([(-38,-58),(-18,-75),(60,-75),(60,10),(-38,10)]).extrude(V(0,0,100))
# local axes (z,y,extrusion) -> world (x,y,z)
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
cap.Placement=A.Placement(V(50,0,0),side_rot);body=body.cut(cap)
# Fixed-ear sweep openings, open from the top and radiused at their roots.
slots=[]
for z in (-151.5,-54):
 slot=rounded(z-6,-96,10,80,4).extrude(V(0,0,100));slot.Placement=A.Placement(V(50,0,0),side_rot)
 body=body.cut(slot);slots.append(slot)
# Integrated motor and bearing pedestals. Their top datums match the stock mounts.
for z,h in [(-85.85,10)]:
 for x in (-16,16):
  boss=cyl(5,h+1,(x,F-1,z),(0,1,0));body=body.fuse(boss)
  body=body.cut(cyl(2.4,40,(x,F-9,z),(0,1,0)))
  cb=1 if z==-85.85 else 0
  if cb:body=body.cut(cyl(4,cb,(x,F-5,z),(0,1,0)))
# Two opposed flanged bearings in a single integral saddle, both behind the tire.
# One continuous precision bore keeps both seats coaxial; no loose blocks/bolts.
saddle=cyl(13.5,15,(0,CY,-38.2)).fuse(Part.makeBox(27,CY-F+1,15,V(-13.5,F-1,-38.2)))
body=body.fuse(saddle)
body=body.cut(cyl(9.50775,17,(0,CY,-39.2)))
# 0.3 mm entry break, bearing corner clearance; specify precision fits separately.
body=body.cut(Part.makeCone(9.8,9.5,.3,V(0,CY,-38.2),V(0,0,1)))
body=body.cut(Part.makeCone(9.8,9.5,.3,V(0,CY,-23.2),V(0,0,-1)))
# Compact side-wall supports replace the two full-width internal uprights.
helpers=ast.parse((OLD/'cad/build_fabrication.py').read_text())
exec(compile(ast.Module(body=[n for n in helpers.body if isinstance(n,ast.FunctionDef) and n.name=='arcslot'],type_ignores=[]),'<arcslot>','exec'))
STOP=S+V(4,-17,0)
for z in (-145.5,-48):
 # The short right-wall ear carries the existing pivot and release-stop slot.
 # It ends at y=-84, well above the floor; its load reaches the floor via the wall.
 sh=poly([(8,-84),(28,-84),(28,F+72),(23,F+76),(13,F+76),(8,F+72)]).extrude(V(0,0,T))
 sh=sh.makeFillet(2,[e for e in sh.Edges if e.BoundBox.ZLength>T-.001]);sh.translate(V(0,0,z))
 sh=sh.cut(cyl(4,9,(18,-54,z-1)))
 arc=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4)+math.radians(2),6.5).extrude(V(0,0,9));arc.translate(V(0,0,z-1));sh=sh.cut(arc)
 body=body.fuse(sh)
 # Independent low left-wall tab retains the adjustable spring anchor.
 tab=poly([(-33,F-1),(-19,F-1),(-19,-90),(-33,-90)]).extrude(V(0,0,T))
 tab=tab.makeFillet(2,[e for e in tab.Edges if e.BoundBox.ZLength>T-.001]);tab.translate(V(0,0,z))
 adjust=rounded(-28.25,-109.25,4.5,16.5,2.25).extrude(V(0,0,9));adjust.translate(V(0,0,z-1));tab=tab.cut(adjust)
 body=body.fuse(tab)
 # Radiused roots spread the pivot into the wall and spring load into wall/floor.
 for left,rad,xx,yy,ybase in [(True,5,-33,-94,F),(False,12,16,-58,-84)]:
  for front in (False,True):
   facez=z+T if front else z;zz=facez if front else facez-rad
   fil=Part.makeBox(rad,yy-ybase,rad,V(xx,ybase,zz))
   ccx=xx+rad if left else xx;ccz=facez+rad if front else facez-rad
   fil=fil.cut(cyl(rad,yy-ybase+2,(ccx,ybase-1,ccz),(0,1,0)))
   if left:fil=fil.cut(cyl(5.6,rad+2,(-26,-102,zz-1)))
   body=body.fuse(fil)
# Re-cut the moving joint reliefs through the new root radii, preserving the
# original3.175mm bearing/stop web. Fillets must not fill a functional opening.
for slot in slots:body=body.cut(slot)
for z in (-145.5,-48):
 body=body.cut(cyl(4,T+26,(18,-54,z-13)))
 for zz in (z-13,z+T):
  body=body.cut(cyl(6.5,13,(18,-54,zz)))
  clearance=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4),10).extrude(V(0,0,13));clearance.translate(V(0,0,zz));body=body.cut(clearance)
 arc=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4)+math.radians(2),6.5).extrude(V(0,0,T));arc.translate(V(0,0,z));body=body.cut(arc)
# Simple R2 cutter relief clears the fixed rear clamp head throughout release.
# It removes the upper inner corner only; the full pivot land remains below it.
headclear=rounded(-5,-48,17,30,2).extrude(V(0,0,20));headclear.translate(V(0,0,-155));body=body.cut(headclear)
# Clear the relocated motor while preserving the outer wall load path.
body=body.cut(cyl(20,83,(0,CY+7,-151)))
for z in (-151.5,-54):body=body.cut(cyl(7,12,(18,-54,z-8)))
# Rear gland and outside-access drive mounting screws; bearing insertion is shortened.
# Q6: threaded cable entry removes the inaccessible internal nut.
# Cylinder is the nominal M12 major diameter, NOT the tap-drill size.
body=body.cut(cyl(6,20,(-12.5,-104.5,-168.5)))
gland=cyl(8.5,22,(-12.5,-104.5,-185.5)).fuse(cyl(6,8,(-12.5,-104.5,-163.5)))
gland=gland.cut(cyl(3.5,30.2,(-12.5,-104.5,-185.6)))
add('Cable_gland_threaded_entry',gland,color=(.12,.12,.12),sku='LAPP 53111200',note='M12x1.5,8mm mounting thread,30mm overall;17mm diameter body envelope. Screws into tapped rear wall from outside. No internal nut at motor; no enclosure ingress certification.')
# Separate motor-temperature sensor cable uses a second, identical threaded entry.
body=body.cut(cyl(6,20,(12.5,-104.5,-168.5)))
sensor_gland=gland.copy();sensor_gland.translate(V(25,0,0))
add('Cable_gland_sensor_entry',sensor_gland,color=(.12,.12,.12),sku='LAPP 53111200',note='Dedicated three-conductor motor-temperature cable entry;M12x1.5,8mm thread,17mm body envelope.')
# Front machining/service access; bore both bearing seats from one direction.
# Locally 2mm panel land accepts a stock 1-inch plug. 31mm inner recess clears fingers.
body=body.cut(cyl(12.7,12,(0,CY,20)))
body=body.cut(cyl(15.5,7,(0,CY,20)))
plug=cyl(12.65,11,(0,CY,18)).fuse(cyl(15.3,2.5,(0,CY,29)))
add('Access_hole_plug',plug,color=(.12,.12,.12),sku='Heyco 2713 DP1000',note='Conservative 13.5 mm deep envelope around catalog 11.5 mm overall plug: 25.4mm hole,30.6mm head;2mm wall. Snap fingers and dome simplified. No ingress rating claimed.')
body=body.cut(cyl(7,22,(18,-54,-171.5))) # rear pivot-head withdrawal notch
# Rear anchor now points forward; no rear-wall spring-pin clearance hole is needed.
# Four cover screws into substantial integral rim bosses, not captured edge nuts.
cover_xy=[(-33,-118.5),(28,-118.5),(-27,22),(22,22)] # x,z stations
thread_specs=[dict(part='Q01_body',x=-12.5,y=-104.5,z=-163.5,axis=[0,0,1],thread='M12x1.5',thread_depth_mm=8,modeled_depth_mm=8,notes='Through thread; nominal major diameter in STEP. Select proper tap drill, nominal 10.5mm. Keep entry/exit breaks small enough for >=6mm usable thread; external gland seated against rear face.')]
thread_specs.append(dict(part='Q01_body',x=12.5,y=-104.5,z=-163.5,axis=[0,0,1],thread='M12x1.5',thread_depth_mm=8,modeled_depth_mm=8,notes='Second threaded entry for motor sensor cable;nominal10.5mm tap drill,at least6mm usable thread.'))
def top(z):return -58 if z<=-38 else (-75 if z>=-18 else -58-(z+38)*17/20)
for x,z in cover_xy:
 yy=top(z);boss=cyl(5,12,(x,yy-12,z),(0,1,0));body=body.fuse(boss)
 body=body.cut(cyl(2,11,(x,yy-11,z),(0,1,0)));thread_specs.append(dict(part='Q01_body',x=x,y=yy,z=z,axis=[0,-1,0],thread='M4x0.7',thread_depth_mm=9.5,modeled_depth_mm=11))
body=body.removeSplitter()
# A single stepped service cover; machined as a thin open plate, not six wall panels.
# Its underside follows the rim; extra straight material at the ramp is removed below.
cover=xzface(outer,-58).extrude(V(0,3,0))
# build the descending ramp/nose as one connected solid via cross-section sweep
section=poly([(-163.5,-58),(-38,-58),(-18,-75),(29,-75),(29,-72),(-18,-72),(-38,-55),(-163.5,-55)]).extrude(V(0,0,71))
section.Placement=A.Placement(V(33,0,0),side_rot)
cover=section.common(xzface(outer,-130).extrude(V(0,100,0)))
# Break the exposed upper outside rim, keeping the cover underside flat.
def exterior_top_edge(e):
 for u in (0,.5,1):
  pt=e.valueAt(e.FirstParameter+(e.LastParameter-e.FirstParameter)*u)
  if abs(pt.y-(top(pt.z)+3))>1e-5:return False
  if outer.OuterWire.distToShape(Part.Vertex(V(pt.x,pt.z,0)))[0]>1e-5:return False
 return True
cover_edges=[e for e in cover.Edges if exterior_top_edge(e)]
assert cover_edges
cover=cover.makeFillet(P['cover_outer_radius_mm'],cover_edges)
# Wheel mouth and openings for the stationary bridge / pivot ends / spring tops.
cutouts=[(-28,-17,56,34,6),(-33,-152.5,64,29,3),(-33,-60,64,32,3),(12,-165.5,12,16,3),(12.5,-137,11,83,3)]
for x,z,w,l,rad in cutouts:cover=cover.cut(xzface(rounded(x,z,w,l,rad),-135).extrude(V(0,120,0)))
for x,z in cover_xy:
 yy=top(z);cover=cover.cut(cyl(2.4,12,(x,yy-2,z),(0,1,0)))
 # ISO10642 stainless head maximum8.96mm;9.1mm90degree countersink.
 cover=cover.cut(Part.makeCone(2.4,4.55,2.15,V(x,yy+.85,z),V(0,1,0)))
for z in (-151.5,-54):cover=cover.cut(cyl(7,12,(18,-54,z-8)))
cover=cover.removeSplitter()
# One fixed machined bridge replaces the flat backbone and its two bolted ears.
yoke=xzface(rounded(-31,-192,65,149,5),-33.4).extrude(V(0,8,0))
bridge_edges=[e for e in yoke.Edges if e.BoundBox.YLength<1e-6 and (abs(e.BoundBox.YMin+33.4)<1e-6 or abs(e.BoundBox.YMin+25.4)<1e-6)]
yoke=yoke.makeFillet(P['bridge_outer_radius_mm'],bridge_edges)
for x in (-22,18):
 yoke=yoke.fuse(Part.makeBox(4,10.6,147,V(x,-44,-190)))
for z in P['clamp_centres_z_mm']:
 yoke=yoke.cut(cyl(5,12,(0,-35.4,z),(0,1,0)))
 yoke=yoke.cut(cyl(12.25,2.95,(0,-33.4,z),(0,1,0)))
for z in (-151.5,-54):
 ear=poly([(-31,-33.4),(30,-33.4),(30,-88.175),(11,-88.175),(11,-63.175),(-23,-63.175),(-31,-50.175)]).extrude(V(0,0,T));ear=ear.makeFillet(2,[e for e in ear.Edges if e.BoundBox.ZLength>T-.001]);ear.translate(V(0,0,z))
 for x,y,rad in [(18,-54,4),(-26,-47,2.25),(22,-71,2.25),(3,CY-1,14)]:ear=ear.cut(cyl(rad,10,(x,y,z-2)))
 yoke=yoke.fuse(ear)
# Local underside pockets retain the original pivot/spring clearance datums.
for z in (-145.5,-48):
 relief=xzface(rounded(6,z-1,26,14,3),-45).extrude(V(0,6.825,0));yoke=yoke.cut(relief)
for z in (-139.5,-40):
 relief=xzface(rounded(-32,z,13,20,3),-45).extrude(V(0,4,0));yoke=yoke.cut(relief)
# Rear clamp stays clear of the old housing swivel. Its socket recess opens
# through the relocated ear's top centre, preserving its two side load paths.
# No second tube clamp at the front:the existing cast yoke is captured below.
for z in (-151.5,-54):
 # Stationary boss grows rearward; moving pivot remains in existing sidewall ear.
 stop=z+.475
 yoke=yoke.fuse(cyl(6.5,10.7,(18,-54,z-7.525)))
 yoke=yoke.cut(cyl(3,3.175-.475+.1,(18,-54,stop)))
 yoke=yoke.cut(cyl(2.5,7,(18,-54,stop-7)))
 thread_specs.append(dict(part='Q03_bridge',x=18,y=-54,z=stop,axis=[0,0,-1],thread='M5x0.8',thread_depth_mm=7,modeled_depth_mm=7,note='6 mm screw engagement; shoulder seats at start of M5 thread. External accessible bore; verify runout.'))
# Motor rear casing sweeps past this ear; open its central area, keep wall/pivot paths.
yoke=yoke.cut(cyl(22,5,(0,CY+7,-152)))
yoke=yoke.removeSplitter()
# Relieve the bridge centre around the old yoke's downward step;retain two side rails.
yoke=yoke.cut(Part.makeBox(W+4,26,11,V(-W/2-2,-38,-51))).removeSplitter()
# Local lower-leg clip:upper finger enters the bottom gap;smallpressureplate below.
# The two side connections bypass only the width of this one30mm strip.
cz=P['front_capture_z_mm'];bx=P['keeper_bolt_x_mm']
for x in (-bx,bx):
 post=xzface(rounded(x-5,cz-18,10,29,2),-26).extrude(V(0,8,0))
 root=Part.makeBox(10,7.6,6,V(x-5,-33.4,cz-18))
 yoke=yoke.fuse(root).fuse(post)
finger=xzface(rounded(-bx,cz-11,2*bx,22,2),-26).extrude(V(0,4,0))
yoke=yoke.fuse(finger).removeSplitter()
for x in (-bx,bx):
 yoke=yoke.cut(cyl(2,10,(x,-27,cz),(0,1,0)))
 thread_specs.append(dict(part='Q03_bridge',x=x,y=-26,z=cz,axis=[0,1,0],thread='M4x0.7 through',thread_depth_mm=8,modeled_depth_mm=10,note='LowerclipM4x16 entersfromroomside;minimum6mm effective engagement after entrybreak. Throughtipprotrusion mustclearcollar. No full-yoke keeper/spacers.'))
yoke=yoke.removeSplitter()
keeper=xzface(rounded(-28,cz-11,56,22,2),-34).extrude(V(0,4,0))
for x in (-bx,bx):keeper=keeper.cut(cyl(2.4,6,(x,-35,cz),(0,1,0)))
# Independent local drops replace the connecting backbone. Existing pivot centres remain.
# Keep the front lower-leg jaw and its local pivot/spring support as one machined part.
front_drop=yoke.common(Part.makeBox(100,130,55,V(-50,-120,-65))).removeSplitter()
# Rear clamp moves20mm toward the wheel, leaving5mm nominal clearance to the
# provisional swivel exclusion boundary. A short drop carries only the rear joint.
rear_drop=yoke.common(Part.makeBox(100,130,29,V(-50,-120,-166.5))).removeSplitter()
# Remove nonfunctional pad wings above the transverse pivot/spring web.
for x in (-50,22):
 rear_drop=rear_drop.cut(Part.makeBox(28,20,40,V(x,-33.4,-170)))
# Oversize clearance permits alignment;the hex head still has an inspected annular seat.
rear_z=P['clamp_centres_z_mm'][0]
rear_drop=rear_drop.cut(cyl(6,40,(0,-65,rear_z),(0,1,0)))
rear_drop=rear_drop.cut(cyl(12.25,31.6,(0,-65,rear_z),(0,1,0)))
# Shave0.5mm from the pad to make room for a stock alignment shim, keeping bolt grip.
rear_drop=rear_drop.cut(Part.makeBox(60,.6,40,V(-30,-25.9,-170))).removeSplitter()
# Ease newly exposed cut ends; retain flat mating pads and precision seats.
for shape,ends in ((front_drop,(-65,)),(rear_drop,(-166.5,-137.5))):
 edges=[e for e in shape.Edges if e.BoundBox.ZLength<1e-7 and any(abs(e.BoundBox.ZMin-z)<1e-7 for z in ends)]
 if edges:
  eased=shape.makeFillet(.5,edges)
  if shape is front_drop:front_drop=eased
  else:rear_drop=eased
# The two drops have no material connection;the housing's aligned bushes locate them
# while the pipe clamp is positioned and the rear seat is shimmed and tightened.
shim=cyl(8,.5,(0,-25.9,rear_z),(0,1,0)).cut(cyl(5,.5,(0,-25.9,rear_z),(0,1,0)))
add('Rear_drop_alignment_shim',shim,'adapter',False,color=(.55,.57,.58),sku='HSHN-10-16-0.5-A2',note='Stock DIN98810x16x0.5 shim. Measure/select actual thickness to align independent drops;up to1mm gap and1.0mm lateral adjustment. Catalog thickness tolerance is not the residual joint-axis tolerance.')
for spec in thread_specs:
 if spec['part']=='Q03_bridge':spec['part']='Q03_front_drop' if spec['z']>-100 else 'Q06_rear_drop'
# Store finished pivot bores in assembly. Quote solids have7.8mm finishing pilots.
custom=[('Machined_body',body,'follower',True,'Q01_body'),('Machined_cover',cover,'follower',True,'Q02_cover'),('Machined_front_drop',front_drop,'adapter',False,'Q03_front_drop'),('Machined_rear_drop',rear_drop,'adapter',False,'Q06_rear_drop'),('Front_capture_keeper',keeper,'adapter',False,'Q05_keeper')]
manifest=[]
for n,sh,role,moving,sku in custom:
 assert len(sh.Solids)==1,(n,len(sh.Solids))
 add(n,sh,role,moving,(.72,.75,.76) if n!='Machined_cover' else (.80,.81,.79),sku,'Q9 independent pivot drops; no longitudinal bridge. Front jaw includes its drop; stock rear clamp attaches to a short shim-adjusted drop. Housing remains moving on the two aligned pivots. Prototype, not fabrication release.')
 quote=sh.copy()
 stations=(-145.5,-48) if sku=='Q01_body' else ()
 for z in stations:
  # Add back0.1mm radial stock in the3.175mm local bearing web.
  # Outer radius4.02 overlaps existing metal; a merely tangent ring can export as two solids.
  quote=quote.fuse(cyl(4.02,T,(18,-54,z)).cut(cyl(3.9,T,(18,-54,z)))).removeSplitter()
 assert quote.isValid() and len(quote.Solids)==1,(sku,'pilot union')
 quote.exportStep(str(R/'machining'/f'{sku}.step'));sh.exportStep(str(R/'machining'/f'{sku}_finished_reference.step'))
 b=quote.BoundBox
 manifest.append(dict(id=sku,quantity=1,material='6061-T6',quote_step=sku+'.step',finished_reference=sku+'_finished_reference.step',dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=quote.Volume,mass_g=quote.Volume*.0027,secondary_operation='Finish two pivot pilots to 8H7 and coaxial bearing seats to 19H7; seat separation and alignment per MANUFACTURING.md' if stations else ('M5x0.8 pivot taps with stepped matched shoulder registers; see tapping table' if sku in ('Q03_front_drop','Q06_rear_drop') else ('Flatcut56x22x4mm pressureplate,R2corners,two4.8holes44apart;inspectlowerlegthickness/gap before machining' if sku=='Q05_keeper' else 'Verify cover flatness and fit')),status='STUDY / supplier review required'))
axle=next(q['base'] for q in items if q['name']=='Stock_6mm_D_shaft')
axle.exportStep(str(R/'machining/Q04_axle.step'));axle.exportStep(str(R/'machining/Q04_axle_finished_reference.step'))
b=axle.BoundBox;manifest.append(dict(id='Q04_axle',quantity=1,material='17-4PH H1025 wrought;certified',quote_step='Q04_axle.step',finished_reference='Q04_axle_finished_reference.step',dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=axle.Volume,mass_g=axle.Volume*.0078,secondary_operation='Finish diameter5.985+/-0.002mm,flat5.45+/-0.025mm,R2runout;seeQ9_INTERFACE_CONTROL.md',status='Dimensioned prototype;material certificate and inspection required'))
for x in (-bx,bx):
 bolt=cyl(2,16,(x,-34,cz),(0,1,0)).fuse(cyl(3.5,4,(x,-38,cz),(0,1,0)))
 add('Front_capture_M4_'+str(int(x)),bolt,'adapter',False,sku='2800-0004-0016',note='StockM4x16 lowerclipbolt;4mmplate+nominal4mm oldstrip gives8mm insertioninto8mmthroughwing. Tighten only after broad opposing padsseat;castingstrength/preload unqualified.')
# Every changed fastener has a modeled head and a recorded grip stack.
for z,h,L in [(-85.85,10,20)]:
 for x in (-16,16):
  floor_grip=4 if z==-85.85 else 5
  sh=cyl(2,L,(x,F-floor_grip,z),(0,1,0)).fuse(cyl(3.5,4,(x,F-floor_grip-4,z),(0,1,0)))
  add(f'Q_drive_M4_{z}_{x}',sh,sku=f'M4x{L} ISO4762',note=f'Counterbored floor grip{floor_grip}mm plus{h}mm integrated pedestal; nominal{L-floor_grip-h}mm engagement. Stock ServoCity M4 screw.')
for x,z in cover_xy:
 yy=top(z);head=Part.makeCone(2,4.48,2.48,V(x,yy+.52,z),V(0,1,0));sh=cyl(2,10,(x,yy-7,z),(0,1,0)).fuse(head)
 add(f'Q_cover_M4_{x}_{z}',sh,sku='Accu SSK-M4-10-A2 ISO10642',note='ISO10642 stainless10mm overall,headup to8.96mm,9.1mm countersink;9.5mm minimum usable M4 thread. Includes countersink-seating depth in worst-case engagement check.')
for z in P['clamp_centres_z_mm']:
 sh=cyl(4.7625,12.7,(0,-30.45,z),(0,1,0)).fuse(cyl(8.5,7,(0,-37.45,z),(0,1,0)))
 add('Q_clamp_bolt_'+str(z),sh,'adapter',False,sku='3/8-16 x1/2 hex bolt',note='5.05mm drop-plus-shim grip gives7.65mm nominal insertion through local rear drop and shim;shorterbolt avoids old12.7mm insertion reaching pipe. Conservative17x7mm head,24.5mm recess supports the specified1mm lateral adjustment. Verify selected clamp usable thread before torque.')
# Save posed native assembly and a mesh in mechanism coordinates for real linkage motion.
for q in items:
 sh=q['base'].copy()
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color']
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a;return Part.makeCylinder(r,u.Length,a,u.normalize())
b,c=p['B'],p['C']
for x in (-16,16):add('Crank_'+str(x).replace('-','m'),rod((x,c[1],c[2]),(x,b[1],b[2]),8),'dynamic',False,(.57,.59,.55))
add('Crank_pin',rod((-20,b[1],b[2]),(20,b[1],b[2]),5),'dynamic',False)
add('Straight_screw',rod(body_point(P,p,(0,0,P['pulley_width']/2)),b,6.35),'dynamic',False)
for role in set(q['group'] for q in items):
 g=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:g.addObject(q['ob'])
doc.recompute();doc.saveAs(str(R/'cad/transom_machined_rev_q.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_machined_rev_q.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.4,AngularDeflection=.3,Relative=False);v,f=m.Topology;return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','spring_moving','color','sku','note','opacity')}|mesh(q['base']) for q in items if q['group']!='dynamic']
section=body.cut(Part.makeBox(6,120,260,V(-39,F+1,-195)))
parts.append(dict(name='Q_body_cutaway',group='follower',spring_moving=True,color=[.72,.75,.76],sku='DISPLAY ONLY',note='Virtual near-wall section, not a separate physical part.',opacity=1,**mesh(section)))
(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'machining/manifest.json').write_text(json.dumps(dict(parts=manifest,tapping=thread_specs,units='mm',manufacturing_release=False),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(baseline_sha256=baseline_sha,removed_parts=removed,custom_parts=[n for n,*_ in custom],part_count=len(items),custom_mass_g=sum(q['mass_g'] for q in manifest),manufacturing_release=False),indent=2)+'\n')
assert hashlib.sha256(path.read_bytes()).hexdigest()==baseline_sha
print('Built Q:',len(items),'components; machined mass',sum(q['mass_g'] for q in manifest),'g',flush=True)
