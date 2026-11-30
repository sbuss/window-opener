"""Purchased-component fit study. Original vendor STEP files stay unmodified.
Run with FreeCAD Python. Site dimensions/loads remain a separate field verification.
"""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
ROOT=Path(__file__).resolve().parent.parent; PROJECT=ROOT.parents[1]; V=A.Vector
sys.path.insert(0,str(PROJECT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point,alignment_error
F=json.loads((ROOT/'cad/field_measurements.json').read_text())
P=json.loads((PROJECT/'revisions/rev-f-direct/cad/parameters.json').read_text())
for legacy in ['mount_clamp_z_min', 'mount_clamp_length', 'mount_saddle_bottom_y', 'clamp_z_min', 'clamp_length', 'hinge_pin_z_min', 'hinge_pin_length', 'spring_anchor_z', 'spring_fixed_x', 'spring_fixed_y', 'spring_moving_x', 'spring_moving_y_offset', 'spring_force_assumed_N']:P.pop(legacy,None)
P['source_notes']['pulley_od']='User circumference 395 mm measured 1-2 mm inside outer lip; assuming radial depth gives OD 127.73-129.73 mm. Midpoint modeled.'
P.update(revision='I — stock load-path revision',tube_od=F['housing_circumference']/math.pi,pulley_width=F['pulley_overall_width'],pulley_od=F['circumference_at_tape_path']/math.pi+3)
P['status']='Stock load-path revision: wider hinge supports, thicker catalog blocks, one motor clamp. Pipe-clamp boss/thread dimensions and physical grip remain unverified. Spring/load screening is conditional; not a rated installation.'
TOP=-P['tube_od']/2; FLOOR=TOP-93.5; CY=FLOOR+27; S=V(54,FLOOR+21.5,0)
P.update(roller_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y)
items=[];doc=A.newDocument('TransomLoadRevI')
metal=(.68,.72,.74);dark=(.18,.21,.22);old=(.57,.59,.55);bronze=(.67,.53,.32)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)):return Part.makeCylinder(r,h,V(x,y,z),axis)
def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())
def ring(ro,ri,h,x,y,z,axis=V(0,0,1)):return cyl(ro,h,x,y,z,axis).cut(cyl(ri,h,x,y,z,axis))
def hexnut(x,y,z):
 r=7/math.sqrt(3);pts=[V(x,y+r*math.cos(i*math.pi/3),z+r*math.sin(i*math.pi/3)) for i in range(6)];pts.append(pts[0])
 return Part.Face(Part.makePolygon(pts)).extrude(V(5.2,0,0)).cut(cyl(2,5.2,x,y,z,V(1,0,0)))
def add(name,s,group='follower',color=metal,note='',sku='',spring=False):
 assert s.isValid() and s.Volume>0,name
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=s
 for k,v in [('Role',group),('DesignNote',note),('CatalogSKU',sku)]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=spring
 items.append(dict(name=name,base=s,group=group,color=color,note=note,sku=sku,opacity=1,spring_moving=spring,ob=ob));return s
def vendor(pattern,origin,rot=None,dest=(0,0,0)):
 paths=list((ROOT/'cad/vendor').glob(pattern))+list((PROJECT/'revisions/rev-h-clamp/cad/vendor').glob(pattern))+list((PROJECT/'revisions/rev-g-catalog/cad/vendor').glob(pattern));s=Part.read(str(paths[0]));rot=rot or A.Rotation()
 s.Placement=A.Placement(V(*dest)-rot.multVec(V(*origin)),rot).multiply(s.Placement);return s
