"""Rev B compact friction-drive packaging, generated with FreeCAD Python.
Sources + matching exports are isolated from the saved Rev A model. Units: mm.
This is a dimensioned packaging prototype, not a released fabrication drawing.
"""
import sys, json, math
from pathlib import Path
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part, MeshPart

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROJECT = ROOT.parents[1]
P = json.loads((HERE/'parameters.json').read_text())
V = App.Vector
doc = App.newDocument('TransomSlimRevB')
items=[]
R=P['pulley_diameter_mm']/2
cs=P['oring_section_mm']*math.sqrt(P['oring_id_mm']/P['groove_root_diameter_mm'])
rr=P['groove_root_diameter_mm']/2+cs
cy=-(R+rr-P['tire_compression_mm'])
L=P['pivot_to_roller_mm']; t=P['plate_thickness_mm']
metal=(.52,.57,.60); dark=(.13,.16,.17); gold=(.71,.56,.30)
white=tuple(P['shell_color_rgb']); tirecolor=(.20,.23,.22)

def box(x,y,z,a,b,c): return Part.makeBox(a,b,c,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)):
    return Part.makeCylinder(r,h,V(x,y,z),axis)
def ring(ro,ri,h,x=0,y=0,z=0):
    return cyl(ro,h,x,y,z).cut(cyl(ri,h+2,x,y,z-1))
def rod(a,b,r):
    a,b=V(*a),V(*b);v=b-a
    return Part.makeCylinder(r,v.Length,a,v.normalize())
def rounded(x,y,z,w,h,d,r):
    s=box(x+r,y,z,w-2*r,h,d).fuse(box(x,y+r,z,w,h-2*r,d))
    for xx in (x+r,x+w-r):
        for yy in (y+r,y+h-r): s=s.fuse(cyl(r,d,xx,yy,z))
    return s.removeSplitter()
def slot(x,y,z,length,dia,depth):
    a=(length-dia)/2
    return cyl(dia/2,depth,x,y-a,z).fuse(cyl(dia/2,depth,x,y+a,z)).fuse(box(x-dia/2,y-a,z,dia,2*a,depth))
def add(name,s,color=metal,group='moving',note='',explode=(0,0,0),export=False):
    assert not s.isNull() and s.isValid(),name
    ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=s
    ob.addProperty('App::PropertyString','DesignNote');ob.DesignNote=note
    if App.GuiUp:ob.ViewObject.ShapeColor=color
    items.append(dict(name=name,shape=s,color=color,group=group,note=note,explode=explode,ob=ob))
    if export:s.exportStep(str(HERE/(name+'.step')))
    return s

pr=doc.addObject('App::FeaturePython','DesignParameters')
pr.addProperty('App::PropertyString','Status');pr.Status=P['notes']
for key,val in P.items():
    if isinstance(val,(int,float)):
        name=''.join(x.title() for x in key.split('_'))
        pr.addProperty('App::PropertyFloat',name,'Source dimensions');setattr(pr,name,val)
pr.addProperty('App::PropertyString','Regenerate');pr.Regenerate='Edit revisions/rev-b/cad/parameters.json and rerun build_model.py. This property list is a snapshot, not a live assembly solver.'

# The old pulley is kept visible to explain the installation scale.
pul=cyl(51.5,25.4,z=-12.7)
for z in (-12.7,8.7):pul=pul.fuse(cyl(R,4,z=z))
pul=pul.cut(cyl(6.6,27.4,z=-13.7))
add('Existing_pulley_reference',pul,(.50,.52,.49),'existing','Photo-based reference; old rope removed.')
add('Existing_tube_reference',ring(16,7,200,z=-212.7),(.61,.62,.57),'context')
add('Existing_screw_reference',cyl(6.35,155,z=12.7),metal,'context')

# Reuse the verified Rev A roller, avoiding an unsupported new tire interface.
roller=Part.read(str(PROJECT/'cad/roller.step'))
roller.translate(V(0,cy,-15))
add('Roller',roller,dark,note='Same 51.5 mm tire OD and load/speed calculation as Rev A. Existing M4 captive-nut hub; prove fit and torque.',explode=(0,-15,0),export=True)
for zz in (-P['rim_center_spacing_mm']/2,P['rim_center_spacing_mm']/2):
    add('Silicone_tire_'+('rear' if zz<0 else 'front'),Part.makeTorus(P['groove_root_diameter_mm']/2+cs/2,cs/2,V(0,cy,zz),V(0,0,1)),tirecolor,note='AS568-224 silicone rings; dark display color is a finish illustration, not a newly selected compound.')
