"""Direct-drive mount, executed with build_motion.py helpers.
Housing collar is fixed relative to the swiveling housing; carriage swings about Z.
"""
def poly(points,z,t):return Part.Face(Part.makePolygon([V(x,y,z) for x,y in points+[points[0]]])).extrude(V(0,0,t))
def moving(name,shape,note='',color=metal,export=False):return add(name,shape,'follower',color,note,export=export,spring=True)
hx=P['hinge_x'];z0=P['clamp_z_min'];length=P['clamp_length']
# Wide split collar, four bolts spread over two axial stations. Old tube suitability unverified.
base=ring(22,P['tube_od']/2,length,0,0,z0)
for x in (-34,18):base=base.fuse(box(x,-8,z0,16,16,length))
for x in (-26,26):
 for z in (-78,-50):base=base.cut(cyl(2.25,24,x,-12,z,V(0,1,0)))
for side,y,h in [('upper',.2,30),('lower',-30,29.8)]:
 s=base.common(box(-40,y,z0-1,80,h,length+2))
 if side=='lower':
  # Paired broad triangular webs: no long slender right-angle straps.
  for z in (-88,-44):
   web=poly([(18,-8),(34,-8),(hx+8,cy),(hx-8,cy)],z,6).fuse(cyl(8,6,hx,cy,z)).cut(cyl(3.1,8,hx,cy,z-1))
   # Anchor each web to the clamp's right lower lug over its full thickness.
   web=web.fuse(box(18,-8,z,16,7.8,6))
   s=s.fuse(web)
  # Left ear accommodates a threaded spring eye / small adjustment screw.
  s=s.fuse(box(-32,-17,-60,12,9,12)).cut(cyl(2.25,16,-26,-19,-54,V(0,1,0)))
 s=s.removeSplitter()
 add('Housing_collar_'+side,s,'adapter',metal,'Single 44 mm wide split housing clamp. Four M4 screws. Lower jaw carries paired triangular hinge webs and spring anchor. Integrated shapes are fabrication concepts, not a rated clamp or weld detail.',export=True)
for x in (-26,26):
 for z in (-78,-50):add('Collar_M4_'+str(x).replace('-','m')+'_'+str(abs(z)),cyl(2,28,x,-14,z,V(0,1,0)),'adapter',brass,'M4 clamp bolt envelope; length, heads, thread engagement and clamp preload require final detail.')
add('Carriage_hinge_pin',cyl(3,P['hinge_pin_length'],hx,cy,P['hinge_pin_z_min']),'adapter',brass,'6 mm shoulder/pivot pin in double shear. Retained ends and bushing stack still to detail; axis parallel to pulley shaft.')
add('Carriage_hinge_axis',cyl(.7,72,hx,cy,-100),'axes',(.85,.52,.17),'S — spring carriage hinge; distinct from existing housing swivel A.')

# Motor face doubles as the swing leaf. Two short channel sides carry the roller backplate.
face=ring(22.5,6.5,2,0,cy,-62)
for i in range(6):
 a=i*math.pi/3;face=face.cut(cyl(1.7,4,15.5*math.cos(a),cy+15.5*math.sin(a),-63))
leaf=box(15,cy-10,-62,hx-15,20,2).fuse(cyl(8,2,hx,cy,-62)).fuse(ring(6,3.1,34,hx,cy,-80))
face=face.fuse(leaf).cut(cyl(3.1,36,hx,cy,-81))
# Re-cut the motor mounting holes after adding the leaf.
for i in range(6):
 a=i*math.pi/3;face=face.cut(cyl(1.7,4,15.5*math.cos(a),cy+15.5*math.sin(a),-63))
# 37 mm long side wall + return flange: a short metal channel, in-plane under radial load.
face=face.fuse(box(23,cy-10,-60,2,20,37)).fuse(box(23,cy-10,-23,14,20,2))
for yy in (cy-5,cy+5):face=face.cut(cyl(2.25,44,30,yy,-63))
# Extension spring eye is part of the moving face, clear of the shaft/coupling.
face=face.fuse(cyl(4,2,-16,cy+15,-62)).cut(cyl(2.25,4,-16,cy+15,-63))
moving('Motor_swing_carriage',face.removeSplitter(),'Metal motor face, hinge barrel and short channel connecting directly to the roller cheek. Nominal 2 mm face/channel; developed bends or bolted fabrication, bearing fits and pin retention remain to detail.',export=True)
for yy in (cy-5,cy+5):
 moving('Carriage_to_cheek_M4_'+str(round(yy,2)).replace('-','m').replace('.','p'),cyl(2,48,30,yy,-25),'M4 bridge fastener envelope through return flange, both cheeks and the existing spacer.',brass)
# The spring is illustrative. The purchased spring must be selected from measured force/travel.
fa=V(P['spring_fixed_x'],P['spring_fixed_y'],P['spring_anchor_z'])
ma=V(P['spring_moving_x'],cy+P['spring_moving_y_offset'],P['spring_anchor_z'])
add('Fixed_spring_eye',Part.makeTorus(3.2,1.2,fa,V(0,0,1)).fuse(cyl(2,10.8,fa.x,-10,fa.z,V(0,-1,0))),'adapter',brass,'Fixed eye reference. Threaded anchorage/preload adjustment to detail.')
moving('Moving_spring_eye',Part.makeTorus(3.2,1.2,ma,V(0,0,1)).fuse(ring(3.5,2.25,6,ma.x,ma.y,-60)),'Moving eye on carriage. Integral standoff joins the face. Hooks/retention must be selected.',brass)
axis=(ma-fa);span=axis.Length;u=axis/span;v=V(0,0,1);w=u.cross(v)
pts=[]
for i in range(161):
 f=i/160;angle=f*2*math.pi*10
 p=fa+u*(10+f*(span-20))+(v*math.cos(angle)+w*math.sin(angle))*4
 pts.append((p.x,p.y,p.z))
coil=Part.makeCompound([rod(pts[i],pts[i+1],.65) for i in range(len(pts)-1)])
add('Extension_spring_reference',coil,'spring',brass,'Illustrative coil envelope only; NOT a selected spring. Eye spacing is about 48 mm, target tension about 25 N before gravity under assumed geometry. Actual load/rate/hook travel require measurement.')
add('Spring_hook_fixed',rod((fa.x,fa.y,fa.z),(pts[0][0],pts[0][1],pts[0][2]),.65),'spring',brass,'Illustrative spring hook, not exact purchased hardware.')
add('Spring_hook_moving',rod((ma.x,ma.y,ma.z),(pts[-1][0],pts[-1][1],pts[-1][2]),.65),'spring',brass,'Illustrative spring hook, not exact purchased hardware.')