def mv(name,s,**kw):return add(name,s,spring=True,**kw)
# Vendor channel: width X, length Y, web plane Z=0..2.5, sides to Z=-45.5.
q=A.Rotation(V(1,0,0),90)
lowrot=A.Rotation(V(0,1,0),V(0,0,1),V(1,0,0),'ZXY')
moving=vendor('1121-0007*',(-21.5,0,-21.5),lowrot,(0,FLOOR,-160))
mv('Stock_motor_channel',moving,sku='1121-0007-0192',note='Unmodified 192 mm low-side channel. Motor clamps and roller bearings bolt to existing 32 mm transverse hole pairs.')
# Thick catalog mounting blocks attach directly to the channel side.
hr=A.Rotation(V(0,1,0),V(0,0,1),V(1,0,0),'ZXY')
plates={}
pr=A.Rotation(V(1,1,0),180)
for z in (-104,-40):
 plate=vendor('1222-0001-0001*',(0,0,0),pr,(24,FLOOR+21.5,z))
 plates[z]=plate
 mv('Hinge_support_plate_'+str(-z),plate,sku='1222-0001-0001',note='Original supplier 40 x 40 x 6 mm mounting block. Replaces 2.5 mm grid plate. Existing center-column holes carry pivot mount; lower flanking holes attach to channel.')
# A pair of purchased 3/8-inch clamping mounts holds a common shaft on the moving tray.
# Native vendor X -> -Y, Y -> X, Z -> Z: feet use vertical 32 mm grid rows.
qr=A.Rotation(V(0,0,1),-90)
pivot_mounts={}
for z in (-104,-40):
 pm=vendor('1400-0032-0375*',(-22.960413922191947,20.22085737454659,3.9761310762029165),qr,(S.x,S.y,z))
 pivot_mounts[z]=pm
 mv('Stock_pivot_mount_'+str(-z),pm,sku='1400-0032-0375',note='Original vendor geometry. 3/8 bore, 24 mm foot-to-axis, M4 feet at 32 mm. Mounts to existing top/bottom rows of the 40 mm plate.')
# 3 mm bearing risers clear the 25.4 mm roller radius above the channel web.
# Motor risers = 7 mm shaft eccentricity + 3 mm roller clearance = 10 mm.
for z in (-88,):
 mc=vendor('1400-0032-0037*',(-1.949700,21.2887,-13.60182),dest=(0,CY+7,z))
 mc.rotate(V(0,CY+7,z),V(0,0,1),180)
 mv('Motor_clamp_'+str(-z),mc,sku='1400-0032-0037',note='One 37 mm gearbox clamp on two stock 10 mm spacers. Roller loads go to separate bearings; the motor clamp carries motor torque and motor weight. Grip requires physical verification.')
 for x in (-16,16):mv('Spacer_'+str(-z)+'_'+str(x).replace('-','m'),ring(3,2,10,x,FLOOR,z,V(0,1,0)),sku='1502-0006-0100')
motor=cyl(18.5,26.5,0,CY+7,-104.5).fuse(cyl(17.5,33,0,CY+7,-137.5)).fuse(cyl(17,14,0,CY+7,-151.5))
motor=motor.fuse(ring(6,3,2,0,CY,-78))
mv('GM37_motor_envelope',motor,color=dark,sku='37SG-3530-270K-EN 12V',note='Supplier dimensions and 7 mm eccentric shaft; simplified motor/encoder/wire envelope, not vendor STEP. Encoder region conservatively 14 mm.')
ms=cyl(3,21.5,0,CY,-78).cut(box(-4,CY+2.5,-66,8,2,10))
mv('GM37_output_shaft',ms,color=metal,sku='included with motor')
# Matched six-millimetre transmission, wheel between two purchased bearing posts.
shaftrot=A.Rotation(V(1,0,0),90)
shaft=vendor('2101-0006-0100*',(0,0,0),shaftrot,(0,CY,-55))
shaft.rotate(V(0,CY,-55),V(0,0,1),45)
mv('Stock_6mm_D_shaft',shaft,sku='2101-0006-0100',note='100 mm stock length, uncut. D profile is compatible with round bearing bores and the matching D-bore Nub.')
cp=vendor('4002*',(-19.5633,.473669,1.5092),shaftrot,(0,CY,-69))
mv('Flexible_6_to_6_coupler',cp,sku='4002-0006-0006',note='25 mm long; nominal motor engagement 12.5 mm, roller-shaft engagement 11 mm, 1.5 mm shaft-end gap.')
br=A.Rotation(V(1,0,0),90)
for z in (-24,24):
 bp=vendor('1602-0032-0006*',(-34.7118,4.107694,8.77622),br,(0,CY,z))
 mv('Bearing_post_'+str(z).replace('-','m'),bp,sku='1602-0032-0006',note='Catalog bore 6 mm; centre 24 mm above mounting face; two M4 feet at 32 mm pitch.')
 for x in (-16,16):mv('Bearing_riser_'+str(z).replace('-','m')+'_'+str(x).replace('-','m'),ring(3,2,3,x,FLOOR,z,V(0,1,0)),sku='1502-0006-0030')
