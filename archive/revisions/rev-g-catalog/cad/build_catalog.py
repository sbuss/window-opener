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
P.update(revision='G — catalog fit study',tube_od=F['housing_circumference']/math.pi,pulley_width=F['pulley_overall_width'],pulley_od=F['circumference_at_tape_path']/math.pi+3)
P['status']='Catalog mounting candidate. Band grip, spring preload, old rim profile, endpoint poses and loads require physical verification.'
TOP=-P['tube_od']/2; FLOOR=TOP-93.5; CY=FLOOR+27; S=V(29.9,TOP-48,0)
P.update(roller_center_y_mm=CY,hinge_x=S.x,hinge_y=S.y)
items=[];doc=A.newDocument('TransomCatalogRevG')
metal=(.68,.72,.74);dark=(.18,.21,.22);old=(.57,.59,.55);bronze=(.67,.53,.32)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)):return Part.makeCylinder(r,h,V(x,y,z),axis)
def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())
def ring(ro,ri,h,x,y,z,axis=V(0,0,1)):return cyl(ro,h,x,y,z,axis).cut(cyl(ri,h,x,y,z,axis))
def add(name,s,group='follower',color=metal,note='',sku='',spring=False):
 assert s.isValid() and s.Volume>0,name
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=s
 for k,v in [('Role',group),('DesignNote',note),('CatalogSKU',sku)]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=spring
 items.append(dict(name=name,base=s,group=group,color=color,note=note,sku=sku,opacity=1,spring_moving=spring,ob=ob));return s
def vendor(pattern,origin,rot=None,dest=(0,0,0)):
 s=Part.read(str(next((ROOT/'cad/vendor').glob(pattern))));rot=rot or A.Rotation()
 s.Placement=A.Placement(V(*dest)-rot.multVec(V(*origin)),rot).multiply(s.Placement);return s
def mv(name,s,**kw):return add(name,s,spring=True,**kw)
# Vendor channel: width X, length Y, web plane Z=0..2.5, sides to Z=-45.5.
q=A.Rotation(V(1,0,0),90)
fixed_rot=A.Rotation(V(1,0,0),-90)
fixed=vendor('1120-0003*',(0,0,2.5),fixed_rot,(0,TOP,-16))
lowrot=A.Rotation(V(0,1,0),V(0,0,1),V(1,0,0),'ZXY')
moving=vendor('1121-0007*',(-21.5,0,-21.5),lowrot,(0,FLOOR,-160))
add('Stock_fixed_channel',fixed,'adapter',sku='1120-0003-0096',note='Unmodified 96 mm channel, open downward. Two removable band clamps wrap the housing and the channel.')
mv('Stock_motor_channel',moving,sku='1121-0007-0192',note='Unmodified 192 mm low-side channel. Motor clamps and roller bearings bolt to existing 32 mm transverse hole pairs.')
# Hinge mounting planes sit 0.1 mm outboard of their pin axis; stock spacers clear the channel.
hr=A.Rotation(V(0,1,0),V(0,0,1),V(1,0,0),'ZXY')
plates={}
pr=A.Rotation(V(1,1,0),180)
for z in (-88,-40):
 plate=vendor('1116-0040-0040*',(16,0,16),pr,(24,FLOOR+21.5,z))
 plates[z]=plate
 mv('Hinge_support_plate_'+str(-z),plate,sku='1116-0040-0040',note='Stock 40 mm square grid plate. Bottom row bolts to low channel; upper row supports hinge.')
 hs=vendor('2902*',(-33.93618842589376,11.30919192536339,11.820043050229394),hr,(S.x,S.y,z))
 for i,so in enumerate(hs.Solids):
  # Original negative-X leaf points down after rotation and follows carriage.
  add('Hinge_'+str(-z)+'_'+str(i),so,'follower' if i==0 else 'adapter',sku='2902-0005-0038',spring=i==0,note='Factory tapped M4 leaves and 2 mm pin. No hinge load rating inferred from CAD.')
