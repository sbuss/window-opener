"""Rebuild the editable-source transom concept with FreeCAD's Python runtime.
On this Mac:
/Applications/FreeCAD.app/Contents/Resources/bin/python cad/build_model.py
Also runnable as a FreeCAD macro after adapting __file__/ROOT.
All units mm. Parameters in parameters.json are the source of truth.
Purchased parts are simplified envelopes, not manufacturer production models.
"""
import sys, json, math
from pathlib import Path
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part, MeshPart

ROOT = Path(__file__).resolve().parents[1]
P = json.loads((ROOT/'cad/parameters.json').read_text())
for d in ('cad','stl','drawings','output'): (ROOT/d).mkdir(exist_ok=True)
V = App.Vector
doc = App.newDocument('TransomFrictionDrive')
items, profiles = [], {}
t=P['stock_thickness_mm']; w=P['stock_width_mm']; L=P['arm_length_mm']
R=P['pulley_diameter_mm']/2; pw=P['pulley_width_mm']; rs=P['rim_center_spacing_mm']
# Cross-section reduction under small circumferential stretch approximated by constant volume.
cs=P['oring_section_mm']*math.sqrt(P['oring_id_mm']/P['roller_groove_root_diameter_mm'])
rr=P['roller_groove_root_diameter_mm']/2+cs
cy=-(R+rr-P['tire_compression_mm']); pivot=V(-L,cy,0)
params=doc.addObject('App::FeaturePython','DesignParameters')
for key,val in P.items():
    name=''.join(x.title() for x in key.split('_'))
    if isinstance(val,(int,float)):
        params.addProperty('App::PropertyFloat', name, 'Source parameters'); setattr(params,name,val)
params.addProperty('App::PropertyString','Regenerate','Read me')
params.Regenerate='Edit cad/parameters.json and rerun cad/build_model.py. These properties document this export; they do not drive solids live.'

def box(x,y,z,a,b,c): return Part.makeBox(a,b,c,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)): return Part.makeCylinder(r,h,V(x,y,z),axis)
def ring(ro,ri,h,x=0,y=0,z=0): return cyl(ro,h,x,y,z).cut(cyl(ri,h+2,x,y,z-1))
def rod(a,b,r):
    a,b=V(*a),V(*b); v=b-a
    return Part.makeCylinder(r,v.Length,a,v.normalize())
def slot(x,y,length,diam,z,height):
    span=length-diam
    return cyl(diam/2,height,x,y-span/2,z).fuse(cyl(diam/2,height,x,y+span/2,z)).fuse(box(x-diam/2,y-span/2,z,diam,span,height))
def add(name,shape,color,group='new',note='',explode=(0,0,0)):
    ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=shape
    ob.addProperty('App::PropertyString','FabricationNote');ob.FabricationNote=note
    if App.GuiUp: ob.ViewObject.ShapeColor=color
    items.append(dict(name=name,shape=shape,color=color,group=group,note=note,explode=explode,ob=ob))
    return shape
blue=(0.20,0.48,0.67); metal=(0.69,0.73,0.76); dark=(0.16,0.19,0.22); gold=(0.88,0.58,0.21); red=(0.80,0.24,0.15)

# Existing system: simplified geometry solely for clearance review.
pul=cyl(P['pulley_groove_root_diameter_mm']/2,pw,z=-pw/2)
for z in (-pw/2,pw/2-4): pul=pul.fuse(cyl(R,4,z=z))
pul=pul.cut(cyl(6.6,pw+2,z=-pw/2-1))
add('EXISTING_pulley_reference',pul,(0.50,0.52,0.49),'existing','Photo-derived reference; verify OD, width and rim centers.')
add('EXISTING_screw_reference',cyl(P['reference_screw_diameter_mm']/2,P['reference_exposed_screw_mm'],z=pw/2),(0.42,0.44,0.43),'existing','Thread omitted. Travel is not derived from this model.')
add('EXISTING_housing_reference',ring(16,7,P['reference_housing_length_mm'],z=-pw/2-P['reference_housing_length_mm']),(0.61,0.62,0.57),'existing')

# Sheet profiles: simple saw-and-drill stock with repeatable datum coordinates.
arm=box(-L-15,-w/2,0,L+40,w,t)
holes=[(-L,0,8.2),(0,0,P['bearing_clearance_mm']), (0,-P['bearing_bolt_pitch_mm']/2,5.5),(0,P['bearing_bolt_pitch_mm']/2,5.5),(-L+15,-17,6.5),(-L+15,17,6.5),(-45,0,5.5)]
holes += [(x,y,4.5) for x in (-20,20) for y in (-20,20)]
for x,y,d in holes: arm=arm.cut(cyl(d/2,t+2,x,y,-1))
profiles['arm_cheek']={'shape':arm,'outline':[-L-15,-w/2,L+40,w],'holes':holes,'slots':[],'qty':2,'thickness':t}
for side in (-1,1):
    z=-28 if side<0 else 28-t
    s=arm.copy();s.translate(V(0,cy,z))
    add('Arm_cheek_'+('rear' if side<0 else 'front'),s,blue,note='Cut from 2 inch x 1/8 inch aluminum. Motor standoff holes needed only on front cheek.',explode=(0,0,side*30))