# Bearing inner rings are asymmetric in the vendor assembly: bearing spans centre-3.5 to centre+1.5.
for name,z,flip in [('rear',-27.5,False),('front',27.5,True)]:
 r=A.Rotation(V(1,0,0),-90 if flip else 90)
 collar=vendor('2910-0919*',(-31.0565,4.47958,16.7268),r,(0,CY,z))
 mv('Shaft_collar_'+name,collar,sku='2910-0919-0006',note='Factory 0.5 mm bearing standoff; set against inner ring without axial preload.')
mv('Front_inner_race_spacer',ring(4,3,2,0,CY,25.5),sku='1521-0008-0020',note='2 mm stock spacer clears the bearing-post retaining shoulder. Collar bears only on the inner ring.')
wheel=vendor('am-3156*',(1.75,-1.75,-12.7),dest=(0,CY,0))
for i,s in enumerate(wheel.Solids):mv('Stealth_'+('hub' if i==0 else 'tire'),s,color=(.09,.10,.10) if i else (.13,.15,.16),sku='am-3156_blk',note='50.8 mm diameter, 25.4 mm width; 60A black tread. Stock Nub mounting pattern.')
nr=A.Rotation(V(0,0,1),45)
nub=vendor('am-4308*',(-47.1738,26.545,8.8587),nr,(0,CY,-12.7))
for i,s in enumerate(nub.Solids):mv('HD_Nub_'+str(i),s,sku='am-4308',note='6 mm D bore; 8 mm pilot; four 6-32 holes on 16 mm bolt circle. Rotate 45 degrees to match wheel holes.')
for i in range(4):
 a=i*math.pi/2;x=8*math.cos(a);y=CY+8*math.sin(a)
 mv('Wheel_6_32_screw_'+str(i),cyl(1.7526,31.75,x,y,-19.05).fuse(cyl(3,3.5,x,y,12.7)),sku='6-32 x 1-1/4 inch',note='Nominal screw envelope. 25.4 mm wheel + 6.35 mm Nub engagement; thread mesh is excluded from interference checks.')
# Imported site retains both user-identified pivot axes; tube/pulley dimensions are replaced.
src=A.openDocument(str(PROJECT/'revisions/rev-c-site/cad/transom_site_rev_c.FCStd'))
meta=json.loads((PROJECT/'revisions/rev-c-site/output/model_mesh.json').read_text())
for m in meta:
 if m['group'] in ('structure','roof','glazing'):
  s=src.getObject(m['name']).Shape.copy()
  if m['name'].startswith('Carrier_flange'):s=s.cut(cyl(4.3,7,s.BoundBox.XMin-2,0,-115,V(1,0,0)))
  add(m['name'],s,m['group'],m['color'],note='Retained site topology. Dimensions remain photo estimates. '+m['note'])