for side in (-1,1):add('Roller_set_screw_'+str(side).replace('-','m'),cyl(2,20,side*4,cy,0,V(side,0,0)),gold)

# Slim shaped metal cheeks, with 608 bearings carried directly in reamed seats.
def cheek(z):
    s=cyl(20,t,0,cy,z).fuse(cyl(10,t,-L,cy,z)).fuse(box(-L,cy-10,z,L,20,t)).removeSplitter()
    if z>0:
        for xx in (-12,12):s=s.fuse(cyl(4.5,t,xx,cy-16,z))
    for x,y,d in [(-L,cy,6.2),(0,cy,P['bearing_seat_diameter_mm']),(-30,cy-5,4.5),(-30,cy+5,4.5)]:
        s=s.cut(cyl(d/2,t+2,x,y,z-1))
    for a in (45,135,225,315):
        rad=math.radians(a);s=s.cut(cyl(1.7,t+2,14*math.cos(rad),cy+14*math.sin(rad),z-1))
    if z>0:
        for xx in (-12,12):s=s.cut(cyl(2.2,t+2,xx,cy-16,z-1))
    return s
for side,z in [('rear',-21),('front',18)]:
    add('Metal_cheek_'+side,cheek(z),metal,note='3 mm aluminum, 22.02 mm nominal bearing seat: ream to actual fit. Four M3 retainers surround each bearing. Profile is a fabrication concept.',explode=(0,0,-24 if side=='rear' else 24),export=True)
for z,name in [(-23,'rear'),(16,'front')]:
    add('Bearing_608_'+name,ring(11,4,7,0,cy,z),metal,note='ServoCity 1600-0722-0008, 8 x 22 x 7 mm. Outer-race-only retainers required.',explode=(0,0,-30 if name=='rear' else 30))
    for k,rz in enumerate((z-.8,z+7.2)):
        ret=ring(16,9.8,.6,0,cy,rz)
        for a in (45,135,225,315):
            rad=math.radians(a);ret=ret.cut(cyl(1.7,2,14*math.cos(rad),cy+14*math.sin(rad),rz-.5))
        add('Bearing_retainer_'+name+'_'+str(k),ret,metal,note='0.6 mm steel retainer, contacts outer race only. Shim to retain without distortion; verify no shield/inner-race rub.',export=True)
add('Shaft_8x70',cyl(4,70,0,cy,-31),metal,note='Cut Rev A 8 x 100 shaft to 70 mm; file hub/collar flats. Do not preload bearings.')
add('Rear_shaft_collar',ring(7,4,5,0,cy,-29),dark,note='8 mm clamping collar; allow end play, avoid loading seals.')
add('Front_inner_race_spacer',ring(6,4.1,3.2,0,cy,23.3),metal,note='Must touch only the inner race. Adjust end play to delivered hardware.')
add('Flexible_coupler_6_to_8',ring(10,4,12.5,0,cy,27).fuse(ring(10,3,12.5,0,cy,39.5)),gold,note='Same nominal 25 mm coupling as Rev A. Shaft ends: 39 and 40.5 mm, leaving 1.5 mm nominal gap.')

# A compact folded steel motor bracket replaces four long posts.
mf=P['motor_face_z_mm']
face=cyl(22.5,2,0,cy,mf-2).cut(cyl(6.5,4,0,cy,mf-3))
for a in range(6):
    ang=a*math.pi/3;face=face.cut(cyl(1.7,4,15.5*math.cos(ang),cy+15.5*math.sin(ang),mf-3))
face=face.fuse(box(-20,cy-24,mf-2,40,7,2))
bridge=box(-20,cy-24,21,40,2,mf-21)
back=box(-20,cy-24,21,40,12,2)
bracket=face.fuse(bridge).fuse(back).removeSplitter()
for xx in (-12,12):bracket=bracket.cut(cyl(2.2,5,xx,cy-16,20))
add('Folded_motor_bracket',bracket,metal,note='2 mm steel Z-bracket, 2 mm minimum inner bend radius to be developed by fabricator. Nominal sharp CAD bends are envelopes. Fasten back flange to moving front cheek; six M3 face screws, <=3 mm gearbox penetration.',explode=(0,0,30),export=True)
add('GM37_motor',cyl(18.5,26.5,0,cy,mf).fuse(cyl(17.5,33,0,cy,mf+26.5)).fuse(cyl(17,10,0,cy,mf+59.5)),dark,note='Retains E-S GM37 motor and electrical sizing. Rear 10 mm encoder envelope estimated; power-wire bend clearance must be checked.',explode=(0,0,60))
add('Motor_shaft',cyl(3,21.5,0,cy,mf-21.5),metal)
for yy in (-5,5):add('Cheek_bridge_'+str(yy).replace('-','m'),ring(3.5,2.2,36,-30,cy+yy,-18),metal,note='Two M4 through-bolts, metal spacers. Check final stack before buying bolt lengths.')