# 3 mm bearing risers clear the 25.4 mm roller radius above the channel web.
# Motor risers = 7 mm shaft eccentricity + 3 mm roller clearance = 10 mm.
for z in (-96,-88):
 mc=vendor('1400-0032-0037*',(-1.949700,21.2887,-13.60182),dest=(0,CY+7,z))
 mc.rotate(V(0,CY+7,z),V(0,0,1),180)
 mv('Motor_clamp_'+str(-z),mc,sku='1400-0032-0037',note='37 mm gearbox clamp, supported on four purchased 10 mm spacers across two clamps.')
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
 collar=vendor('2910*',(-31.0565,4.47958,16.7268),r,(0,CY,z))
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
# Spring anchor factory side holes; all-stainless band routing remains a mounting proposal.
FA=V(-29,TOP-40,-72);MA=V(-29,FLOOR+5.5,-72)
def spring_shape(a,b):
 v=b-a;span=v.Length;u=v/span;v1=V(1,0,0);v2=u.cross(v1).normalize();v1=v2.cross(u).normalize();pts=[]
 for i in range(121):
  f=i/120;t=f*math.pi*24;pts.append(a+u*(6+f*(span-12))+(v1*math.cos(t)+v2*math.sin(t))*3.4)
 return Part.makeCompound([rod(tuple(pts[i]),tuple(pts[i+1]),.6) for i in range(120)]+[Part.makeTorus(2.7,.6,a,V(1,0,0)),Part.makeTorus(2.7,.6,b,V(1,0,0))])
add('Extension_spring',spring_shape(FA,swingpoint(tuple(MA),ENG)),'spring',bronze,sku='2915-0001-0002',note='48–80 mm eye spacing, 8 mm OD spring candidate. Deformed coil is a layout envelope; force at extension needs measurement, not a zero-initial-tension assumption.')
# Hole and fastener maps are explicit and checked against imported channel geometry.
interfaces=[]
def fastener(name,base,direction,length,owner,channel,tip_note,major=2):
 b=V(*base);u=V(*direction);s=cyl(major,length,*b,axis=u).fuse(cyl(3.5,4,*(b-u*4),axis=u))
 add(name,s,'follower' if owner else 'adapter',metal,tip_note,sku='M4 x '+str(length),spring=owner)
 probe=cyl(1.75,2.3,*(b+u*.1),axis=u);ov=probe.common(channel).Volume
 interfaces.append(dict(name=name,channel_hole_overlap_mm3=ov))
for z in (-96,-88):
 for x in (-16,16):fastener('Motor_M4_'+str(-z)+'_'+str(x).replace('-','m'),(x,FLOOR-2.5,z),(0,1,0),18,True,moving,'2.5 mm channel + 10 mm spacer + 5.5 mm clamp engagement; verify no bottoming.')
for z in (-24,24):
 for x in (-16,16):fastener('Bearing_M4_'+str(z).replace('-','m')+'_'+str(x).replace('-','m'),(x,FLOOR-2.5,z),(0,1,0),12,True,moving,'2.5 mm channel + 3 mm spacer + 6.5 mm bearing-post thread engagement.')
for z0 in (-88,-40):
 for z in (z0-8,z0+8):
  zm=z0+(-16 if z<z0 else 16) if z0==-88 else z
  fastener('Fixed_hinge_M4_'+str(-z),(21.5,TOP-40,z),(1,0,0),12,False,fixed,'2.5 mm channel + 6 mm spacer + 3.5 mm tapped hinge engagement.')
  fastener('Moving_hinge_M4_'+str(-zm),(24,FLOOR+37.5,zm),(1,0,0),9,True,plates[z0],'2.5 mm grid plate + 3 mm spacer + 0.5 mm shim + 3 mm tapped hinge engagement.')
  add('Fixed_hinge_spacer_'+str(-z),ring(3,2,6,24,TOP-40,z,V(1,0,0)),'adapter',sku='1502-0006-0060')
  mv('Moving_hinge_spacer_'+str(-zm),ring(3,2,3,26.5,FLOOR+37.5,zm,V(1,0,0)),sku='1502-0006-0030')
  mv('Moving_hinge_shim_'+str(-zm),ring(3.5,2,.5,29.5,FLOOR+37.5,zm,V(1,0,0)),sku='2807-0407-0500')
  fastener('Plate_M4_'+str(-zm),(21.5,FLOOR+5.5,zm),(1,0,0),12,True,moving,'2.5 mm channel + 2.5 mm plate + washer + nylon-insert nut.')
  mv('Plate_washer_'+str(-zm),ring(4,2.15,1,26.5,FLOOR+5.5,zm,V(1,0,0)),sku='2801-0004-0008')
  mv('Plate_nut_'+str(-zm),ring(4.05,2,5.2,27.5,FLOOR+5.5,zm,V(1,0,0)),sku='2812-0004-0007',note='Nut clearance envelope; purchased hex nut.')