A.closeDocument(src.Name);A.setActiveDocument(doc.Name)
R=P['pulley_od']/2;w=P['pulley_width'];gap=sum(F['pulley_groove_opening_range'])/2;lip=(w-gap)/2
pulley=cyl(R-11.5,w,0,0,-w/2).fuse(cyl(R,lip,0,0,-w/2)).fuse(cyl(R,lip,0,0,w/2-lip)).cut(cyl(6.35,w,0,0,-w/2))
add('Existing_pulley',pulley,'housing',old,note='128.73 mm outer diameter midpoint inferred from tape 1–2 mm below lip. Flat rims are a clearance envelope; the real rounded groove profile/runout is not known.')
add('Operator_tube',ring(P['tube_od']/2,7,197,0,0,-210),'housing',old,note='OD 86/pi from measured circumference; bore/wall thickness schematic.')
add('Tube_cap',cyl(P['tube_od']/2+.8,6,0,0,-216),'housing',bronze)
for sign,side in [(-1,'left'),(1,'right')]:
 add('Housing_trunnion_boss_'+side,cyl(9,12,sign*14,0,-115,V(sign,0,0)).cut(cyl(4.1,12,sign*14,0,-115,V(sign,0,0))),'housing',old,note='User-identified swivel; position and dimensions estimated.')
 add('Fixed_trunnion_stub_'+side,cyl(4,60,sign*18,0,-115,V(sign,0,0)),'pivot',old)
add('Cross_shaft',cyl(8,420,-210,26,140,V(1,0,0)),'output',dark)
# Select engagement by actual centre distance; this retains Z-parallel shaft axes.
def swingpoint(p,angle):return S+A.Rotation(V(0,0,1),angle).multVec(V(*p)-S)
def centre_dist(angle):return swingpoint((0,CY,0),angle).Length
target=(P['pulley_od']+50.8)/2-.35
lo,hi=0.,40.
for _ in range(60):
 mid=(lo+hi)/2
 if centre_dist(mid)<target:lo=mid
 else:hi=mid
ENG=(lo+hi)/2;P['engagement_angle_deg']=ENG
P['roller_base_center_y_mm']=CY;P['tire_nominal_compression_mm']=.35
# Moving spring anchor uses a factory side hole; fixed eye has its own pipe clamp.
FA=V(-46,-56,-62);MA=V(-29,FLOOR+5.5,-72)
def spring_shape(a,b):
 v=b-a;span=v.Length;u=v/span;v1=V(1,0,0);v2=u.cross(v1).normalize();v1=v2.cross(u).normalize();pts=[]
 for i in range(121):
  f=i/120;t=f*math.pi*24;pts.append(a+u*(6+f*(span-12))+(v1*math.cos(t)+v2*math.sin(t))*3.4)
 return Part.makeCompound([rod(tuple(pts[i]),tuple(pts[i+1]),.6) for i in range(120)]+[Part.makeTorus(2.7,.6,a,V(0,0,1)),Part.makeTorus(2.7,.6,b,V(1,0,0))])
add('Extension_spring',spring_shape(FA+V(0,0,7.2),swingpoint(tuple(MA),ENG)),'spring',bronze,sku='2915-0001-0002',note='48–80 mm eye spacing, 8 mm OD spring candidate. Deformed coil is a layout envelope; force at extension needs measurement, not a zero-initial-tension assumption.')
# Hole and fastener maps are explicit and checked against imported channel geometry.
interfaces=[]
def fastener(name,base,direction,length,owner,channel,tip_note,major=2):
 b=V(*base);u=V(*direction);s=cyl(major,length,*b,axis=u).fuse(cyl(3.5,4,*(b-u*4),axis=u))
 add(name,s,'follower' if owner else 'adapter',metal,tip_note,sku='M4 x '+str(length),spring=owner)
 probe=cyl(1.75,2.3,*(b+u*.1),axis=u);ov=probe.common(channel).Volume
 interfaces.append(dict(name=name,channel_hole_overlap_mm3=ov))
for z in (-88,):
 for x in (-16,16):fastener('Motor_M4_'+str(-z)+'_'+str(x).replace('-','m'),(x,FLOOR-2.5,z),(0,1,0),18,True,moving,'2.5 mm channel + 10 mm spacer + 5.5 mm clamp engagement; verify no bottoming.')
for z in (-24,24):
 for x in (-16,16):fastener('Bearing_M4_'+str(z).replace('-','m')+'_'+str(x).replace('-','m'),(x,FLOOR-2.5,z),(0,1,0),12,True,moving,'2.5 mm channel + 3 mm spacer + 6.5 mm bearing-post thread engagement.')
