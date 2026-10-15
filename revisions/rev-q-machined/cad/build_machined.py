"""Q17 unified system study. Read preserved P3;stock wheel-bearing cartridge and clearance pivots.
Units mm. Q16 uses stock wheel bearing posts and deliberately loose plain pivots.
"""
import sys,json,math,hashlib,ast
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];PR=R.parents[1];OLD=PR/'revisions/rev-p-value';V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
D=json.loads((OLD/'output/model_data.json').read_text());P=D['parameters'].copy()
P.update(revision='Q17 — closed walls and one flexible conduit',status='Comparative machining study; NOT a fabrication release',body_floor_mm=5,body_wall_mm=5,cover_thickness_mm=3,body_bottom_radius_mm=2,cover_outer_radius_mm=.5,bridge_outer_radius_mm=1)
P['spring_eye_plane_offsets_mm']=[8.0,27.5]
P['rear_root_haunch_reach_mm']=6.0
P['rear_root_width_mm']=21.0
P['rear_web_back_reinforcement_mm']=3.0
P['front_web_back_reinforcement_mm']=2.0
P['rear_foot_width_mm']=48.0
P['rear_root_haunch_spread_each_side_mm']=6.0
P['front_root_haunch_reach_mm']=3.0
P['front_root_haunch_spread_each_side_mm']=3.0
# These are hole centres,not eye centres. Loaded hook seats are solved from them.
u=(-5/math.hypot(5,57),-57/math.hypot(5,57));seat=5.5
P['spring_fixed_xy_mm']=[-22.0,-45-u[1]*seat-.35]
P['spring_moving_xy_mm']=[-29.0,-107.5]
P['spring_sku']='MISUMI AUS10-50'
P['spring_anchor_datum']='Hole centres;AUS catalog L is overall length including hook wire'
P['spring_hole_diameter_mm']=4.5
P['spring_lug_thickness_mm']=2.0
P['spring_seat_profile_radius_mm']=3.4
P['spring_seat_edge_radius_mm']=.2
P['spring_loop_inside_diameter_mm']=7.6
P['spring_wire_diameter_mm']=1.2
P['spring_outer_diameter_mm']=10.0
P['spring_free_overall_length_mm']=50.0
P['spring_max_deflection_mm']=24.8
P['spring_max_force_N']=30.99
P['spring_rate_N_per_mm']=.98
P['spring_initial_tension_N']=5.49
P['spring_max_working_length_mm']=74.8
P['spring_hook_opening_accept_min_mm']=2.30
P['spring_loop_alignment_accept_deg']=10

