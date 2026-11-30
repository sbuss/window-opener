"""Explicit changed motor interfaces and immutable fabrication equality."""
from pathlib import Path
import json,hashlib,math
source=Path(__file__).with_name('check_mount_alignment.py').read_text();exec(source[:source.index("F=P['floor_inside_y_mm']")])
F=P['floor_inside_y_mm'];CY=P['roller_center_y_mm'];motor=parts['PM37_motor_envelope'];shaft=parts['PM37_output_shaft'];clamp=parts['Motor_clamp_37'];coupler=parts['Flexible_6_to_6_coupler']
assert abs(shaft.BoundBox.ZMax+54.35)<1e-6
assert abs(shaft.BoundBox.ZLength-16)<1e-6
assert abs(P['gearbox_face_z_mm']+22-shaft.BoundBox.ZMax)<1e-6
assert abs(CY-F-(24+10-7))<1e-6
assert all(q['thread_insertion_mm']+.5<6 for q in P['drive_mount_stacks'])
rows=[]
for n in ('S_metal_base','S_printed_left_half','S_printed_right_half','Front_drawbolt','Front_compression_spring','Stock_bearing_cartridge'):
 other=parts[n];distance=motor.distToShape(other)[0];overlap=motor.common(other).Volume if motor.BoundBox.intersect(other.BoundBox) else 0
 assert overlap<.001,(n,overlap)
 rows.append(dict(part=n,nominal_motor_distance_mm=distance,overlap_mm3=overlap))
files=[];old=ROOT/'revisions/rev-t8-compact-drive'
for folder in ('machining','sendcutsend','print'):
 for f in (old/folder).iterdir():
  if f.suffix not in ('.step','.dxf','.stl'):continue
  a=hashlib.sha256(f.read_bytes()).hexdigest();b=hashlib.sha256((R/folder/f.name).read_bytes()).hexdigest();
  changed=folder in ('machining','sendcutsend') and f.name in ('S01_base.step','S01_base_finished_reference.step','S01_base_flat_reference.step','S01_base_0p187_5052.dxf')
  if changed:assert a!=b
  else:assert a==b
  files.append(dict(file=str(Path(folder)/f.name),baseline_sha256=a,current_sha256=b,changed=changed))
report=dict(pass_all=True,native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t9.FCStd').read_bytes()).hexdigest(),old_native_preserved=hashlib.sha256((old/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest()=='965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8',shaft_tip_z_mm=shaft.BoundBox.ZMax,shaft_exposed_mm=16,motor_face_z_mm=P['gearbox_face_z_mm'],boss_length_mm=6,boss_to_coupler_rear_mm=(-66.85)-(P['gearbox_face_z_mm']+6),motor_insertion_mm=12.5,axle_insertion_mm=11,shaft_end_gap_mm=1.5,body_axis_offset_mm=7,body_mount_stack_mm=[24,10],output_height_above_floor_mm=27,motor_clearance=rows,custom_geometry_comparison=files,manufactured_alignment_proven=False,physical_validation=False)
(R/'output/value_interface_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
