"""Record user measurements and screen their effect without altering released CAD."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];OUT=Path(__file__).resolve().parent
P=json.loads((ROOT/'revisions/rev-t6-hinge-slots/cad/parameters.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
measurements={
 'date':'2026-10-23',
 'source':'User-reported digital caliper measurements and supplied photos; instrument accuracy and repeatability not specified.',
 'front_yoke_lower_leg_thickness_mm':4.48,
 'pulley_overall_width_mm':23.62,
 'pulley_clear_groove_width_mm':9.93,
 'photos':[]}
for name,kind in [('PXL_20261023_215907065.jpg','yoke thickness'),('PXL_20261023_215740591.jpg','overall pulley width'),('PXL_20261023_215758489.jpg','pulley groove opening')]:
 p=Path('/Users/sbuss/Downloads/Photos-1-001 (7)')/name
 measurements['photos'].append(dict(path=str(p),dimension=kind,sha256=sha(p) if p.exists() else None))
(OUT/'measurements.json').write_text(json.dumps(measurements,indent=2)+'\n')
yoke=measurements['front_yoke_lower_leg_thickness_mm'];width=measurements['pulley_overall_width_mm'];groove=measurements['pulley_clear_groove_width_mm']
tire_width=25.4
# M4 flat head length includes its head; finish washer is in addition to two jaws.
stack=dict(screw_overall_length_mm=20,front_jaw_mm=3.175,keeper_mm=3.175,old_yoke_mm=yoke,finish_washer_height_mm=2.5,nut_height_mm=3.2)
projection=stack['screw_overall_length_mm']-sum(v for k,v in stack.items() if k!='screw_overall_length_mm')
report=dict(
 baseline='T6; native and exports intentionally unchanged pending remaining site dimensions',
 native_sha256=sha(ROOT/'revisions/rev-t6-hinge-slots/cad/transom_hybrid_rev_t6.FCStd'),
 yoke_change_from_CAD_mm=yoke-P['existing_yoke_strip_thickness_mm'],
 yoke_within_previously_screened_3_to_5mm_range=3<=yoke<=5,
 front_M4_nominal_stack=stack,front_M4_nominal_projection_beyond_nut_mm=round(projection,4),
 front_keeper_and_nut_required_separation_change_mm=round(yoke-P['existing_yoke_strip_thickness_mm'],4),
 pulley_width_change_from_CAD_mm=round(width-P['pulley_width'],4),
 tire_nominal_width_mm=tire_width,
 centered_tire_overhang_each_side_mm=round((tire_width-width)/2,4),
 previous_centered_overhang_each_side_mm=round((tire_width-P['pulley_width'])/2,4),
 nominal_total_tire_overhang_mm=round(tire_width-width,4),
 tire_can_enter_groove=False,tire_width_minus_groove_mm=round(tire_width-groove,4),
 front_jaw_insertion_gap_target_mm=4.175,
 measured_front_jaw_insertion_gap_mm=None,
 limitations=['Nominal centered tire overhang is not a certified alignment tolerance: actual tire width, wheel wobble, centering error and contact patch remain unmeasured.',
 'Groove opening is not the separate clearance above the lower yoke leg; that installation gap remains unknown.',
 'Nominal screw projection assumes both jaws close flat against the measured leg and all threads seat correctly; no new physical grip/strength test is asserted.',
 'Pulley OD, runout, rear tube OD/roundness and usable clamp patch, attachment stations/heights and swept site clearances remain unresolved.',
 'Released T6 mesh/native still use 22.225mm pulley width and 4mm yoke thickness. Do not treat their checks or saved supplier cart as approval of the newly measured site.'],
 geometry_regenerated=False,physical_validation=False)
assert projection>0 and report['yoke_within_previously_screened_3_to_5mm_range']
assert abs(report['centered_tire_overhang_each_side_mm']-.89)<1e-9
assert report['native_sha256']=='1cd1d52622c8355c2dbab71cb1e31216213ce92d7c79b0e687744c80af9fe8aa'
(OUT/'fit_delta.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