P['jaw_bolt_z_mm']=-36.0
P.pop('spring_anchor_y_range_mm',None)
P['spring_anchor_adjustment']='Direct4.5mm holes;stock coplanar-hook spring selected by reference rate and drawing'
P['body_rear_z_mm']=-163.5
P['body_length_mm']=192.5
P['motor_forward_shift_mm']=2.15
P['hinge_stations_z_mm']=[-151.5,-54]
P['hinge_support_spacing_mm']=97.5
P['shaft_length_mm']=60
P['integral_bearing_centres_z_mm']=[-36.7,-24.7]
P['bearing_model']='goBILDA1614-0016-0006'
P['stock_bearing_post_centres_z_mm']=[-29.7]
P['stock_bearing_centres_z_mm']=[-35.2,-24.2]
P['pivot_clearance_bore_mm']=9.2
P['pivot_pin_sku']='90833A121'
P['pivot_shim_nominal_mm']=.5
P['bearing_floor_pad_height_mm']=3
P['pivot_shoulder_length_mm']=10
P['wheel_overhang_mm']=24.2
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
P['gland_center_xy_mm']=[0,-100]
P['conduit_sku']='HellermannTyton HG13-S-M16 166-21001'
P['conduit_port_hole_mm']=16.5
P['conduit_local_wall_mm']=3
P['sidewall_relief']='Internal blind pockets only;2mm outer skin retained'
P['controller_location']='Shaded plastic wall control station'
P['gland_sku']='HG13-S-M16'
P['gland_thread_length_mm']=11
P['shaft_material']='17-4PH H1025, certified wrought stock'
P['shaft_journal_diameter_mm']=5.985
P['rear_bearing_inner_float_mm']=.15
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
P['keeper_bolt_length_mm']=20.0
P['front_capture_note']='User-selected lower-gap attachment to the vertical gear-tube C-yoke,plusone rearpipeclamp. Capturesone lowerleg only;30mm stripwidth user-confirmed. Other contact dimensionsphoto-estimated;physicalfitrequireschecking.'
P['clear_tube_mount_zone_estimate_z_mm']=[-195,-140]
P['rear_bare_tube_photo_reading_mm']=80.0
P['site_structure_source']='User7408/7410/7411/7412:vertical C-yoke,roughly60mm mouth,20mm tail-to-swivel gap,80mm cap-side baretube;readingsnot metrology. AbsoluteZstations remain provisional.'
P['clamp_sku']='Walraven CR3379028'
P['clamp_boss_radius_mm']=25.4
P['clamp_boss_radius_assumed_mm']=25.4
P.pop('integral_bearing_centres_z_mm',None)
P['preload_note']='Stock spring reference curve;conditional five-lbf and gravity/stop cases are calculated in output/load_path_checks.json.'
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
 if n.startswith(('Bearing_post_','Internal_pivot_pin_','Internal_moving_bush_','Internal_fixed_bush_','Internal_shaft_spacer_','Internal_M5_')) or n=='Shaft_collar_front':removed.append(n);continue
 if n.startswith('Direct_pipe_liner_') or n=='Direct_pipe_clamp_-40':continue
 if n.startswith('Extension_anchor_') or n.startswith('Extension_spring_') or n in ('Shaft_collar_rear','Front_inner_race_spacer'):continue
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
 if n=='Stock_6mm_D_shaft':sku='Q04_axle';note='Specified 17-4PH H1025 axle,60mm long; full-round5.985+/-0.002mm journals,forward5.45+/-0.025mm D-flat and R2 runout. See Q16_INTERFACE_CONTROL.md;150N static calculation is not a fatigue proof.'
 if n.startswith('Direct_pipe_clamp_'):sku='Walraven CR3379028';note='Current BISMAT Flash25-28mm,3/8-16 connection;58.42mm width,43.18mm height,20mm band,h25.4mm. Catalog outer envelope and simplified boss/latch; no detailed latch/tool geometry claimed.'
 if n=='Motor_clamp_88':note='Q5 motor clamp at Z=-85.85; feet seat on integral 10 mm pedestals. M4x20 gives 6 mm nominal engagement.'
 if n=='Flexible_6_to_6_coupler':note='Q5 25 mm coupling; rear axial stop via 2 mm spacer. Rear4mm spacer meets coupling;0.15mm cold gap is before the rear INNER ring. Front2mm spacer meets Nub and front inner ring. Rear inner journal remains unbonded for thermal slip.'
 if n=='Bearing_post_24':note='Q4 front bearing post rotated180 degrees about vertical axis. Protruding inner race now faces front collar directly; deletes separate front spacer.'
 if n.startswith('Direct_pipe_clamp_'):n='Direct_pipe_clamp_'+str(z)
 add(n,sh,o.Role,o.SpringMoving,q['color'],sku,note)
A.closeDocument(src.Name)
def cyl(r,h,p,u=(0,0,1)):return Part.makeCylinder(r,h,V(*p),V(*u))
# The existing stock2mm spacer is reused at the rear bearing.
for name,z,length in [('Rear_inner_race_spacer',-41.85,4),('Front_inner_race_spacer',-21.7,2)]:
 add(name,cyl(4,length,(0,CY,z)).cut(cyl(3.05,length,(0,CY,z))),sku='1521-0008-0040' if length==4 else '1521-0008-0020',note='Stock inner-ring spacer;rear4mm/front2mm. Rear spacer ends0.15mm before rear inner ring;front touches Nub and front inner ring. Rear journal remains unbonded to float axially. See Q17_INTERFACE_CONTROL.md.')