for z0 in (-104,-40):
 for z in (z0-8,z0+8):
  fastener('Plate_M4_'+str(-z),(21.5,FLOOR+5.5,z),(1,0,0),16,True,moving,'Stock M4 x 16 through 2.5 mm channel and 6 mm block, washer and locknut.')
  mv('Plate_washer_'+str(-z),ring(4,2.15,1,30,FLOOR+5.5,z,V(1,0,0)),sku='2801-0004-0008')
  mv('Plate_nut_'+str(-z),hexnut(31,FLOOR+5.5,z),sku='2812-0004-0007')
 zp=z0
 for upper in (False,True):
  y=S.y+(16 if upper else -16);x=24 if upper else 21.5
  fastener('Pivot_mount_M4_'+str(-zp)+'_'+str(upper),(x,y,zp),(1,0,0),12 if upper else 16,True,plates[z0] if upper else moving,'Stock M4 bolt through grid plate into clamping-mount foot; lower bolt also crosses channel wall.')
# Captured spring eyes on stock M4 screws through existing side-wall holes.
for name,a,owner,channel in [('Moving',MA,True,moving)]:
 fastener(name+'_spring_M4_anchor',(-21.5,a.y,a.z),(-1,0,0),16,owner,channel,'M4 x 16: channel, spacer, two washers and nylon-insert nut capture spring eye.')
 for suffix,shape in [('spacer',ring(3,2,3,-24,a.y,a.z,V(-1,0,0))),('inner_washer',ring(4,2.15,1,-27,a.y,a.z,V(-1,0,0))),('outer_washer',ring(4,2.15,1,-30.2,a.y,a.z,V(-1,0,0))),('nut',ring(4.05,2,5.2,-31.2,a.y,a.z,V(-1,0,0)))]:
  add(name+'_anchor_'+suffix,shape,'follower' if owner else 'adapter',sku='1502-0006-0030' if suffix=='spacer' else 'M4 stock hardware',spring=owner)
# Three independently adjustable split pipe rings. This is not vendor CAD.
# 454005 is specified for 1.024-1.102 inch OD; 27.375 mm lies within it.
# Body, lug, welded nut and thread-depth dimensions are explicit packaging assumptions.
clamp_r=P['tube_od']/2
clamp_centres=[]
def pipe_clamp(z,radial):
 u=V(radial.x,radial.y,0).normalize();v=V(-u.y,u.x,0)
 # Liner and band; the small split is omitted from this conservative outline.
 liner=ring(clamp_r+2.5,clamp_r,20,0,0,z-10)
 band=ring(clamp_r+4,clamp_r+2.5,20,0,0,z-10)
 bossbase=V(0,0,z)+u*19;boss=ring(7,4.7625,16,*bossbase,axis=u)
 # Closure envelopes clocked away from the threaded mounting nut.
 extra=[]
 for sign in (-1,1):
  c=V(0,0,z)+v*(sign*24)
  extra.append(cyl(6,20,c.x,c.y,z-10))
 body=Part.makeCompound([band,boss]+extra)
 add('Pipe_clamp_'+str(abs(round(z,2))).replace('.','p'),body,'adapter',color=(.74,.48,.19),sku='nVent CADDY 454005 candidate',note='Catalog OD range and 3/8 mounting nut verified. 20 mm width, 35 mm boss face radius and closure shapes are unverified clearance envelopes. Suspension rating is not torsional grip capacity.')
 add('Pipe_liner_'+str(abs(round(z,2))).replace('.','p'),liner,'adapter',color=(.12,.13,.13),sku='included EPDM liner')
 # Stock jam nut locks each eye orientation against the assumed mounting boss.
 # Nut position does not shorten rod insertion: it occupies exposed male thread.
 rr=14.2875/math.sqrt(3);pts=[V(rr*math.cos(i*math.pi/3),rr*math.sin(i*math.pi/3),0) for i in range(6)];pts.append(pts[0])
 jam=Part.Face(Part.makePolygon(pts)).extrude(V(0,0,5.55625)).cut(cyl(4.7625,5.55625))
 jam.Placement=A.Placement(V(0,0,z)+u*35,A.Rotation(V(0,0,1),u))
 add('Eye_jam_nut_'+str(abs(round(z,2))).replace('.','p'),jam,'adapter',sku='McMaster 94846A031',note='Stock 3/8-16 zinc-plated steel jam nut, 9/16 inch across flats x 7/32 inch high. Catalog envelope; clamp boss face and accessible thread remain unverified. No threadlocker-only retention assumed.')
 clamp_centres.append(z)
 return 35

