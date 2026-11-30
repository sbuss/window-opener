"""Targeted read-only native interface checks for purchasing alternatives.

The checked T7 model remains intact. Its National U-bolt has matching mounting
dimensions; its larger conduit body remains a conservative display envelope.
The new internal locknut/thread envelope is checked separately below.
"""
from pathlib import Path
import hashlib, json, math, sys
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A, Part

R = Path(__file__).resolve().parent
ROOT = R.parents[1]
T7 = ROOT / 'revisions/rev-t7-measured-fit'
sys.path.insert(0, str(ROOT / 'revisions/rev-f-direct/cad'))
from kinematics import solve
P = json.loads((T7 / 'cad/parameters.json').read_text())
S = json.loads((ROOT / 'research/site-measurements-2026-10-23/measurements.json').read_text())
native = T7 / 'cad/transom_hybrid_rev_t7.FCStd'
digest = hashlib.sha256(native.read_bytes()).hexdigest()
doc = A.openDocument(str(native))
pose = solve(P, P['nominal_crank_angle_deg'])
a = A.Vector(*pose['A'])
rt = A.Rotation(A.Vector(1, 0, 0), pose['housing_angle_deg'])
nom = A.Placement(a - rt.multVec(a), rt)
parts = {}
for obj in doc.Objects:
    if 'Role' not in obj.PropertiesList:
        continue
    shape = obj.Shape.copy()
    if obj.Role in ('housing','adapter','follower','spring'):
        shape.Placement = nom.inverse().multiply(shape.Placement)
    parts[obj.Label.replace(' ', '_')] = shape

keeper = parts['Front_capture_keeper'].BoundBox
yoke = parts['Existing_cover_flange_-1']
flats = [f for f in yoke.Faces if f.BoundBox.YLength < 1e-6 and abs(f.BoundBox.YMin + 26.85) < 1e-5]
flat = max(flats, key=lambda f: f.Area).BoundBox
front = dict(measured_flat_length_mm=S['front_yoke_lower_leg_usable_flat_length_mm'],
    modeled_flat_length_mm=flat.ZLength, keeper_length_mm=keeper.ZLength,
    total_spare_length_mm=S['front_yoke_lower_leg_usable_flat_length_mm'] - keeper.ZLength,
    modeled_end_margins_mm=[keeper.ZMin-flat.ZMin, flat.ZMax-keeper.ZMax],
    nominal_contact_area_mm2=S['front_yoke_strip_width_mm']*keeper.ZLength)

# McMaster 8896T104: 1.125 inch ID, 1.375 inch centers, 2 inch inside
# crown-to-tip height and 1 inch threaded ends. Thread major diameter 1/4 inch.
# Its 0.213 inch shank is smaller than the conservative 1/4 inch T7 witness.
tip = P['tube_od']/2 - 2*25.4
thread_start = tip + 25.4
nuts = [shape.BoundBox for name,shape in parts.items() if name.startswith('Rear_U_nut_')]
assert len(nuts) == 2
rear = dict(sku='8896T104', centers_mm=1.375*25.4, maximum_thread_diameter_mm=.25*25.4,
    shank_diameter_mm=.213*25.4, inner_crown_to_tip_mm=2*25.4,
    tip_y_mm=tip, thread_start_y_mm=thread_start,
    nut_y_ranges_mm=[[n.YMin,n.YMax] for n in nuts],
    projection_past_nuts_mm=[n.YMin-tip for n in nuts],
    hole_diameter_mm=7.5, hole_spacing_mm=34.925,
    native_tip_y_mm=parts['Rear_U_bolt'].BoundBox.YMin,
    note='Catalog interface check. McMaster 2 inch inside height matches T7; National 2.25 inch is an outside-height convention. T7 uses conservative quarter-inch shanks; McMaster rolled-thread shanks are smaller. Supplier bend details and included nuts require receipt inspection.')