# One purchased body carries both bearings coaxially;stock clamp bolts to floor.
vendor=R/'research/q16/vendor'
sh=Part.read(str(vendor/'1614-0016-0006.step'))
# Manufacturer CAD has shaft axisY;centre and end-face datums are measured in source.
sh.translate(V(50.2893139644,-16.8940129996,-15.0586302366))
sh.rotate(V(),V(1,0,0),90);sh.translate(V(0,CY,-29.7))
add('Stock_bearing_cartridge',sh,color=(.66,.69,.70),sku='1614-0016-0006',note='Stock dual-bearing6mm block,nominal32ODx16wide. Two supplier-installed bearings;11mm centre spacing. No machined enclosure bearing fits. Source CAD nominal only;no manufacturer hot/load capacity published.')
sh=Part.read(str(vendor/'1400-0032-0032.step'))
sh.translate(V(9.2051697511,-9.5557683588,.9516585366));sh.translate(V(0,CY,-29.7))
add('Stock_bearing_floor_clamp',sh,color=(.72,.75,.76),sku='1400-0032-0032',note='Stock32mm clamp;24mm axis height,32mm M4 foot pattern. Feet seat on3mm floor pads. Clamp adjustment holds the supplier32mm dual-bearing cartridge;no custom bearing-seat bore.')
# Reverse insertion: head on moving-ear side, shoulder seats in threaded fixed boss.
for ident,z in [(-166,-151.5),(-54,-54)]:
 shoulder_end=z+.475;headseat=shoulder_end+10
 sh=cyl(4,10,(18,-54,shoulder_end)).fuse(cyl(6.5,3.5,(18,-54,headseat))).fuse(cyl(3,11,(18,-54,shoulder_end-11)))
 add('Internal_pivot_pin_'+str(ident),sh,'adapter',False,sku='90833A121',note='Stock8x10mm low-head alloy shoulder screw,M6x11 thread,13x3.5mm head.9.2mm plain clearance pivots;no press bush or matched register. Selected stock shims set0.5-0.8mm axial freedom;inspect corrosion and wear.')
for ident,z in [(-166,-151.5),(-54,-54)]:
 add('Pivot_end_shim_'+str(ident),cyl(5.5,.5,(18,-54,z+9.975)).cut(cyl(4,.5,(18,-54,z+9.975))),'follower',True,sku='2807-0811-0500',note='Stock8IDx11ODx0.5mm stainless shim;nominal stack only. Select0.25/0.5/1mm purchased shims to establish0.5-0.8mm cold endplay with screw seated. No fine machining.')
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
outer=rounded(-38,-163.5,71,192.5,12);inner=rounded(-33,-155.5,61,176.5,12)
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
# Q17: local INTERNAL bracket sweep pockets. The cut stops2mm short of the
# outer right face;the opposite wall is untouched. Neither wall has an open slot.
slots=[]
for z in (-151.5,-54):
 slot=rounded(z-6,-82,10,70,4).extrude(V(0,0,16.5));slot.Placement=A.Placement(V(31,0,0),side_rot)
 # Intersect with the2mm inset silhouette,including the rounded rear corner.
 slot=slot.common(xzface(rounded(-36,-161.5,67,188.5,10),F-6).extrude(V(0,100,0)))
 body=body.cut(slot);slots.append(slot)
# Integrated motor and bearing pedestals. Their top datums match the stock mounts.
for z,h in [(-85.85,10)]:
 for x in (-16,16):
  boss=cyl(5,h+1,(x,F-1,z),(0,1,0));body=body.fuse(boss)
  body=body.cut(cyl(2.4,40,(x,F-9,z),(0,1,0)))
  cb=1 if z==-85.85 else 0
  if cb:body=body.cut(cyl(4,cb,(x,F-5,z),(0,1,0)))
