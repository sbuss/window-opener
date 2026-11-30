"""Read-only sections of the actual front posts. No CAD regeneration."""
from pathlib import Path
import sys, json, math, hashlib
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A, Part

HERE = Path(__file__).resolve().parent
R = HERE.parents[1] / 'revisions/rev-t16-strap-clamp'
P = json.loads((R/'cad/parameters.json').read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
protected = [R/'cad/transom_t16.FCStd', R/'cad/transom_t16.step', *sorted((R/'print').glob('*.stl'))]
before = {str(p.relative_to(R)): sha(p) for p in protected}
tray = Part.read(str(R/'print/01_chassis_installed.step'))
V = A.Vector
F = P['floor_inside_y_mm']
SEAT = P['spring_ledge_under_y_mm']
BZ = P['spring_crossbar_center_z_mm']

def properties(s, thickness):
    area = s.Volume / thickness
    solids = s.Solids
    c = sum((q.CenterOfMass*q.Volume for q in solids), V())/s.Volume
    ix_volume = sum(q.MatrixOfInertia.A11+q.Volume*((q.CenterOfMass.y-c.y)**2+(q.CenterOfMass.z-c.z)**2) for q in solids)
    iz_volume = sum(q.MatrixOfInertia.A33+q.Volume*((q.CenterOfMass.x-c.x)**2+(q.CenterOfMass.y-c.y)**2) for q in solids)
    # Slab is symmetric in Y. Remove its finite thickness contribution.
    ix = ix_volume / thickness - area * thickness**2 / 12
    iz = iz_volume / thickness - area * thickness**2 / 12
    b = s.BoundBox
    return dict(area_mm2=area, Wx_mm3=ix/max(c.z-b.ZMin, b.ZMax-c.z), Wz_mm3=iz/max(c.x-b.XMin, b.XMax-c.x))

# Independent rectangular-section fixture: 12x8 cross section about Y.
rect = properties(Part.makeBox(12, .1, 8), .1)
assert abs(rect['area_mm2']-96) < 1e-6
assert abs(rect['Wx_mm3']-128) < 1e-6
assert abs(rect['Wz_mm3']-192) < 1e-6

rows = []
for sign in (-1, 1):
    x0 = 17 if sign > 0 else -29
    region = Part.makeBox(12, SEAT-F+.2, 18, V(x0, F-.1, BZ-9))
    post = tray.common(region)
    for i in range(107):
        y = F+.2+i*(SEAT-F-.4)/106
        slab = post.common(Part.makeBox(14, .1, 20, V(x0-1, y-.05, BZ-10)))
        if slab.Volume < 1e-5: continue
        q = properties(slab, .1)
        q.update(side=sign, y_mm=y, solids=len(slab.Solids))
        q['axial_nominal_MPa'] = P['spring_reference_force_N']/2/q['area_mm2']
        q['axial_catalog_solid_bound_MPa'] = P['compression_spring_load_at_solid_N']/2/q['area_mm2']
        # Sensitivity only: a transverse force of 1 N on ONE post, at its top.
        lever = SEAT-y
        q['lateral_X_stress_per_N_MPa'] = lever/q['Wz_mm3']
        q['lateral_Z_stress_per_N_MPa'] = lever/q['Wx_mm3']
        rows.append(q)

assert all(sha(R/p)==h for p,h in before.items())
report = dict(native_sha256=before['cad/transom_t16.FCStd'], manufacturing_files_unchanged=True,
    post_height_mm=SEAT-F, nut_ceiling_mm=P['bridge_post_ceiling_mm'], floor_thickness_mm=P['body_floor_mm'],
    bearing_screw_centre_to_floor_front_edge_mm=(-18.5)-P['stock_bearing_post_centres_z_mm'][0],
    bearing_hole_edge_ligament_mm=(-18.5)-P['stock_bearing_post_centres_z_mm'][0]-2.3,
    nominal_total_spring_N=P['spring_reference_force_N'],
    minimum_area=min(rows,key=lambda q:q['area_mm2']),
    worst_lateral_X_per_N=max(rows,key=lambda q:q['lateral_X_stress_per_N_MPa']),
    worst_lateral_Z_per_N=max(rows,key=lambda q:q['lateral_Z_stress_per_N_MPa']),
    rows=rows,
    scope='Read-only exact-solid sections and simple straight-cantilever sensitivity. No FEA, notch concentration, layer quality, unequal spring sharing, fastener preload or hot creep qualification. The 1 N transverse input is a sensitivity, not a measured operating load.',
    physical_strength_proven=False)
(HERE/'section_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
