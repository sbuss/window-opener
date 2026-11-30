"""Illustrative bearing-mounted anchor; not a released mechanism or print."""
from pathlib import Path
import sys, json, math, zipfile, tempfile, hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A, Part, MeshPart

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
R=ROOT/'revisions/rev-t16-strap-clamp'; V=A.Vector
D=json.loads((R/'output/model_data.json').read_text()); P=D['parameters']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected=[R/'cad/transom_t16.FCStd',R/'cad/transom_t16.step',R/'output/model_data.json',*sorted((R/'print').glob('*.stl'))]
before={str(p.relative_to(R)):sha(p) for p in protected}
parts=[]
for q in D['parts']:
    n=q['name']
    if n in ['Stock_bearing_cartridge','Stock_6mm_D_shaft','Stealth_tire','Stealth_hub','Front_compression_spring','Spring_bolt','Spring_base_washer','Spring_head_washer','Stock_front_plate','Stock_front_straight','Existing_cover_flange_-1'] or n.startswith('Strap_'):
        q=dict(q)
        q['color']=[.66,.68,.68] if n!='Stealth_tire' else [.12,.14,.15]
        if n in ['Stock_front_plate','Stock_front_straight']:q['color']=[.65,.67,.69]
        if n=='Existing_cover_flange_-1':q['color']=[.52,.49,.43]
        # Longer lower end is illustrative; retain the original spring's upper
        # hardware and place an independent tie extension below it.
        parts.append(q)

def add(name, shape, color, **kw):
    mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.08,AngularDeflection=.12,Relative=False)
    vv,ff=mesh.Topology
    parts.append(dict(name=name,vertices=[list(v) for v in vv],faces=[list(f) for f in ff],color=color,**kw))
def cyl(r,h,p,axis=(0,1,0)):return Part.makeCylinder(r,h,V(*p),V(*axis))
def ring(ro,ri,h,p):return cyl(ro,h,p).cut(cyl(ri,h+.2,(p[0],p[1]-.1,p[2])))

with tempfile.TemporaryDirectory() as tmp:
    source=ROOT/'research/front-asa-audit-2026-11-29/stock_candidates/1401-0043-0032.zip'
    z=zipfile.ZipFile(source); path=Path(tmp)/'clamp.step'; path.write_bytes(z.read(z.namelist()[0]))
    clamp=Part.read(str(path))
    bore=max((f for f in clamp.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-16)<1e-5),key=lambda f:f.Area).Surface
    b=clamp.BoundBox; centre=V(bore.Center.x,(b.YMin+b.YMax)/2,bore.Center.z)
    # Supplier X -> installed Y, supplier Y -> installed Z, supplier Z -> X.
    rot=A.Rotation(V(1,1,1),120)
    target=V(0,-88.05,-29.7)
    clamp.Placement=A.Placement(target-rot.multVec(centre),rot)
    # Confirm the proposed screws actually line up with the stock tapped cores.
    for x in (-16,16):
        for depth in (.25,1,2,3,4):
            assert not clamp.isInside(V(x,-66.55-depth,-29.7),1e-5,True), 'Top screw misses stock hole'
        assert clamp.isInside(V(x-math.copysign(2.5,x),-67.35,-29.7),1e-5,True), 'Missing upper metal seat'
    add('Stock_1401_clamp',clamp,[.64,.67,.70])

TOP=-66.55; AX=-16.31
plate=Part.makeBox(44,3,22.7,V(-22,TOP,-36.5))
for x in (-16,16):plate=plate.cut(cyl(2.15,5,(x,TOP-1,-29.7)))
plate=plate.cut(cyl(1.7,5,(0,TOP-1,AX)))
assert plate.common(clamp).Volume < .001, 'Proposed plate intersects clamp'
add('Proposed_anchor_plate',plate,[.91,.61,.20],proposed=True)
for x in (-16,16):
    add('Upper_mount_screw_'+str(x),cyl(2,8,(x,TOP+3,-29.7),(0,-1,0)).fuse(cyl(3.8,2.2,(x,TOP+3,-29.7))),[.27,.31,.35],upper_screw=True)
    # 5.5 mm spacer is the new floor offset. Length/thread selection is not
    # released; these display solids show the floor attachment direction.
    add('Floor_spacer_'+str(x),ring(5,2.2,5.5,(x,-115.05,-29.7)),[.58,.62,.66])
floor=Part.makeBox(76,10,46,V(-38,-125.05,-50))
for x in (-16,16):floor=floor.cut(cyl(2.3,12,(x,-126,-29.7)))
add('Floor_context',floor,[.36,.63,.74])
add('Tie_extension',cyl(1.5,10,(0,-72.2,AX)),[.51,.55,.59])
add('Anchor_washer',ring(3.5,1.6,.5,(0,TOP-.5,AX)),[.62,.65,.68])
hexpts=[V(3.175*math.cos(i*math.pi/3),TOP-.5,AX+3.175*math.sin(i*math.pi/3)) for i in range(6)]
wire=Part.makePolygon(hexpts+[hexpts[0]])
nut=Part.Face(wire).extrude(V(0,-4,0)).cut(cyl(1.5,5,(0,TOP-5,AX)))
add('Anchor_nut',nut,[.43,.46,.49])
assert all(sha(R/p)==h for p,h in before.items())
(HERE/'concept_scene.json').write_text(json.dumps(dict(parts=parts,parameters=P),separators=(',',':')))
report=dict(concept_only=True,manufacturing_files_unchanged=before,stock_clamp='goBILDA 1401-0043-0032',source_clamp_geometry='Unmodified supplier STEP, reoriented only',upper_hole_x_mm=[-16,16],upper_hole_z_mm=-29.7,upper_seat_y_mm=TOP,floor_spacer_height_mm=5.5,proposed_plate_dimensions_mm=[44,22.7,3],spring_axis_xz_mm=[0,AX],unresolved=['Adapter plate has not been matched to an off-the-shelf SKU.','Plate/washer near-tire clearance requires revision and complete motion/tolerance checks.','Final floor fastener and spring tie lengths, preload, clamp retention and load rating not released.'],released_model_changed=False)
(HERE/'concept_notes.json').write_text(json.dumps(report,indent=2)+'\n')
print('CONCEPT_EXPORTED',len(parts),'parts; manufacturing files unchanged')