# Low floor pads and clearance slots accept stock bearing posts.
# Slots provide planar adjustment;stock shim stock corrects unequal foot height.
for z in P['stock_bearing_post_centres_z_mm']:
 for x in (-16,16):
  pad=xzface(rounded(x-4.5,z-4.5,9,9,2),F-1).extrude(V(0,4,0));body=body.fuse(pad)
  hole=xzface(rounded(x-2.5,z-2.5,5,5,2.5),F-10).extrude(V(0,20,0));body=body.cut(hole)
  body=body.cut(cyl(4,1,(x,F-5,z),(0,1,0)))
# Compact side-wall supports replace the two full-width internal uprights.
helpers=ast.parse((OLD/'cad/build_fabrication.py').read_text())
exec(compile(ast.Module(body=[n for n in helpers.body if isinstance(n,ast.FunctionDef) and n.name=='arcslot'],type_ignores=[]),'<arcslot>','exec'))
STOP=S+V(4,-17,0)
for z in (-145.5,-48):
 # The short right-wall ear carries the existing pivot and release-stop slot.
 # It ends at y=-84, well above the floor; its load reaches the floor via the wall.
 sh=poly([(8,-84),(28,-84),(28,F+72),(23,F+76),(13,F+76),(8,F+72)]).extrude(V(0,0,T))
 sh=sh.makeFillet(2,[e for e in sh.Edges if e.BoundBox.ZLength>T-.001]);sh.translate(V(0,0,z))
 sh=sh.cut(cyl(4.6,9,(18,-54,z-1)))
 arc=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4)+math.radians(2),6.5).extrude(V(0,0,9));arc.translate(V(0,0,z-1));sh=sh.cut(arc)
 body=body.fuse(sh)
 # Right-wall pivot root radii retained;spring loads now go directly to short holed floor plates.
 rad=12;xx=16;yy=-58;ybase=-84
 for front in (False,True):
  facez=z+T if front else z;zz=facez if front else facez-rad
  fil=Part.makeBox(rad,yy-ybase,rad,V(xx,ybase,zz))
  fil=fil.cut(cyl(rad,yy-ybase+2,(xx,ybase-1,facez+rad if front else facez-rad),(0,1,0)))
  body=body.fuse(fil)
# One short plate per spring end. The spring hooks pass through the holes;
# no cross-pin,washer,nut or second cheek. Contour the2mm bearing lip;no added parts.
def spring_lug(x,y,z,yroot,fixed):
 from spring_geometry import seat_bore,LIP_T,EDGE_R
 tip=y-4.5 if fixed else y+4.5
 lo,hi=sorted((tip,yroot))
 sh=rounded(x-6,lo,12,hi-lo,1.5).extrude(V(0,0,LIP_T));sh.translate(V(0,0,z-LIP_T/2))
 # Thick root joins the saddle/floor directly. A shallow curved bore follows
 # the hook's inner bend, with clearance, instead of two flat sharp rims.
 stop=y+3.2 if fixed else y-3.2
 a,b=sorted((stop,yroot))
 root=rounded(x-6,a,12,b-a,1).extrude(V(0,0,3));root.translate(V(0,0,z-1.5))
 sh=sh.cut(seat_bore(x,y,z)).removeSplitter()
 edges=[e for e in sh.Edges if e.BoundBox.ZLength<1e-5 and abs(abs(e.CenterOfMass.z-z)-LIP_T/2)<1e-5]
 sh=sh.makeFillet(EDGE_R,edges)
 return sh.fuse(root).removeSplitter()
for z,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
 E=z+off;x,y=P['spring_moving_xy_mm']
 body=body.fuse(spring_lug(x,y,E,F-1,False))