base=box(-w/2,-50,0,w,210,t)
baseholes=[(0,0,8.2),(0,-40,6.5),(0,40,6.5),(0,130,5.5)]
for x,y,d in baseholes: base=base.cut(cyl(d/2,t+2,x,y,-1))
bslots=[(x,y,22,6.5) for x in (-15,15) for y in (100,150)]
for x,y,le,di in bslots: base=base.cut(slot(x,y,le,di,-1,t+2))
profiles['fixed_base']={'shape':base,'outline':[-w/2,-50,w,210],'holes':baseholes,'slots':bslots,'qty':1,'thickness':t}
s=base.copy();s.translate(V(-L,cy,-44));add('Fixed_base_site_fit',s,metal,note='Mounting slots are an adjustable concept interface. Site-fit adapter/clamps required; no building drill template.',explode=(-25,0,-35))
cap=box(-w/2,-50,0,w,100,t)
capholes=[(0,0,8.2),(0,-40,6.5),(0,40,6.5)]
for x,y,d in capholes:cap=cap.cut(cyl(d/2,t+2,x,y,-1))
profiles['pivot_outer_plate']={'shape':cap,'outline':[-w/2,-50,w,100],'holes':capholes,'slots':[],'qty':1,'thickness':t}
s=cap.copy();s.translate(V(-L,cy,40.825));add('Fixed_pivot_outer_plate',s,metal,explode=(0,0,40))
for yy in (-40,40):
    add('Fixed_cradle_spacer_'+str(yy).replace('-','m'),ring(5,3.3,81.65,-L,cy+yy,-40.825),metal,note='Metal tube spacer, 81.65 mm nominal; use M6 through-bolt.')
add('Pivot_M8_bolt_envelope',cyl(4,100,-L,cy,-49),gold,note='M8 partial-thread through-bolt, washers and locknut; smooth shank at both arm holes. Shim for free swing; do not clamp cheeks solid.')
for z,hh in [(-40.825,12.825),(28,12.825),(-24.825,49.65)]:
    add('Pivot_spacer_'+str(z).replace('-','m').replace('.','_'),ring(6,4.15,hh,-L,cy,z),metal)
for yy in (-17,17): add('Arm_cross_spacer_'+str(yy).replace('-','m'),ring(5,3.3,49.65,-L+15,cy+yy,-24.825),metal,note='49.65 mm metal tube; M6 x 70 through-bolt with washers and locknut.')

# KFL08 bearing mounting envelopes, two bolted flanges outside the cheeks.
for side in (-1,1):
    flange=cyl(13,4,0,-11,0).fuse(cyl(13,4,0,11,0)).fuse(box(-13,-11,0,26,22,4))
    body=flange.fuse(cyl(13,12)).cut(cyl(4,14,z=-1))
    for yy in (-P['bearing_bolt_pitch_mm']/2,P['bearing_bolt_pitch_mm']/2): body=body.cut(cyl(2.75,6,0,yy,-1))
    if side<0: body.rotate(V(0,0,0),V(1,0,0),180)
    body.translate(V(0,cy,side*28))
    add('KFL08_'+('rear' if side<0 else 'front')+'_envelope',body,metal,'purchased','8 mm bore / nominal 37 mm bolt centers; confirm ordered variant.',explode=(0,0,side*45))
add('Roller_shaft_8x100',cyl(4,100,0,cy,-43),metal,'purchased','8 mm round shaft, two opposing flats under roller screws. 11 mm engagement at coupling.',explode=(0,0,65))

# One printed item. Two radial M4 screws react against captive hex nuts.
roller=cyl(P['roller_body_diameter_mm']/2,P['roller_width_mm'],z=-15)
for zz in (-rs/2,rs/2):
    roller=roller.cut(ring(26,P['roller_groove_root_diameter_mm']/2,P['roller_groove_width_mm'],z=zz-P['roller_groove_width_mm']/2))
roller=roller.cut(cyl(4.1,32,z=-16))
for side in (-1,1):
    roller=roller.cut(cyl(2.15,26,0,0,0,V(side,0,0)))
    # Nut insertion slot from back face. 7.3 mm across flats, 3.6 mm axial nut thickness.
    xx=8.0 if side>0 else -11.6
    roller=roller.cut(box(xx,-3.65,-15,3.6,7.3,19.25))