def rod_eye(name,centre,centre_to_end,thickness,outer,sku):
 u=V(centre.x,centre.y,0).normalize();end=centre-u*centre_to_end
 head=ring(outer/2,4.7625,thickness,centre.x,centre.y,centre.z-thickness/2)
 stem=rod(tuple(end),tuple(centre-u*(outer/2-2)),4.7625)
 shape=head.fuse(stem)
 add(name,shape,'adapter',color=(.74,.48,.19),sku=sku,note='Catalog 3/8-16 rod-end bolt envelope; actual head/shank transition and tolerances not supplied as CAD. Thread engagement depends on unverified clamp boss depth.')
 return end

for z in (-104,-40):
 t=11.1125;zc=z+4+.6+t/2;c=V(S.x,S.y,zc)
 pipe_clamp(zc,c)
 rod_eye('Threaded_pivot_eye_'+str(-z),c,76.2,t,19.05,'McMaster 6066K14 candidate')
# One common stock-length pin avoids colliding bolt tails and aligns both eyes.
mv('Common_pivot_shaft',cyl(4.7625,101.6,S.x,S.y,-112),sku='ServoCity 634208',note='Catalog 3/8-inch round shaft, uncut 4-inch length. Both clamp mounts grip it. Front eye is axially located; rear eye may float. Running-fit tolerances in rod-end eyes require confirmation.')
for label,z in [('front',-23.7)]:
 pc=vendor('2910-0001-0375*',(-47.61231924851472,21.765922858198973,5.595241749973866),dest=(S.x,S.y,z))
 mv('Pivot_retaining_collar_'+label,pc,sku='2910-0001-0375',note='Original vendor STEP including clamping screw; 23 mm OD, 10 mm axial envelope. Front collar and front clamping mount axially locate the front eye with 0.6 mm side clearance. Rear eye floats axially; two clamping mounts grip the shaft. No redundant rear collar.')
pipe_clamp(FA.z,FA)
rod_eye('Fixed_spring_eye',FA,50.8,9.525,20.6375,'McMaster 2434K556 candidate')
# M4 spring-anchor pin passes through the larger eye with fender washers.
# It is only an anchor, not a precision pivot; washers retain the undersized pin.
add('Fixed_spring_M4_anchor',cyl(2,25,FA.x,FA.y,FA.z-6).fuse(cyl(3.5,4,FA.x,FA.y,FA.z-10)),'adapter',sku='M4 x 25 candidate')
for dz in (-5.8,4.8,8.4):add('Fixed_spring_fender_'+str(dz).replace('-','m'),ring(6,2.15,1,FA.x,FA.y,FA.z+dz),'adapter',sku='McMaster 91116A130',note='Stock M4 washer, 4.3 mm ID x 12 mm OD, nominal 1 mm thickness (catalog 0.9–1.1 mm). Catalog-size replacement for the earlier unspecified 16 mm OD washer. Anchor capture and tightening remain physical checks.')
add('Fixed_spring_locknut',ring(4.05,2,5.2,FA.x,FA.y,FA.z+9.4),'adapter',sku='M4 locknut candidate')
P['clamp_centres_z_mm']=clamp_centres
P['hinge_support_spacing_mm']=64
P['spring_fixed_eye_mm']=list(FA+V(0,0,7.2))
P['spring_moving_eye_base_mm']=list(MA)
P['hinge_block_thickness_mm']=6
P['motor_clamp_count']=1
P['clamp_boss_radius_assumed_mm']=35
P['pivot_eye_thread_engagement_assumed_mm']=35+76.2-math.hypot(S.x,S.y)
P['spring_eye_thread_engagement_assumed_mm']=35+50.8-math.hypot(FA.x,FA.y)
perimeter=None
def posed(theta,release=0):
 pose=solve(P,theta);axis=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);bp=A.Placement(axis-rot.multVec(axis),rot);out={}
 for q in items:
  s=q['base'].copy()
  if q['spring_moving']:s.rotate(S,V(0,0,1),ENG+release)
  if q['group'] in ('housing','adapter','follower','spring'):s.Placement=bp.multiply(s.Placement)
  out[q['name']]=s
 b,c=pose['B'],pose['C']
 for x in (-16,16):out['Crank_'+str(x).replace('-','m')]=rod((x,c[1],c[2]),(x,b[1],b[2]),8)
 out['Crank_pin']=cyl(5,40,-20,b[1],b[2],V(1,0,0))
 out['Straight_screw']=rod(body_point(P,pose,(0,0,w/2)),b,6.35)
 return pose,out