# Re-cut the moving joint reliefs through the new root radii, preserving the
# original3.175mm bearing/stop web. Fillets must not fill a functional opening.
for slot in slots:body=body.cut(slot)
for z in (-145.5,-48):
 body=body.cut(cyl(4.6,T+26,(18,-54,z-13)))
 for zz in (z-13,z+T):
  body=body.cut(cyl(8,13,(18,-54,zz)))
  clearance=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4),10).extrude(V(0,0,13));clearance.translate(V(0,0,zz));body=body.cut(clearance)
 arc=arcslot(18,-54,math.hypot(4,17),math.atan2(-17,4)-math.radians(8),math.atan2(-17,4)+math.radians(2),6.5).extrude(V(0,0,T));arc.translate(V(0,0,z));body=body.cut(arc)
# Simple R2 cutter relief clears the fixed rear clamp head throughout release.
# It removes the upper inner corner only; the full pivot land remains below it.
headclear=rounded(-5,-48,17,30,2).extrude(V(0,0,20));headclear.translate(V(0,0,-155));body=body.cut(headclear)
# Clear the relocated motor while preserving the outer wall load path.
body=body.cut(cyl(20,83,(0,CY+7,-151)))
for z in (-151.5,-54):body=body.cut(cyl(8,12,(18,-54,z-8)))
# Q17: one smooth16.5mm through hole. Internal30mm counterbore leaves a3mm
# panel land for the stock M16nut;there are no gland threads in the enclosure.
entry=(0,-100);rear=-163.5
body=body.cut(cyl(8.25,20,(*entry,rear-1)))
body=body.cut(cyl(15,5.1,(*entry,rear+3)))
# Purchased fitting37mm overall,26mm exterior body,11mm thread.
# Seal is shown at its uncompressed1.5mm thickness. Real latches/hex details
# are simplified;these are supplier envelope dimensions,not custom parts.
fitting=cyl(12,26,(*entry,rear-27.5)).fuse(cyl(8,11,(*entry,rear-1.5)))
fitting=fitting.cut(cyl(5.5,37.2,(*entry,rear-27.6)))
add('Conduit_entry_fitting',fitting,color=(.12,.12,.12),sku='166-21001',note='StockHG13-S-M16:24ODx37overall,11thread,11bore;M16x1.5. No inherent wire strain relief;anchor bundle to motor clamp with heat-rated ties.')
seal=cyl(12,1.5,(*entry,rear-1.5)).cut(cyl(7.75,1.7,(*entry,rear-1.6)))
add('Conduit_entry_seal',seal,color=(.16,.16,.16),sku='166-50501',note='StockAWS-M16,24ODx15.5IDx1.5nominal. No whole-enclosure ingress rating claimed.')
points=[(entry[0]+(20/math.sqrt(3))*math.cos(math.radians(60*i)),entry[1]+(20/math.sqrt(3))*math.sin(math.radians(60*i))) for i in range(6)]
nut=poly(points).extrude(V(0,0,3.5));nut.translate(V(0,0,rear+3));nut=nut.cut(cyl(8,3.7,(*entry,rear+2.9)))
add('Conduit_entry_locknut',nut,color=(.55,.57,.58),sku='166-50126',note='StockALSS-M16:20AF,23corner envelope,3.5thick.30mm pocket accepts socket;3mm nominal thread projects past nut before allowance for thread breaks. Replace unspecified included nut with this defined SKU.')
# Front machining/service access; bore both bearing seats from one direction.
# Locally 2mm panel land accepts a stock 1-inch plug. 31mm inner recess clears fingers.
body=body.cut(cyl(12.7,12,(0,CY,20)))
body=body.cut(cyl(15.5,7,(0,CY,20)))
plug=cyl(12.65,11,(0,CY,18)).fuse(cyl(15.3,2.5,(0,CY,29)))
add('Access_hole_plug',plug,color=(.12,.12,.12),sku='Heyco 2713 DP1000',note='Conservative 13.5 mm deep envelope around catalog 11.5 mm overall plug: 25.4mm hole,30.6mm head;2mm wall. Snap fingers and dome simplified. No ingress rating claimed.')
body=body.cut(cyl(8,22,(18,-54,-171.5))) # rear pivot-head withdrawal notch
# Rear anchor now points forward; no rear-wall spring-pin clearance hole is needed.
# Four cover screws into substantial integral rim bosses, not captured edge nuts.
cover_xy=[(-33,-118.5),(28,-118.5),(-27,22),(22,22)] # x,z stations
thread_specs=[] # Q17 cable entry is a clearance hole and stock nut,not a housing tap.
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
# Wheel mouth and local pivot/spring openings. The old continuous bridge
# channel is closed;short front-pivot and rear screw-withdrawal reliefs remain.
cutouts=[(-28,-17,56,34,6),(-33,-156.5,64,33,3),(-33,-60,64,32,3),(12,-165.5,12,16,3),(12.5,-65,11,11,3),(10,-128,16,14,3)]
for x,z,w,l,rad in cutouts:cover=cover.cut(xzface(rounded(x,z,w,l,rad),-135).extrude(V(0,120,0)))
for x,z in cover_xy:
 yy=top(z);cover=cover.cut(cyl(2.4,12,(x,yy-2,z),(0,1,0)))
 # ISO10642 stainless head maximum8.96mm;9.1mm90degree countersink.
 cover=cover.cut(Part.makeCone(2.4,4.55,2.15,V(x,yy+.85,z),V(0,1,0)))
