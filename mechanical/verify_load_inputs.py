"""Regression checks for final engineering-review findings,not capacity certification."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;D=json.loads((R/'output/load_screen.json').read_text());cases={q['case']:q for q in D['cases']};j=cases['full_motor_stall_at_solid_load_bound'];n=cases['neutral']
assert abs(j['traction_N']-D['drive']['stall_torque_Nm']/.0254)<1e-9
assert j['traction_N']>n['traction_N']*1.8
assert j['front_bearing_reaction_N']>cases['solid_load_bound_not_working_setting']['front_bearing_reaction_N']
assert j['heel_screen_mm']<3
assert j['lower_eccentric_half_washer_pressure_MPa']>=2*j['lower_floor_washer_pressure_MPa']
assert j['yaw_moment_Nmm']>1700 and j['lower_screw_shear_N']>50
assert j['lower_screw_combined_load_screen_MPa']>j['lower_M4_one_bolt_MPa']
assert 0<j['plate']['eye_deflection_screen_mm']<1
assert not D['manufacturer_capacity_verified']and not D['design_capacity_signoff']
assert D['assumptions']['local_eccentric_ASA_bearing_capacity_unverified']
assert D['assumptions']['full_manufacturer_tap_depth_unverified']
print('LOAD_REVIEW_REGRESSIONS_PASS')