flat=roller.copy();flat.translate(V(0,0,15))
flat.exportStep(str(ROOT/'cad/roller.step'))
mesh=MeshPart.meshFromShape(Shape=flat,LinearDeflection=0.07,AngularDeflection=0.15,Relative=False)
mesh.write(str(ROOT/'stl/roller_ASA_or_nylon.stl'))
s=roller.copy();s.translate(V(0,cy,0));add('Printed_roller',s,blue,note='Only printed part. ASA or nylon; 6 walls, solid around bore/nut traps. Prototype fit and torque-test before installation.',explode=(0,-20,0))
for zz in (-rs/2,rs/2):
    tire=Part.makeTorus(P['roller_groove_root_diameter_mm']/2+cs/2,cs/2,V(0,cy,zz),V(0,0,1))
    add('Silicone_tire_'+str(zz).replace('-','m').replace('.','_'),tire,red,'purchased','AS568-224, silicone 70A. Installed OD about 51.5 mm; verify traction on cleaned rims.',explode=(0,-20,0))
for side in (-1,1):
    add('Roller_M4_screw_'+str(side).replace('-','m'),cyl(2,20,side*4,cy,0,V(side,0,0)),gold,note='M4 x 20, two captive M4 nuts; points on shaft flats.')

# Motor plate, four metal posts and coaxial coupling. Plate face pattern from seller.
mp=box(-w/2,-w/2,0,w,w,t)
mh=[(0,0,P['motor_pilot_clearance_mm'])]+[(P['motor_bolt_circle_mm']/2*math.cos(a*math.pi/3),P['motor_bolt_circle_mm']/2*math.sin(a*math.pi/3),3.4) for a in range(6)]+[(x,y,4.5) for x in (-20,20) for y in (-20,20)]
for x,y,d in mh:mp=mp.cut(cyl(d/2,t+2,x,y,-1))
profiles['motor_plate']={'shape':mp,'outline':[-w/2,-w/2,w,w],'holes':mh,'slots':[],'qty':1,'thickness':t}
s=mp.copy();s.translate(V(0,cy,P['motor_front_z_mm']-t));add('Motor_face_plate',s,blue,note='Six M3 holes on 31 mm PCD. Verify pilot clearance. M3 screws must enter gearbox no more than 3 mm.',explode=(0,0,70))
for i,(xx,yy) in enumerate([(x,y) for x in(-20,20) for y in(-20,20)]):
    add('Motor_spacer_'+str(i),ring(3.5,2.2,P['motor_front_z_mm']-t-28,xx,cy+yy,28),metal,note='49.325 mm metal spacers; M4 x 65 bolts. Adjust axial stack to actual coupling.',explode=(0,0,40))
coupling=ring(10,4,12.5,0,cy,46).fuse(ring(10,3,12.5,0,cy,58.5))
add('6_to_8_coupler_envelope',coupling,gold,'purchased','Nominal 20 OD x 25 long envelope. Confirm purchased coupler length and bores before spacer cutting.',explode=(0,0,45))
mf=P['motor_front_z_mm']
add('GM37_motor_envelope',cyl(18.5,26.5,0,cy,mf).fuse(cyl(17.5,33,0,cy,mf+26.5)).fuse(cyl(17,10,0,cy,mf+59.5)),dark,'purchased','E-S 37SG-3530-168.75K-EN 12V, seller face pattern; encoder envelope estimated.',explode=(0,0,105))
add('GM37_shaft_envelope',cyl(3,21.5,0,cy,mf-21.5),metal,'purchased','6 mm D-shaft shown round, envelope only.',explode=(0,0,105))

# Adjustable tension spring outside rear cheek. Spring geometry illustrates routing only.
a=V(P['spring_moving_x_mm'],cy,P['spring_plane_z_mm']);b=V(P['spring_anchor_x_mm'],P['spring_anchor_y_mm'],P['spring_plane_z_mm'])
axis=b-a; length=axis.Length; unit=axis.normalize(); u=V(0,0,1); v=unit.cross(u)
pts=[]
for i in range(241):
    f=i/240; angle=f*2*math.pi*18
    pts.append(a+(b-a)*f+u*(5*math.cos(angle))+v*(5*math.sin(angle)))
