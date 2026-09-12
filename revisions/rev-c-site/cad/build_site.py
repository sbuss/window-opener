"""Photo-based installation assembly. Millimeters. Edit site_parameters.json, rerun.
Existing shapes are explicit envelopes, not reverse-engineered certified profiles.
The compact Rev B mechanism is reused without its enclosure and turned toward the tube.
"""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part, MeshPart
V=App.Vector
ROOT=Path(__file__).resolve().parent.parent
PROJECT=ROOT.parents[1]
P=json.loads((ROOT/'cad/site_parameters.json').read_text())
B=json.loads((PROJECT/'revisions/rev-b/cad/parameters.json').read_text())
doc=App.newDocument('TransomSiteRevC');items=[]
metal=(.64,.67,.66);old=(.63,.64,.58);dark=(.23,.26,.25);brass=(.66,.49,.25)
def box(x,y,z,a,b,c):return Part.makeBox(a,b,c,V(x,y,z))
def cyl(r,h,x=0,y=0,z=0,axis=V(0,0,1)):return Part.makeCylinder(r,h,V(x,y,z),axis)
def ring(ro,ri,h,x,y,z):return cyl(ro,h,x,y,z).cut(cyl(ri,h+2,x,y,z-1))
def rod(a,b,r):
 a,b=V(*a),V(*b);d=b-a;return Part.makeCylinder(r,d.Length,a,d.normalize())
def add(name,shape,group,color=metal,note='',opacity=1,export=False):
 assert not shape.isNull() and shape.isValid(),name
 o=doc.addObject('PartDesign::Feature',name);o.Label=name.replace('_',' ');o.Shape=shape
 for prop,val in [('Status',note),('Role',group)]:o.addProperty('App::PropertyString',prop);setattr(o,prop,val)
 items.append(dict(name=name,shape=shape,group=group,color=color,note=note,opacity=opacity,ob=o))
 if export:shape.exportStep(str(ROOT/'cad'/(name+'.step')))
 return shape
W=P['carrier_inside_width']/2;t=P['carrier_wall'];wy=P['carrier_web_y'];tip=P['carrier_flange_tip_y'];za=P['carrier_z_min'];zb=P['carrier_z_max']
# Distinct structural elements, including the existing attachment to the roof rail.
add('Carrier_web',box(-W-t,wy,za,2*(W+t),t,zb-za),'structure',old,'Broad operator carrier web visible in the photos; all offsets and thickness assumed.')
for sign,side in [(-1,'left'),(1,'right')]:
 x=W if sign>0 else -W-t
 s=box(x,tip,za,t,wy-tip,zb-za)
 s=s.cut(cyl(P['cross_shaft_diameter']/2+1,t+2,x-1,P['cross_shaft_y'],P['cross_shaft_z'],V(1,0,0)))
 add('Carrier_flange_'+side,s,'structure',old,'Existing flange. Proposed clamp bears on both faces near its free edge; measure gauge and inspect before relying on it.')
add('Roof_rail_envelope',box(P['roof_rail_center_x']-25,P['roof_rail_y'],-350,50,P['roof_rail_depth'],700),'roof',(.76,.77,.72),'Primary roof rail appears parallel to tube/screw in wide photos. Rectangular envelope only; transverse offset and exact section unknown.')
# Bracket links on the rail side represent the existing attachment, not new anchors.
for zz in (-85,25):
 add('Existing_roof_attachment_'+str(zz).replace('-','m'),box(-W-10,wy+t,zz,20,P['roof_rail_y']-wy-t-3,30),'structure',old,'Existing roof-side bridge attachment envelope. Actual bolt axis, attachment condition and carrier movement need confirmation.')
 add('Existing_bridge_top_'+str(zz).replace('-','m'),box(-W-35,P['roof_rail_y']-3,zz,50,3,30),'structure',old,'Schematic existing bridge foot on nearby rail. Shape is not a measured bracket profile or a proposed new anchor.')
for x in (-320,320):
 add('Adjacent_frame_'+str(x).replace('-','m'),box(x,P['roof_rail_y'],-320,35,32,690),'roof',(.75,.76,.72),'Adjacent glazing-frame member; contextual envelope only.')