# Fixed narrow spine, clevis and floor; the attachment remains site-fitted.
spine=rounded(-L-13,cy-54,-32,26,166,3,6)
for yy in (cy+75,cy+100):spine=spine.cut(slot(-L,yy,-33,18,6.5,5))
spine=spine.cut(cyl(3.1,5,-L,cy,-33))
add('Fixed_spine_site_fit',spine,metal,'mount','Narrow hidden mounting spine. Slots are an adapter interface, not measured building hole positions. Attach only to sound stationary operator support.',export=True)
ear=cyl(10,3,-L,cy,26).fuse(box(-L-10,cy-27,26,20,27,3)).cut(cyl(3.1,5,-L,cy,25))
add('Fixed_outer_pivot_ear',ear,metal,'fixed','Connect to rear spine with the fixed tie below the rotating arm; no long external cradle.',export=True)
add('Fixed_clevis_tie',box(-L-10,cy-30,-29,20,3,58),metal,'fixed')
add('Pivot_M6',cyl(3,67,-L,cy,-35),gold,'fixed','M6 shoulder/pivot bolt with bushings and a locknut; adjust for free movement.')
for z,h in [(-29,8),(21,5),(-18,36)]:
    add('Pivot_spacer_'+str(z).replace('-','m'),ring(4.5,3.1,h,-L,cy,z),metal,'fixed')
floor=box(-L-13,cy-57,-32,76,3,69)
add('Fixed_spring_floor',floor,metal,'fixed','3 mm metal floor joined to fixed spine; spring force closes through this metal chassis, not the cosmetic shell.',export=True)

# Compression spring located forward of roller, tucked below the moving bracket.
sx=P['spring_x_mm'];sz=P['spring_z_mm']
top=cy-24;length=P['spring_installed_length_mm'];bottom=top-length
meanr=(P['spring_od_mm']-P['spring_wire_mm'])/2
pts=[]
for i in range(193):
    f=i/192;a=f*math.pi*2*7
    pts.append((sx+meanr*math.cos(a),bottom+f*length,sz+meanr*math.sin(a)))
spring=Part.makeCompound([rod(pts[i],pts[i+1],P['spring_wire_mm']/2) for i in range(len(pts)-1)])
add('Compression_spring_reference',spring,gold,'fixed','McMaster 9434K135 dimensional/rate candidate. Coil count is illustrative. Tune force after pull measurement; no coil bind during release.')
add('Spring_lower_seat',cyl(8.5,2,sx,bottom-2,sz,V(0,1,0)),metal,'fixed')
add('Preload_adjuster_M6',cyl(3,12,sx,cy-60,sz,V(0,1,0)),gold,'fixed','Underside M6 screw in captured steel nut; lock setting. Adjustment range must preserve spring travel.')
add('Spring_adjuster_nut',box(sx-5,cy-62,sz-5,10,5,10).cut(cyl(3,7,sx,cy-63,sz,V(0,1,0))),metal,'fixed')
# A positive service pin keeps the arm down after power-off and preload release.
release=V(-L,cy,0)+App.Rotation(V(0,0,1),-P['release_angle_deg']).multVec(V(L,0,0))
add('Service_release_tab',rounded(-L-8,cy-19,-24,16,11,4,3),dark,'moving','Finger tab envelope only. Power off, back preload off, lower arm and retain with service pin. Final pin/stop holes require field commissioning.')

# Rounded rear pod tapering to a narrow motor sleeve, all cosmetic/non-load-bearing.
def section(x,y,w,h,z,r):
    s=rounded(x,y,z,w,h,.1,r)
    return next(f for f in s.Faces if abs(f.CenterOfMass.z-z)<.001).OuterWire
def envelope(inset=0):
    a=(-67+inset,cy-64+inset,99-2*inset,99-2*inset)
    b=(-27+inset,cy-36+inset,54-2*inset,62-2*inset)
    rear=rounded(a[0],a[1],-36+inset,a[2],a[3],76-inset,12-inset)
    loft=Part.makeLoft([section(*a,40,12-inset),section(*b,61,12-inset)],True,False)
    nose=rounded(b[0],b[1],61,b[2],b[3],82-inset,12-inset)
    return rear.fuse(loft).fuse(nose).removeSplitter()