spring=Part.makeCompound([rod(tuple(pts[i]),tuple(pts[i+1]),0.65) for i in range(len(pts)-1)])
add('Spring_ROUTING_ONLY',spring,gold,'purchased','Select force after pull measurement. Model coil diameter and turns are illustrative, not a spring winding specification.')
for name,pnt in [('Moving_eye',a),('Fixed_adjustable_eye',b)]:
    add(name,Part.makeTorus(4,1.3,pnt,V(0,0,1)),gold,note='M5 eye with washers/locknuts. Align spring plane with rear-side spacers; add keeper lanyard.')
add('Spring_eye_standoff',ring(4,2.6,25,-45,cy,-53),metal,note='Metal spacer from rear arm to spring eye; M5 through-fastener.')
# Spring anchor aligns with adjustable rear bracket; use 130 mm nominal slot from pivot datum.
add('Spring_anchor_link',box(-98,P['spring_anchor_y_mm']-8,-53,16,16,9),metal,note='Site-set eye adapter; shim/slot to set spring force.')

# Site-fitted clamp straps and bolts intentionally separate from old structure.
for i,yy in enumerate((cy+100,cy+150)):
    st=box(-L-w/2,yy-10,-70,w,20,t)
    for xx in (-L-15,-L+15):st=st.cut(cyl(3.25,t+2,xx,yy,-71))
    add('Site_fit_backing_strap_'+str(i),st,metal,note='Illustrative backing strap; bolts must straddle a usable fixed bracket edge or use verified existing free holes. No assumed building hole location.')

# Linkage endstop subassembly: standalone layout, field located on actual moving linkage.
for k,z in enumerate((65,65+P['reference_travel_mm'])):
    sw=box(36,-5,z,20,10,6.4)
    add(('Closed' if k==0 else 'Open')+'_limit_ENVELOPE',sw,dark,'limits','Position shown schematically beside screw. Mount to FIXED bracket; moving flag must hold switch through entire overtravel.',explode=(35,0,0))
    add('Limit_lever_'+str(k),rod((36,6,z+3.2),(56,10,z+3.2),0.8),metal,'limits')
    add('Limit_roller_'+str(k),cyl(2,3,56,10,z+1.7),metal,'limits')
    add('Limit_bracket_'+str(k),box(33,-9,z-3,30,3,18).fuse(box(33,-9,z-3,30,23,3)),blue,'limits','Field-cut slotted angle bracket; exact switch holes and flag path must be laid out in place.')
add('Moving_linkage_flag_REFERENCE',box(16,-6,102,30,16,3),gold,'limits','Illustrates one moving striker between end stops; NOT an attachment to rotating screw. Clamp to nonrotating moving link/sash.')

# Guard envelope: opaque sheets on BOTH faces; top follows pulley radius with small entry clearance.
guard=box(-38,cy-36,-48,76,74,2).fuse(box(-38,cy-36,42,76,74,2)).fuse(box(-38,cy-36,-48,76,2,92))
guard=guard.cut(cyl(R+2,96,0,0,-50))
add('GUARD_SITE_TRIM_envelope',guard,(0.75,0.83,0.86),'guard','Trim sheet guard to measured pulley and side clearances; fasten to fixed bracket with removable screws. Complete finger-safe sides/edges in place.',explode=(0,-30,-35))

# Export actual B-rep solids and triangulated display geometry.
doc.recompute(); doc.saveAs(str(ROOT/'cad/transom_drive.FCStd'))
Part.export([x['ob'] for x in items if x['group']!='guard'],str(ROOT/'cad/transom_drive.step'))
report={'valid_shapes':True,'roller_mesh_solid':mesh.isSolid(),'roller_od_mm':round(2*rr,3),'axis_spacing_mm':round(-cy,3),'objects':[]}
display=[]
for x in items:
    s=x['shape']; valid=s.isValid();report['valid_shapes'] &= valid
    report['objects'].append({'name':x['name'],'valid':valid,'solids':len(s.Solids),'volume_mm3':round(s.Volume,2)})
    mm=MeshPart.meshFromShape(Shape=s,LinearDeflection=0.45,AngularDeflection=0.35,Relative=False)
    vertices, faces=mm.Topology
    display.append({'name':x['name'],'color':x['color'],'group':x['group'],'note':x['note'],'explode':x['explode'],'vertices':[[round(a,3) for a in pt] for pt in vertices],'faces':[list(f) for f in faces]})
(ROOT/'output/model_mesh.json').write_text(json.dumps(display,separators=(',',':')))
(ROOT/'output/cad_validation.json').write_text(json.dumps(report,indent=2))
for name,p in profiles.items():
    p['shape'].exportStep(str(ROOT/'cad'/f'{name}.step'))
    p.pop('shape')
(ROOT/'drawings/profile_dimensions.json').write_text(json.dumps(profiles,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='objects'},indent=2))
print('Exported',len(items),'components to FCStd, STEP, roller STL and mesh JSON.')