pose,sh=posed(P['nominal_crank_angle_deg'])
for name in ('Crank_m16','Crank_16','Crank_pin','Straight_screw'):add(name,sh[name],'dynamic',old,note='Solved straight screw/crank geometry; endpoint poses are assumed.')
pose,sh=posed(P['nominal_crank_angle_deg'])
groups={}
for q in items:
 g=groups.get(q['group'])
 if g is None:g=doc.addObject('App::DocumentObjectGroup','Group_'+q['group']);groups[q['group']]=g
 g.addObject(q['ob']);q['ob'].Shape=sh[q['name']]
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color'];q['ob'].ViewObject.Visibility=q['group']!='glazing'
doc.recompute();doc.saveAs(str(ROOT/'cad/transom_load_rev_i.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(ROOT/'cad/transom_load_rev_i.step'))
def mesh(s):
 m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(ROOT/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(ROOT/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
report={'status':P['status'],'engagement_deg':ENG,'clamp_boss_radius_assumed_mm':35,'interface_checks':interfaces,'collisions':[],'rim_overhang_mm':(25.4-w)/2,'native_shape_count':len(items)}
local=[q for q in items if q['group'] in ('housing','follower','adapter') and not any(t in q['name'] for t in ('_M4_','_screw_','trunnion'))]
for i,q in enumerate(local):
 for e in local[i+1:]:
  # Allow intrinsic fit pairs; threads and intended old tyre overlap are not rigid collisions.
  pair=q['name']+' '+e['name']
  if ('GM37_motor' in pair and 'Motor_clamp' in pair) or ('GM37_output_shaft' in pair and 'coupler' in pair) or ('HD_Nub' in pair and ('Stealth_hub' in pair or 'Stock_6mm' in pair)) or ('Stock_6mm' in pair and any(t in pair for t in ('Bearing_post','collar','coupler'))) or (q['name'].startswith('Hinge') and e['name'].startswith('Hinge')) or (q['name'].startswith('HD_Nub') and e['name'].startswith('HD_Nub')):continue
  if not sh[q['name']].BoundBox.intersect(sh[e['name']].BoundBox):continue
  try:
   common=sh[q['name']].common(sh[e['name']]);ov=0 if common.isNull() else common.Volume
  except Exception as exc:
   report.setdefault('boolean_failures',[]).append(dict(a=q['name'],b=e['name'],error=str(exc)));continue
  if ov>.1:report['collisions'].append(dict(a=q['name'],b=e['name'],volume=round(ov,3)))
report['spring_span_mm']=(swingpoint(tuple(MA),ENG)-(FA+V(0,0,7.2))).Length
report['spring_release_span_mm']=(swingpoint(tuple(MA),ENG+8)-(FA+V(0,0,7.2))).Length
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