add('Screen_plane',box(-320,P['screen_y'],-310,640,1,630),'glazing',(.70,.80,.79),'Screen/glazing side: excluded mounting surface. Plane position estimated.',.12)
# Operator and its support hardware. No clamp is placed on the tube or rotating shaft.
R=P['pulley_od']/2
pul=cyl(51.5,P['pulley_width'],z=-P['pulley_width']/2)
for zz in (-P['pulley_width']/2,P['pulley_width']/2-4):pul=pul.fuse(cyl(R,4,z=zz))
pul=pul.cut(cyl(6.6,30,z=-15))
add('Existing_pulley',pul,'operator',(.34,.35,.31),'Approximate 120.65 mm OD, 25.4 mm width. Rope removed in this study.')
add('Operator_tube',ring(P['tube_od']/2,7,P['tube_z_max']-P['tube_z_min'],0,0,P['tube_z_min']),'operator',old,'Capped operator housing; assumed 32 mm OD. Not selected as a new clamp surface.')
add('Tube_cap',cyl(16,6,0,0,P['tube_z_min']-6),'operator',(.52,.35,.20),'Existing cap envelope.')
for z in (-125,-38):
 support=box(-23,-20,z,46,48,8).cut(cyl(16.3,10,0,0,z-1))
 add('Existing_tube_support_'+str(z).replace('-','m'),support,'operator',old,'Bearing/saddle envelope with seized screws retained; exact mounting topology to verify.')
 add('Existing_support_stem_'+str(z).replace('-','m'),box(-9,28,z,18,wy-28,8),'operator',old,'Support path to carrier, simplified from photographs; not a measured bracket profile.')
# Existing rope retainer outside a pulley rim. Distinct from load-bearing carrier.
add('Existing_rope_retainer',box(W-19,-12,-9,15,wy+12,3),'operator',old,'Bent guide visible beside pulley. Estimate only; verify which contact quadrant is free after removing rope.')
sy=P['cross_shaft_y'];sz=P['cross_shaft_z'];cr=P['crank_radius']
add('Cross_shaft',cyl(P['cross_shaft_diameter']/2,820,-410,sy,sz,V(1,0,0)),'linkage',dark,'Rotating shaft to transom linkages; never use it as a fixed mounting rail.')
def crank_point(deg):
 a=math.radians(deg);return sy-cr*math.cos(a),sz+cr*math.sin(a)
cp=crank_point(18)
for x in (-16,16):add('Crank_cheek_'+('left' if x<0 else 'right'),rod((x,sy,sz),(x,cp[0],cp[1]),8),'linkage',old,'Crank illustrated at one assumed angle; axial translation and tilt simplified.')
add('Crank_pin',cyl(5,40,-20,cp[0],cp[1],V(1,0,0)),'linkage',dark)
add('Exposed_screw',rod((0,0,13),(0,cp[0],cp[1]),6.35),'linkage',dark,'Lead screw shown as smooth envelope; actual angle changes with mechanism geometry.')
# Conservative bounding volume around assumed crank sweep, including screw tilt.
angles=list(range(int(P['crank_angle_min_deg']),int(P['crank_angle_max_deg'])+1,2))+[P['crank_angle_max_deg']]
pts=[crank_point(a) for a in angles];margin=P['crank_clearance_margin']
ymin=min(0,*[p[0] for p in pts])-margin-8;ymax=max(sy,*[p[0] for p in pts])+margin+8
zmax=max(p[1] for p in pts)+margin+8
keep=box(-35,ymin,13,70,ymax-ymin,zmax-13)
add('Linkage_motion_reserve',keep,'keepout',(.80,.38,.18),'Conservative reservation over an ASSUMED -68 to +48 degree crank sweep plus 10 mm margin. Must be replaced by measured closed/open extents.',.16)
add('Tool_access_reserve',box(-65,-190,-55,130,35,110),'access',(.39,.52,.66),'Placeholder access below mechanism for spring adjustment, hand and hex key. Not a reach certification.',.12)
# Reuse compact internal module; turn it 180 degrees about Y to keep motor on tube side.
source=App.openDocument(str(PROJECT/'revisions/rev-b/cad/transom_slim_rev_b.FCStd'))
meta=json.loads((PROJECT/'revisions/rev-b/output/model_mesh.json').read_text())
for q in meta:
 if q['group'] not in ('moving','fixed','mount'):continue
 s=source.getObject(q['name']).Shape.copy();s.rotate(V(0,0,0),V(0,1,0),180)
 if q['name']=='Fixed_spine_site_fit':
  # Trim the obsolete tall mounting tab so it clears the crank reservation.
  s=s.common(box(-100,-220,-60,200,155,220))
  # New saddle attaches using two M6 clearance holes in this new metal spine.
  for y in (-103,-90):s=s.cut(cyl(3.25,8,44,y,27))
 group='drive_moving' if q['group']=='moving' else 'drive_fixed'
 color=metal if q['name']=='GM37_motor' else q['color']
 add(q['name'],s,group,color,q['note']+' Rev C rotates the module to the tube side; colors are illustrative.')
