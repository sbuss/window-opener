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
 'front_yoke_strip_width_mm':16.51,
 'tube_with_yoke_attachment_outside_envelope_mm':34.7,
 'bare_rear_tube_diameter_mm':27.0,
 'pulley_edge_to_yoke_center_mm':25.0,
 'front_jaw_insertion_gap_mm':5.34,
 'pulley_outside_diameter_mm':126.0,
 'yoke_height_response_raw':'61.7-8mm / 2',
 'front_lower_leg_top_below_tube_centerline_mm':26.85,
 'yoke_height_interpretation_status':'User clarified the requested top-of-lower-leg height as 26.85mm.',
 'rear_tube_station_response_raw':'90mm from lip edge',
 'clear_rear_tube_start_from_tube_side_pulley_lip_mm':90.0,
 'clear_rear_tube_length_approx_inches':12.0,
 'rear_tube_station_interpretation_status':'User confirmed 90mm starts the clear tube; it continues approximately 12 inches beyond. Not a precise cap station.',
 'pulley_edge_datum_assumption':'Tube-side outer pulley face; conversion to the pulley midplane is conditional on this interpretation.',
 'photos':[]}
for name,kind in [('PXL_20261023_215907065.jpg','yoke thickness'),('PXL_20261023_215740591.jpg','overall pulley width'),('PXL_20261023_215758489.jpg','pulley groove opening'),('PXL_20261023_215900000.jpg','yoke strip width'),('PXL_20261023_215926092.jpg','bare rear tube diameter; photo displays 27.01 mm, user reports 27 mm'),('PXL_20261023_215920186.jpg','outside envelope across attached yoke hardware')]:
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
 measured_front_jaw_insertion_gap_mm=measurements['front_jaw_insertion_gap_mm'],
 nominal_jaw_insertion_clearance_mm=round(measurements['front_jaw_insertion_gap_mm']-3.175,4),
 jaw_gap_margin_over_1mm_clearance_target_mm=round(measurements['front_jaw_insertion_gap_mm']-4.175,4),
 pulley_outside_diameter_mm=measurements['pulley_outside_diameter_mm'],
 pulley_radius_change_from_CAD_mm=round((measurements['pulley_outside_diameter_mm']-P['pulley_od'])/2,4),
 nominal_measured_pulley_roller_center_y_mm=round(-(measurements['pulley_outside_diameter_mm']/2+25.4-P['tire_nominal_compression_mm']),4),
 front_lower_leg_top_y_mm=-measurements['front_lower_leg_top_below_tube_centerline_mm'],
 front_lower_leg_bottom_y_mm=round(-measurements['front_lower_leg_top_below_tube_centerline_mm']-yoke,4),
 front_lower_jaw_bottom_y_mm=round(-measurements['front_lower_leg_top_below_tube_centerline_mm']-yoke-3.175,4),
 clear_rear_tube_start_behind_pulley_midplane_mm=round(measurements['clear_rear_tube_start_from_tube_side_pulley_lip_mm']+width/2,4),
 clear_rear_tube_approx_length_mm=round(measurements['clear_rear_tube_length_approx_inches']*25.4,4),
 T6_rear_clamp_center_inside_clear_patch_mm=round(abs(P['rear_clamp_station_z_mm'])-measurements['clear_rear_tube_start_from_tube_side_pulley_lip_mm']-width/2,4),
 yoke_width_change_from_CAD_mm=round(measurements['front_yoke_strip_width_mm']-P['existing_yoke_strip_width_mm'],4),
 bare_tube_diameter_change_from_CAD_mm=round(measurements['bare_rear_tube_diameter_mm']-P['tube_od'],4),
 conditional_yoke_station_behind_pulley_midplane_mm=round(measurements['pulley_edge_to_yoke_center_mm']+width/2,4),
 conditional_yoke_station_z_mm=round(-measurements['pulley_edge_to_yoke_center_mm']-width/2,4),
 conditional_front_station_shift_from_CAD_mm=round(-measurements['pulley_edge_to_yoke_center_mm']-width/2-P['front_capture_z_mm'],4),
 bare_tube_to_U_bolt_acceptance_inside_width_nominal_clearance_mm=round(27.9-measurements['bare_rear_tube_diameter_mm'],4),
 yoke_attachment_envelope_exceeds_U_bolt_acceptance_minimum_mm=round(measurements['tube_with_yoke_attachment_outside_envelope_mm']-27.9,4),
 limitations=['Nominal centered tire overhang is not a certified alignment tolerance: actual tire width, wheel wobble, centering error and contact patch remain unmeasured.',
 'Measured 5.34mm jaw insertion gap clears nominal 3.175mm sheet by 2.165mm; actual insertion path, paint, burrs and sheet tolerance still govern assembly.',
 'Nominal screw projection assumes both jaws close flat against the measured leg and all threads seat correctly; no new physical grip/strength test is asserted.',
 'Front leg top is 26.85mm below tube center; clear rear patch starts 90mm from the lip and extends about 12 inches. Orthogonal tube diameter, usable flat front contact length, pulley runout and swept clearances remain unverified.',
 'The approximately 12-inch clear section exceeds the old photo-estimated tube length; old cap/swivel context and new approximate end are not measured endpoint geometry.',
 'The 34.7mm dimension is treated as the local outside envelope over attached hardware, not the diameter at the rear clamp. Do not place the selected rear U-bolt over that enlarged region.',
 'The 36.81mm front station assumes the 25mm distance starts at the tube-side outer pulley face; user supplied no photo of this length measurement. Confirm datum before geometry changes.',
 'Released T6 mesh/native still use 22.225mm pulley width and 4mm yoke thickness. Do not treat their checks or saved supplier cart as approval of the newly measured site.'],
 geometry_regenerated=False,physical_validation=False)
assert projection>0 and report['yoke_within_previously_screened_3_to_5mm_range']
assert abs(report['centered_tire_overhang_each_side_mm']-.89)<1e-9
assert report['jaw_gap_margin_over_1mm_clearance_target_mm']>0
assert abs(report['nominal_measured_pulley_roller_center_y_mm']+88.05)<1e-9
assert abs(report['T6_rear_clamp_center_inside_clear_patch_mm']-46.69)<1e-9
assert report['native_sha256']=='1cd1d52622c8355c2dbab71cb1e31216213ce92d7c79b0e687744c80af9fe8aa'
(OUT/'fit_delta.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