for z in (-151.5,-54):cover=cover.cut(cyl(8,12,(18,-54,z-8)))
cover=cover.cut(xzface(rounded(-32,-32.5,18,12,3),-135).extrude(V(0,120,0)))
cover=cover.removeSplitter()
# Q14: design the local supports directly; do not trim pieces from an old bridge.
# One simple transverse web carries each existing pivot, spring and stop.
def local_web(z,rear=False):
 pts=([(0,-30.45),(21,-30.45),(29,-43),(29,-77),(15,-77),(11,-63.175),(0,-50)] if rear else
      [(0,-36),(29,-36),(29,-77),(15,-77),(11,-63.175),(0,-50)])
 back=3.0 if rear else 2.0
 sh=poly(pts).extrude(V(0,0,T+back))
 sh=sh.makeFillet(2,[e for e in sh.Edges if e.BoundBox.ZLength>T+back-.001]);sh.translate(V(0,0,z-back))
 for x,y,rad in [(22,-71,2.25)]:sh=sh.cut(cyl(rad,T+back+2,(x,y,z-back-1)))
 # Original stop-head seating plane remainsZ=z,inside a simple rear relief.
 sh=sh.cut(cyl(5.5,back+.1,(22,-71,z-back-.1)))
 stop=z+.475
 sh=sh.fuse(cyl(6.5,10.7,(18,-54,z-7.525)))
 sh=sh.cut(cyl(4.6,3.175-.475+.1,(18,-54,stop))).cut(cyl(3,8.2,(18,-54,stop-8.1)))
 thread_specs.append(dict(part='Q06_rear_drop' if rear else 'Q03_front_drop',x=18,y=-54,z=stop,axis=[0,0,-1],thread='M6x1',thread_depth_mm=8,modeled_depth_mm=8.2,note='Through M6thread in8mm boss below open9.2mm shoulder relief.11mm threaded tip projects behind boss;check service sweep. No matched register.'))
 if rear:
  sh=sh.cut(cyl(22,T+back+1,(0,CY+7,z-back-.5)))
  # Preserve the complete stop-screw/sleeve bearing seat beside the motor relief.
  sh=sh.fuse(cyl(4.5,T,(22,-71,z)).cut(cyl(2.25,T,(22,-71,z))))
 return sh.removeSplitter()