App.closeDocument(source.Name);App.setActiveDocument(doc.Name)
# Bolt-together saddle wraps BOTH carrier flanges without reusing seized screws.
# Geometry is stock/formed-metal design intent, not an off-the-shelf clamp model.
z=P['mount_clamp_z_min'];cl=P['mount_clamp_length'];base=P['mount_saddle_bottom_y']
for sign,side in [(-1,'left'),(1,'right')]:
 # Build right-side jaw with 3/2 mm shims around the nominal 3 mm flange.
 outer=box(W+t+2,tip-5,z,5,37,cl)
 inner=box(W-8,tip-5,z,5,37,cl)
 foot=box(W-8,tip-5,z,t+15,5,cl)
 clamp=outer.fuse(inner).fuse(foot).removeSplitter()
 for zz in (z+10,z+26):clamp=clamp.cut(cyl(3.25,30,W-10,tip+20,zz,V(1,0,0)))
 innerpad=box(W-3,tip,z,3,30,cl);outerpad=box(W+t,tip,z,2,30,cl)
 leg=box(W+t+2,base,z,5,tip-5-base,25)
 if sign<0:
  for shape in (clamp,innerpad,outerpad,leg):shape.rotate(V(0,0,0),V(0,1,0),180);shape.translate(V(0,0,2*z+cl))
 if sign<0:leg.translate(V(0,0,25-cl))
 # Match the two stock leg lengths without reversing their Z offset.
 add('Carrier_clamp_'+side,clamp,'mount',metal,'Proposed U-shaped clamp shoe with two M6 clamp screws. Broad metal packing plates spread load; force and flange bending capacity unverified.',export=True)
 add('Clamp_inner_packing_'+side,innerpad,'mount',(.51,.54,.52),'Fit metal packing to actual flange and paint condition; nominal thickness only.')
 add('Clamp_outer_packing_'+side,outerpad,'mount',(.51,.54,.52),'Broad pressure plate; intended contact with carrier outer face, not a clearance defect.')
 add('Saddle_leg_'+side,leg,'mount',metal,'Stock angle/flat-bar envelope. Bolted corner cleats and final joint detail follow measured installation.',export=True)
 for zz in (z+10,z+26):
  xx=sign*(W+t+1)
  add('Clamp_screw_'+side+'_'+str(zz),cyl(3,12,xx,tip+20,zz,V(sign,0,0)),'mount',brass,'Pressure-screw envelope in outer jaw; contacts the outer packing plate. Does not pass through the existing carrier. Threads and locknut omitted.')
# Horizontal angle gives a load path from module spine to both legs.
span=2*(W+t+2)
beam=box(-span/2,base,z,span,25,3).fuse(box(-span/2,base,z+3,span,3,25)).removeSplitter()
for y in (-103,-90):beam=beam.cut(cyl(3.25,6,44,y,z-1))
add('Saddle_cross_angle',beam,'mount',metal,'25 x 25 x 3 mm nominal metal angle. Length set by carrier width. Both corner joints need two separated fasteners/cleats to resist racking.',export=True)
for y in (-103,-90):
 add('Module_mount_spacer_'+str(abs(y)),ring(5,3.25,3,44,y,32),'mount',metal,'Three mm spacing between spine and saddle angle.')
 add('Module_mount_bolt_'+str(abs(y)),cyl(3,16,44,y,25),'mount',brass,'M6 through-bolt envelope; shared holes in new spine and new saddle only.')
# Documentary metadata survives native FreeCAD opening.
pr=doc.addObject('App::FeaturePython','SiteDimensions')
for key,val in P.items():
 if isinstance(val,(int,float)):
  name=''.join(x.title() for x in key.split('_'));pr.addProperty('App::PropertyFloat',name,'Assumed site dimensions');setattr(pr,name,val)
pr.addProperty('App::PropertyString','Status');pr.Status=P['status']
pr.addProperty('App::PropertyString','Regenerate');pr.Regenerate='Edit site_parameters.json and run build_site.py; property list is a snapshot.'
groups={}
for q in items:
 if q['group'] not in groups:
  g=doc.addObject('App::DocumentObjectGroup','Group_'+q['group']);g.Label=q['group'].replace('_',' ').title();groups[q['group']]=g
 groups[q['group']].addObject(q['ob'])
 if App.GuiUp:
  q['ob'].ViewObject.ShapeColor=tuple(q['color']);q['ob'].ViewObject.Transparency=round((1-q['opacity'])*100)
  q['ob'].ViewObject.Visibility=q['group'] not in ('access','glazing')
doc.recompute();doc.saveAs(str(ROOT/'cad/transom_site_rev_c.FCStd'))
Part.export([q['ob'] for q in items if q['group'] not in ('keepout','access','glazing')],str(ROOT/'cad/transom_site_rev_c.step'))
Part.export([q['ob'] for q in items if q['group'] in ('structure','roof','operator','linkage')],str(ROOT/'cad/existing_site_envelopes.step'))
mesh=[]
for q in items:
 m=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.45,AngularDeflection=.32,Relative=False)
 vertices,faces=m.Topology
 mesh.append({k:q[k] for k in ('name','group','color','note','opacity')}|{'vertices':[[round(c,3) for c in v] for v in vertices],'faces':[list(f) for f in faces]})