outer=envelope();inner=envelope(P['shell_wall_mm'])
shell=outer.cut(inner)
# Slot follows existing wheel only where its rim occupies the cover, leaving the motor roof closed.
shell=shell.cut(cyl(R+1.8,34,0,0,-17))
# Exit for narrow stationary mounting spine, plus concealed wire inlet in the rear face.
shell=shell.cut(box(-L-15,cy-4,-39,30,150,14))
shell=shell.cut(cyl(3.5,8,-51,cy-39,-39))
# Bottom ventilation slots, hidden from the principal viewing face.
for z in (79,85,91):shell=shell.cut(box(-9,cy-40,z,18,9,1.5))
split=cy-46
main=shell.common(box(-100,split,-60,200,200,250))
lid=shell.common(box(-100,cy-80,-60,200,34-.35,250))
# Four underside fasteners; lugs join sidewalls and keep face screw-free.
for xx in (-57,22):
    for zz in (-25,26):
        lug=box(xx-4,split,zz-4,9,8,8)
        if xx<0:lug=lug.fuse(box(-65,split,zz-4,8,8,8))
        else:lug=lug.fuse(box(xx,split,zz-4,9,8,8))
        lug=lug.cut(cyl(1.4,12,xx,split-2,zz,V(0,1,0)))
        main=main.fuse(lug)
        lid=lid.cut(cyl(1.8,22,xx,cy-68,zz,V(0,1,0)))
        # A small recessed socket-head screw is visible only underneath.
        add('Underside_cover_screw_'+str(xx).replace('-','m')+'_'+str(zz).replace('-','m'),cyl(2.7,2,xx,cy-63,zz,V(0,1,0)),dark,'cosmetic')
add('Shell_main',main.removeSplitter(),white,'shell','Cosmetic ASA shell, 2.2 mm nominal walls. Four screws underneath. Check all gaps throughout release travel; not a certified guard.',explode=(0,15,20),export=True)
add('Shell_service_lid',lid.removeSplitter(),white,'shell','Removable underside lid. Back off preload before service; clip/latch-only retention is not specified.',explode=(0,-35,0),export=True)

# Save solids and actual tessellation. Color/group metadata is used by the review viewer.
doc.recompute();doc.saveAs(str(HERE/'transom_slim_rev_b.FCStd'))
Part.export([q['ob'] for q in items],str(HERE/'transom_slim_rev_b.step'))
display=[];report={'revision':'B','scope':'Valid geometry and packaging clearances only; not a fabrication release.','valid_shapes':True,'objects':[]}
for q in items:
    s=q['shape'];report['valid_shapes'] &= s.isValid()
    report['objects'].append({'name':q['name'],'valid':s.isValid(),'solids':len(s.Solids),'volume_mm3':round(s.Volume,2)})
    m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.30,AngularDeflection=.28,Relative=False)
    vertices,faces=m.Topology
    display.append({k:q[k] for k in ('name','color','group','note','explode')}|{'vertices':[[round(v,3) for v in p] for p in vertices],'faces':[list(f) for f in faces]})
    if q['name'] in ('Shell_main','Shell_service_lid','Roller'):
        assert m.isSolid(),q['name']
        m.write(str(ROOT/'stl'/(q['name']+'.stl')))
def bounds(shapes):
    bb=Part.makeCompound(shapes).BoundBox
    return {'width_x_mm':round(bb.XLength,1),'height_y_mm':round(bb.YLength,1),'depth_z_mm':round(bb.ZLength,1)}
report['installed_addon_bounds']=bounds([q['shape'] for q in items if q['group'] not in ('existing','context')])
report['shell_bounds']=bounds([q['shape'] for q in items if q['group']=='shell'])
report['spring_nominal_force_n']=round((P['spring_free_length_mm']-length)*P['spring_rate_n_per_mm'],2)
report['spring_lever_ratio']=round((L+sx)/L,4)
report['nominal_normal_force_before_gravity_n']=round(report['spring_nominal_force_n']*(L+sx)/L,2)
report['release_roller_drop_mm']=round(cy-release.y,2)
report['release_spring_length_mm']=round(length-(L+sx)*math.sin(math.radians(P['release_angle_deg'])),2)
report['shaft_tip_gap_mm']=round((mf-21.5)-39,2)
assert report['release_spring_length_mm']>P['spring_min_rated_length_mm']
assert report['shaft_tip_gap_mm']>=1
(ROOT/'output/model_mesh.json').write_text(json.dumps(display,separators=(',',':')))
(ROOT/'output/geometry_check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='objects'},indent=2))
print('Components:',len(items))
