"""Executed by build_motion.py with its FreeCAD construction helpers.
All new metal profiles are fabrication concepts; pulley teeth are envelopes.
"""
def plate(poly,z,t):
 return Part.Face(Part.makePolygon([V(x,y,z) for x,y in poly+[poly[0]]])).extrude(V(0,0,t))
def capsule(a,b,r,z,t):
 dx,dy=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dy);nx,ny=-dy/length*r,dx/length*r
 return cyl(r,t,*a,z).fuse(cyl(r,t,*b,z)).fuse(plate([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)],z,t)).removeSplitter()
def moving(name,s,color=metal,note='',export=False):return add(name,s,'follower',color,note,export=export,spring=True)

# Upper shaft has its own bearings: the motor coupling transmits torque, not belt side load.
for name,s in old_motor_parts.items():
 s.translate(V(mx,my-cy,-P['offset_motor_rear_shift_mm']))
 moving(name,s,dark if name=='GM37_motor' else brass,'Relocated motor/coupling. Same 12 V gearmotor; belt load goes into a separate two-bearing 8 mm jackshaft.')
moving('Roller_shaft_8x89',cyl(4,89,0,cy,-58),metal,'8 mm shaft, nominal 89 mm cut length. Delivered hub and collar lengths set final cut length.')
moving('Input_jackshaft_8x50',cyl(4,50,mx,my,-68),metal,'8 mm shaft. 1.5 mm nominal gap to motor shaft within flexible 6-to-8 coupling. Axial retention remains to detail.')
for label,z in [('back',-55),('front',-27)]:
 moving('Input_608_'+label,ring(11,4,7,mx,my,z),metal,'Additional 608 bearing supports timing-belt radial load; fit and axial retention to be detailed.')

# 20T x 3 mm => 19.099 mm pitch diameter. Stock hub/flange dimensions are placeholders.
rp=P['timing_pulley_teeth']*P['belt_pitch_mm']/(2*math.pi)
for label,x,y in [('input',mx,my),('roller',0,cy)]:
 s=ring(rp-.38,4,10,x,y,-44).fuse(ring(11.5,4,1,x,y,-45)).fuse(ring(11.5,4,1,x,y,-34)).fuse(ring(7,4,5,x,y,-33))
 moving('Timing_pulley_20T_'+label,s,brass,'HTD 3M, 20 teeth, 8 mm bore, two equal pulleys. Smooth tooth-envelope CAD; hub/flange dimensions and shaft locking require supplier drawing. This is not a printable gear.',True)
# Belt back envelope outside pitch line. Tooth engagement is intentionally not tessellated.
belt=capsule((0,cy),(mx,my),rp+1.5,-42,P['belt_width_mm']).cut(capsule((0,cy),(mx,my),rp+.15,-43,P['belt_width_mm']+2))
moving('Timing_belt_150_3M_6',belt,(.16,.22,.21),'150 mm pitch length, 50 teeth, 6 mm width. Equal 20T pulleys imply 45 mm nominal centers. Envelope omits teeth and is not a belt strength approval.')

# A pair of plates and cross spacers carries both shaft systems on the SAME spring arm.
# The upper cassette is a nominal-position layout. Slots/eccentrics for belt tension and
# positive bearing retainers must be developed before this becomes a fabrication release.
for label,z in [('rear',-53),('front',-25)]:
 s=cyl(19,3,mx,my,z).fuse(capsule((mx,my),(29,cy+5),8,z,3)).fuse(capsule((29,cy+5),(29,cy-5),6,z,3)).removeSplitter()
 s=s.cut(cyl(11.01,5,mx,my,z-1))
 for y in (cy-5,cy+5):s=s.cut(cyl(2.25,5,29,y,z-1))
 for dx,dy in [(-14,0),(14,0),(0,14),(0,-14)]:s=s.cut(cyl(1.7,5,mx+dx,my+dy,z-1))
 if label=='rear':
  for dx in (-17,17):s=s.fuse(capsule((mx+dx,my-14),(mx+dx*.7,my-10),4,z,3)).cut(cyl(2.25,5,mx+dx,my-14,z-1))
  s=s.removeSplitter()
 moving('Belt_cradle_plate_'+label,s,metal,'3 mm metal plate, paired and spaced. Input bearing seat and bridge bolts shown. Slots, bearing retention and final fastener stacks pending.',True)