(ROOT/'output/model_mesh.json').write_text(json.dumps(mesh,separators=(',',':')))
# Check new hardware against structure, operator and conservative linkage reserve.
existing=[q for q in items if q['group'] in ('structure','roof','operator')]
new=[q for q in items if q['group'] in ('drive_moving','drive_fixed','mount')]
cs=B['oring_section_mm']*math.sqrt(B['oring_id_mm']/B['groove_root_diameter_mm'])
cy=-(R+B['groove_root_diameter_mm']/2+cs-B['tire_compression_mm'])
issues=[];contacts=[];gaps=[]
for angle in (0,P['module_service_angle_deg']):
 for q in new:
  shape=q['shape'].copy()
  if q['group']=='drive_moving':shape.rotate(V(B['pivot_to_roller_mm'],cy,0),V(0,0,1),angle)
  for e in existing:
   overlap=shape.common(e['shape']).Volume
   if overlap>P['hardware_collision_threshold_mm3']:
    row={'angle_deg':angle,'new':q['name'],'existing':e['name'],'overlap_mm3':round(overlap,3)}
    if q['name'].startswith('Silicone_tire') and e['name']=='Existing_pulley':contacts.append(row)
    elif q['name'].startswith('Clamp_screw') and e['name'].startswith('Carrier_flange'):contacts.append(row|{'classification':'Placeholder screw envelope crosses flange: resolve real pressure-screw/jaw detail before fabrication.'})
    else:issues.append(row)
  overlap=shape.common(keep).Volume
  gaps.append({'angle_deg':angle,'part':q['name'],'linkage_reserve_gap_mm':round(shape.distToShape(keep)[0],3)})
  if overlap>.05:issues.append({'angle_deg':angle,'new':q['name'],'existing':'Linkage_motion_reserve','overlap_mm3':round(overlap,3)})
# Check drive motion against the new saddle as well as the old surroundings.
for angle in (0,P['module_service_angle_deg']):
 for q in [q for q in new if q['group']=='drive_moving']:
  s=q['shape'].copy();s.rotate(V(B['pivot_to_roller_mm'],cy,0),V(0,0,1),angle)
  for e in [e for e in new if e['group']=='mount']:
   ov=s.common(e['shape']).Volume
   if ov>.05:issues.append({'angle_deg':angle,'new':q['name'],'existing':e['name'],'overlap_mm3':round(ov,3)})
# Audit physical contacts in the proposed load path; fastener and strength design remains open.
byname={q['name']:q['shape'] for q in items}
load_pairs=[('Fixed_spine_site_fit','Module_mount_spacer_103'),('Module_mount_spacer_103','Saddle_cross_angle'),('Saddle_cross_angle','Saddle_leg_left'),('Saddle_cross_angle','Saddle_leg_right'),('Saddle_leg_left','Carrier_clamp_left'),('Saddle_leg_right','Carrier_clamp_right'),('Carrier_clamp_left','Clamp_inner_packing_left'),('Carrier_clamp_right','Clamp_inner_packing_right'),('Clamp_inner_packing_left','Carrier_flange_left'),('Clamp_inner_packing_right','Carrier_flange_right')]
load_contacts=[]
for a,b in load_pairs:
 gap=byname[a].distToShape(byname[b])[0];ov=byname[a].common(byname[b]).Volume
 load_contacts.append({'a':a,'b':b,'gap_mm':round(gap,5),'overlap_mm3':round(ov,5)})
 assert gap<.001 and ov<.05,(a,b,gap,ov)
# Each imported source component and exported STEP is reopened and checked.
files={}
for path in sorted((ROOT/'cad').glob('*.step')):
 shape=Part.read(str(path));files[path.name]={'valid':shape.isValid(),'solid_count':len(shape.Solids)}
 assert shape.isValid() and shape.Volume>0
bb=Part.makeCompound([q['shape'] for q in new]).BoundBox
report={'revision':'C site envelope study','valid_native_shapes':len(items),'exports':files,'new_hardware_bounds_mm':[round(bb.XLength,1),round(bb.YLength,1),round(bb.ZLength,1)],'interferences':issues,'load_path_contacts':load_contacts,'classified_contacts':contacts,'linkage_clearances':gaps,'minimum_linkage_reserve_gap_mm':min(g['linkage_reserve_gap_mm'] for g in gaps),'scope':'Tests use guessed site dimensions, conservative assumed crank reservation, nominal and 8-degree released roller positions. They do not establish actual physical fit, full coupled kinematics or structural capacity.'}
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('linkage_clearances','classified_contacts','exports','load_path_contacts')},indent=2))

assert not issues, 'Resolve unclassified site or moving-to-mount interference.'