# Captured spring eyes on stock M4 screws through existing side-wall holes.
for name,a,owner,channel in [('Fixed',FA,False,fixed),('Moving',MA,True,moving)]:
 fastener(name+'_spring_M4_anchor',(-21.5,a.y,a.z),(-1,0,0),16,owner,channel,'M4 x 16: channel, spacer, two washers and nylon-insert nut capture spring eye.')
 for suffix,shape in [('spacer',ring(3,2,3,-24,a.y,a.z,V(-1,0,0))),('inner_washer',ring(4,2.15,1,-27,a.y,a.z,V(-1,0,0))),('outer_washer',ring(4,2.15,1,-30.2,a.y,a.z,V(-1,0,0))),('nut',ring(4.05,2,5.2,-31.2,a.y,a.z,V(-1,0,0)))]:
  add(name+'_anchor_'+suffix,shape,'follower' if owner else 'adapter',sku='1502-0006-0030' if suffix=='spacer' else 'M4 stock hardware',spring=owner)
# Model bands following a convex wrap. They are not custom fabricated metal: standard worm bands are opened, threaded around, and tightened.
r=P['tube_od']/2+.02;corners=[(-24.02,TOP-48.02),(24.02,TOP-48.02)]
right=V(24.02,TOP,0);d=math.hypot(right.x,right.y);theta=math.atan2(right.y,right.x)+math.acos(r/d)
pts=list(corners)+[(right.x,right.y)]
for i in range(101):
 a=theta+(math.pi-2*theta)*i/100;pts.append((r*math.cos(a),r*math.sin(a)))
pts.append((-right.x,right.y))
perimeter=sum(math.dist(pts[i],pts[(i+1)%len(pts)]) for i in range(len(pts)))
for z in (-60,-22.4):
 bands=[]
 for i in range(len(pts)):
  a,b=V(*pts[i],z-6.35),V(*pts[(i+1)%len(pts)],z-6.35);u=(b-a).normalize();n=V(u.y,-u.x,0)*.5
  face=Part.Face(Part.makePolygon([a,b,b+n,a+n,a]));bands.append(face.extrude(V(0,0,12.7)))
 bands.append(box(-33.4,TOP-37,z-7,9,20,14))
 add('Worm_band_clamp_'+str(-z),Part.makeCompound(bands),'adapter',metal,sku='Ideal-Tridon 6744-6 / TRI-67-6-HG-44',note='Perimeter-fit routing envelope; screw housing approximate. Clamp grip, band bending at channel edges and housing condition require physical proof. No clamp load rating inferred.')
P['band_wrap_perimeter_mm']=perimeter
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
doc.recompute();doc.saveAs(str(ROOT/'cad/transom_catalog_rev_g.FCStd'))
Part.export([q['ob'] for q in items if q['group']!='glazing'],str(ROOT/'cad/transom_catalog_rev_g.step'))
def mesh(s):
 m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.5,AngularDeflection=.35,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','color','note','sku','opacity','spring_moving')}|mesh(q['base']) for q in items if q['group']!='dynamic']
(ROOT/'output/model_data.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
(ROOT/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
report={'status':P['status'],'engagement_deg':ENG,'band_perimeter_mm':perimeter,'interface_checks':interfaces,'collisions':[],'rim_overhang_mm':(25.4-w)/2,'native_shape_count':len(items)}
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
report['spring_span_mm']=(swingpoint(tuple(MA),ENG)-FA).Length
report['spring_release_span_mm']=(swingpoint(tuple(MA),ENG+8)-FA).Length
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