for y in (cy-5,cy+5):
 moving('Belt_cradle_spacer_'+str(round(y,2)).replace('-','m').replace('.','p'),ring(3,2.2,25,29,y,-50),metal,'6 mm OD M4 tubular cross spacer between cradle plates; closes plate separation. Release clearance needs tolerance review.')
 moving('Cradle_cheek_link_'+str(round(y,2)).replace('-','m').replace('.','p'),ring(3.5,2.2,1,29,y,-22),metal,'1 mm nominal spacer between front cassette and existing moving cheek. Recheck delivered stack.')
 moving('Cradle_M4_throughbolt_'+str(round(y,2)).replace('-','m').replace('.','p'),cyl(2,80,29,y,-55),brass,'M4 bridge-bolt shank envelope. Head, washer and locking nut to be selected.')

# Circular motor face and two short ties to the rear bearing plate.
face=ring(22.5,6.5,2,mx,my,-91)
for a in range(6):
 angle=a*math.pi/3;face=face.cut(cyl(1.7,4,mx+15.5*math.cos(angle),my+15.5*math.sin(angle),-92))
for dx in (-17,17):
 face=face.fuse(cyl(4,2,mx+dx,my-14,-91)).cut(cyl(2.25,4,mx+dx,my-14,-92))
 # rear plate needs a matching landing, added as a separate integral lug below
 moving('Motor_tie_'+str(dx).replace('-','m'),ring(3.5,2.2,36,mx+dx,my-14,-89),metal,'Short motor-face tie; M4 through fastener and plate landing. Final thread engagement pending.')
moving('Offset_motor_face',face,metal,'2 mm face plate for existing GM37 bolt circle. Manufacturer screw penetration limits still apply.',True)

# Replace long unsupported bent straps with paired triangular webs and a closed rail.
x=P['adapter_x'];z0=min(P['collar_positions_z']);sq=P['rail_square_mm'];wall=P['rail_wall_mm']
tube=box(x,-75-sq,z0,sq,sq,197).cut(box(x+wall,-75-sq+wall,z0-1,sq-2*wall,sq-2*wall,199))
add('Closed_square_rail',tube,'adapter',metal,'19.05 mm square aluminum tube, nominal 1.57 mm wall, 197 mm long. Everbilt stock candidate. Use crush sleeves at through bolts; holes/joints not fabrication released.',export=True)
for z in P['collar_positions_z']:
 # two 3 mm shear webs separated by 6 mm: load carried in the web plane.
 for side,zz in [('back',z),('front',z+9)]:
  web=plate([(28,-11),(65,-11),(65,-75),(62,-75)],zz,3)
  add('Triangular_web_'+str(abs(int(z)))+'_'+side,web,'adapter',metal,'Paired 3 mm gusset plates replace weak-axis bending in the long bent strap. Fabricated joint layout; fasteners/weld specification not yet released.',export=True)
 landing=box(18,-11,z,47,3,12).cut(cyl(2.25,5,26,-12,z+6,V(0,1,0)))
 add('Clamp_landing_'+str(abs(int(z))),landing,'adapter',metal,'Landing bears against the lower housing-clamp lug; existing conceptual M4 clamp bolt passes through. Clamp engagement and preload need physical review.',export=True)
 add('Rail_web_heel_'+str(abs(int(z))),box(62,-78,z,19.05,3,12),'adapter',metal,'Heel bridges both triangular webs to square rail. Joined flange envelope; bolting/crush sleeves remain to detail.')
# Front flange still reaches the existing spring-spine interface; a return web braces it.
end=box(31,-110,32,x+sq-31,35,3)
for y in (-103,-90):end=end.cut(cyl(3.25,5,44,y,31))
add('Braced_front_flange',end,'adapter',metal,'3 mm transverse plate connects tube rail end to spring spine. Two M6 clearance holes match existing candidate spine.',export=True)
add('Front_rail_return',box(62,-110,12,3,35,20),'adapter',metal,'Vertical return connects rail to the gusset below the spring-arm sweep; fabricated metal joint concept.')
for y in (-110,):
 add('Front_flange_gusset_'+str(abs(y)),Part.Face(Part.makePolygon([V(62,y,12),V(62,y,32),V(32,y,32),V(62,y,12)])).extrude(V(0,3,0)),'adapter',metal,'Triangular return at rail-to-spine flange; concept for metal fabrication.')
for y in (-103,-90):add('Follower_mount_bolt_'+str(abs(y)),cyl(3,14,44,y,25),'adapter',brass,'M6 through-bolt envelope in spine/adapter.')
