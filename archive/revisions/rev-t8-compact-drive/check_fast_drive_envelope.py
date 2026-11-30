"""Current-native motor/body/shaft/lug interface dimensions; no invented wire harness."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
source=(R/'check_mount_alignment.py').read_text();exec(source[:source.index("F=P['floor_inside_y_mm']")])
motor=parts['HD32_motor_envelope'];shaft=parts['HD32_output_shaft'];base=parts['S_metal_base'];clamp=parts['Motor_clamp_32'];CY=P['roller_center_y_mm']
rear_inner=P['body_rear_z_mm']+P['base_thickness_mm'];lug_rear=motor.BoundBox.ZMin
rear_gap=lug_rear-rear_inner;floor_gap=(CY-19)-P['floor_inside_y_mm'];gearface=-73.55
clamp_z=[clamp.BoundBox.ZMin,clamp.BoundBox.ZMax];gearbox_z=[gearface-28.5,gearface]
assert rear_gap>10.5 and floor_gap>7.5
assert gearbox_z[0]<clamp_z[0]<clamp_z[1]<gearbox_z[1]
assert abs(shaft.BoundBox.ZLength-16.2)<1e-5
flats=[f for f in shaft.Faces if f.BoundBox.YLength<1e-6 and f.BoundBox.ZLength>1]
assert len(flats)==1 and abs(flats[0].BoundBox.ZLength-12)<1e-5
assert abs(shaft.BoundBox.ZMax-gearface-19.2)<1e-5
assert abs(P['coupling_axle_insertion_mm']-11)<1e-6
assert abs(P['coupling_shaft_gap_mm']-1.5)<1e-6
assert abs(P['rear_clamp_station_z_mm']-(-163.5))<1e-5
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest(),pass_all=True,motor_lug_to_rear_inner_wall_mm=rear_gap,can_to_floor_mm=floor_gap,gearbox_axial_bounds_mm=gearbox_z,clamp_axial_bounds_mm=clamp_z,motor_shaft_exposed_length_mm=shaft.BoundBox.ZLength,motor_shaft_flat_length_mm=flats[0].BoundBox.ZLength,motor_tip_from_gear_face_mm=19.2,motor_coupler_insertion_mm=12.5,axle_coupler_insertion_mm=11,shaft_end_gap_mm=1.5,rear_clamp_inside_clear_tube_by_mm=abs(P['rear_clamp_station_z_mm']-P['clear_rear_tube_start_z_mm']),wire_harness_modeled=False,wire_note='Solder wires sideways at rear lugs and route into rear fitting without rubbing; actual wire bend radius/strain relief needs assembly dry-fit. The motor lug envelope is modeled; no false full-harness clearance proof.',physical_validation=False)
(R/'output/fast_drive_envelope_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