def root_haunch(z,yroot,width,reach,spread,back):
 # Smooth constant-radius root transitions on both faces of the thin pivot web.
 # At the foot they are tangent to its underside;at the toe tangent to the web.
 # Keep a small overlap in the foot for a robust Boolean union.
 added=[]
 for side in (-1,1):
  facez=z-back if side<0 else z+T
  centerz=facez+side*spread
  lowz=facez-spread if side<0 else facez
  block=Part.makeBox(width,reach+.1,spread,V(0,yroot-reach,lowz))
  curve=Part.makeCircle(reach,V(),V(1,0,0)) if abs(reach-spread)<1e-8 else Part.Ellipse(V(0,reach,0),V(0,0,spread),V()).toShape()
  tool=Part.Face(Part.Wire([curve])).extrude(V(width+2,0,0))
  tool.translate(V(-1,yroot-reach,centerz))
  added.append(block.cut(tool))
 return added[0].fuse(added[1]).removeSplitter()
cz=P['front_capture_z_mm'];bx=P['keeper_bolt_x_mm'];jz=P['jaw_bolt_z_mm']
# Load comes from BELOW the old lower leg. The plain upper plate only closes the jaw.
front_drop=xzface(rounded(-28,cz-11,56,22,2),-36).extrude(V(0,6,0))
# Short flat stem under the yoke, without upper posts, wraps or pockets.
front_drop=front_drop.fuse(xzface(rounded(-12,-61.525,37,23,2),-36).extrude(V(0,6,0)))
front_drop=front_drop.fuse(local_web(-54)).fuse(root_haunch(-54,-36,25,3,3,2)).removeSplitter()
for x in (-bx,bx):front_drop=front_drop.cut(cyl(2.4,8,(x,-37,jz),(0,1,0)))
keeper=xzface(rounded(-28,cz-11,56,22,2),-26).extrude(V(0,4,0))
for x in (-bx,bx):keeper=keeper.cut(cyl(2.4,6,(x,-27,jz),(0,1,0)))
# Rear uses a reinforced web and local rounded foot;all original fastener seats remain.
rear_z=P['clamp_centres_z_mm'][0]
rear_drop=xzface(rounded(-27,-166.5,48,29,3),-30.45).extrude(V(0,4.55,0)).fuse(local_web(-151.5,True)).fuse(root_haunch(-151.5,-30.45,21,6,6,3))
rear_drop=rear_drop.cut(cyl(6,40,(0,-65,rear_z),(0,1,0)))
rear_drop=rear_drop.cut(cyl(12.25,34.55,(0,-65,rear_z),(0,1,0))).removeSplitter()
# Direct holed lips grow from the front saddle and rear stock-clamp foot.
x,y=P['spring_fixed_xy_mm']
front_drop=front_drop.fuse(spring_lug(x,y,-26.5,-35,True)).removeSplitter()
rear_drop=rear_drop.fuse(spring_lug(x,y,-143.5,-29.45,True)).removeSplitter()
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
 add(n,sh,role,moving,(.72,.75,.76) if n!='Machined_cover' else (.80,.81,.79),sku,'Q17 internal clearance pockets,oneconduit,stockbearingfloor mounts and9.2mm pivots;R6/R3roots and spring seats retained. See Q17_INTERFACE_CONTROL.md.')
 quote=sh.copy()
 stations=() # Q16 clearance holes are supplied at final nominal9.2mm;no reaming
 assert quote.isValid() and len(quote.Solids)==1,(sku,'pilot union')
 quote.exportStep(str(R/'machining'/f'{sku}.step'));sh.exportStep(str(R/'machining'/f'{sku}_finished_reference.step'))
 b=quote.BoundBox
 manifest.append(dict(id=sku,quantity=1,material='6061-T6',quote_step=sku+'.step',finished_reference=sku+'_finished_reference.step',dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=quote.Volume,mass_g=quote.Volume*.0027,secondary_operation='Finish two pivot pilots to 8H7 and coaxial bearing seats to 19H7; seat separation and alignment per MANUFACTURING.md' if stations else ('M6x1 through pivot taps and9.2mm clearance reliefs;no matched registers' if sku in ('Q03_front_drop','Q06_rear_drop') else ('Flatcut56x22x4mm upper jaw,R2corners,two4.8holes44apart;M4 nuts outside old strip;inspect local gap' if sku=='Q05_keeper' else ('Final9.2mm plain pivots and5.0mm bearing-floor mounting holes;no precision bearing seats or reaming' if sku=='Q01_body' else 'Verify cover flatness and fit'))),status='STUDY / supplier review required'))
 for_profile=sku in ('Q01_body','Q03_front_drop','Q06_rear_drop')
 if for_profile:manifest[-1]['secondary_operation']+=';spring lips2.00+/-0.05,minimum bore4.50+/-0.05,R3.4+/-0.1 axial profile,R0.2+/-0.05 rims;two-face access per Q17_INTERFACE_CONTROL.md'