# 6963T93 drawing: .79 inch maximum body diameter, 1.46 inch overall,
# .45 inch threaded length. 7877N128 drawing: M16x1.5, 22 AF, 5 thick.
# No extra external gasket is included in this stack; no enclosure IP claim.
conduit = dict(fitting='6963T93', locknut='7877N128', conduit='6959T25',
    port_mm=P['conduit_port_hole_mm'], body_diameter_mm=.79*25.4,
    body_clearance_diameter_mm=P['conduit_shell_clearance_diameter_mm'],
    overall_length_mm=1.46*25.4, thread_length_mm=.45*25.4,
    wall_thickness_mm=P['conduit_local_wall_mm'], nut_thickness_mm=5,
    thread_projection_mm=.45*25.4-P['conduit_local_wall_mm']-5,
    conduit_ID_mm=.39*25.4, conduit_OD_mm=.51*25.4,
    min_bend_radius_mm=25.4, fitting_and_conduit_max_temp_C=(245-32)*5/9,
    note='Smaller replacement fits the existing 16.5 mm entry and 27 mm cover clearance. Catalog drawing bounds only; no gasket/IP rating or physical flex-force qualification claimed.')
# Circular bounding witnesses include the nut corners, not just across-flats.
cx,cy=P['gland_center_xy_mm'];outer=P['conduit_mount_rear_z_mm'];inner=outer+P['conduit_local_wall_mm']
axis=A.Vector(0,0,1)
def annulus(rad,length,z,bore):
    return Part.makeCylinder(rad,length,A.Vector(cx,cy,z),axis).cut(Part.makeCylinder(bore,length,A.Vector(cx,cy,z),axis))
body=annulus(conduit['body_diameter_mm']/2,conduit['overall_length_mm']-conduit['thread_length_mm'],outer-(conduit['overall_length_mm']-conduit['thread_length_mm']),4.5)
thread=annulus(8,conduit['thread_length_mm'],outer,4.5)
nut=annulus(22/(2*math.cos(math.pi/6)),5,inner,8.001)
witnesses={'body':body,'thread':thread,'nut_corner_envelope':nut}
interferences=[]
for name,shape in parts.items():
    if name.startswith('Conduit_'):
        continue
    for label,w in witnesses.items():
        if not w.BoundBox.intersect(shape.BoundBox):
            continue
        volume=w.common(shape).Volume
        if volume>.05:
            interferences.append(dict(witness=label,part=name,volume_mm3=volume))
conduit['nominal_interface_interferences']=interferences
conduit['thread_tip_to_motor_axial_gap_mm']=parts['GM37_motor_envelope'].BoundBox.ZMin-(outer+conduit['thread_length_mm'])
checks = dict(measured_front_flat_matches_existing_geometry=abs(flat.ZLength-28)<1e-5,
    keeper_fits_measured_land=front['total_spare_length_mm']>=6-1e-5,
    keeper_inside_modeled_flat=min(front['modeled_end_margins_mm'])>.99,
    rear_hole_centers_match=abs(rear['centers_mm']-rear['hole_spacing_mm'])<1e-6,
    rear_threads_clear_holes=rear['hole_diameter_mm']-rear['maximum_thread_diameter_mm']>1.1,
    rear_tip_matches_existing_model=abs(rear['native_tip_y_mm']-tip)<1e-5,
    rear_nuts_fully_on_thread=all(tip < n.YMin < n.YMax < thread_start for n in nuts),
    rear_full_thread_projects_past_nuts=min(rear['projection_past_nuts_mm'])>1.27,
    M16_body_fits_cover=conduit['body_clearance_diameter_mm']-conduit['body_diameter_mm']>6.9,
    M16_port_clearance=conduit['port_mm']>=16.5,
    M16_full_nut_plus_projection=conduit['thread_projection_mm']>1.5,
    M16_new_internal_envelope_clear=not interferences,
    unchanged_native=hashlib.sha256(native.read_bytes()).hexdigest()==digest)
report = dict(date='2026-10-23', native_sha256=digest, checks=checks,
    pass_all=all(checks.values()), front_keeper=front, rear_U_bolt=rear,
    conduit=conduit, physical_validation=False)
(R/'purchase_fit_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
assert report['pass_all']