axle=next(q['base'] for q in items if q['name']=='Stock_6mm_D_shaft')
axle.exportStep(str(R/'machining/Q04_axle.step'));axle.exportStep(str(R/'machining/Q04_axle_finished_reference.step'))
b=axle.BoundBox;manifest.append(dict(id='Q04_axle',quantity=1,material='17-4PH H1025 wrought;certified',quote_step='Q04_axle.step',finished_reference='Q04_axle_finished_reference.step',dimensions_mm=[b.XLength,b.YLength,b.ZLength],volume_mm3=axle.Volume,mass_g=axle.Volume*.0078,secondary_operation='Finish diameter5.985+/-0.002mm,flat5.45+/-0.025mm,R2runout;seeQ17_INTERFACE_CONTROL.md',status='Dimensioned prototype;material certificate and inspection required'))
for x in (-bx,bx):
 bolt=cyl(2,20,(x,-36,jz),(0,1,0)).fuse(cyl(3.5,4,(x,-40,jz),(0,1,0)))
 add('Front_capture_M4_'+str(int(x)),bolt,'adapter',False,sku='2800-0004-0020',note='Same stock M4x20 SKU as motor;6mm lowerjaw+4mm oldstrip+4mm upperjaw+3.2mm nut leaves2.8mm nominal tip projection. No tapped aluminum clip threads.')
 points=[(x+7/math.sqrt(3)*math.cos(math.radians(60*i)),jz+7/math.sqrt(3)*math.sin(math.radians(60*i))) for i in range(6)]
 nut=xzface(poly(points),-22).extrude(V(0,3.2,0)).cut(cyl(2,3.4,(x,-22.1,jz),(0,1,0)))
 add('Front_capture_nut_'+str(int(x)),nut,'adapter',False,color=(.55,.57,.58),sku='90592A090',note='StockM4hexnut7AFx3.2 seats on plain upperplate;outside30mm oldstrip. Tighten only after opposing jaw faces seat.')
# Stock stainless springs hook directly through the four integral plate holes.
sys.path.insert(0,str(R/'cad'))
from spring_geometry import spring_shape
for ident,z,off in zip((-166,-54),P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
 E=z+off
 add('Extension_spring_'+str(ident),spring_shape((*P['spring_fixed_xy_mm'],E),(*P['spring_moving_xy_mm'],E)),'spring',False,(.53,.55,.54),sku=P['spring_sku'],note='MISUMI AUS10-50,304stainless,180deg coplanar hooks. Direct4.5mm plate holes;referencePi5.49N/k0.98Nmm. Hook shape follows catalog dimensional envelope;verify free assembly without reforming tempered hooks.')
# Every changed fastener has a modeled head and a recorded grip stack.
for z,h,L in [(-85.85,10,20),(-29.7,3,12)]:
 for x in (-16,16):
  floor_grip=4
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
