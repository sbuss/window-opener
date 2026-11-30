"""Speed/power requirements; no motor substitution or CAD generation."""
from pathlib import Path
import json, math

R=Path(__file__).resolve().parent
p=json.loads((R/'requirements.json').read_text())
turns=p['pulley_turns_estimate'][1]
ratio=p['drive_wheel_diameter_mm']/p['pulley_diameter_mm']
force=p['pull_lbf_provisional_upper_bound']*4.4482216152605
torque=force*p['drive_wheel_diameter_mm']/2000
times=p['desired_stroke_seconds']
measurements=json.loads((R/'force_measurements.json').read_text())['measurements']
clear=[m for m in measurements if m['measurement_classification']=='clear_travel_breakaway']
running=[m for m in measurements if m['measurement_classification']=='clear_travel_running']
cases=[]
for seconds in sorted(times,reverse=True):
    rpm=turns*60/seconds/ratio
    cases.append(dict(stroke_seconds=seconds,pulley_rpm=turns*60/seconds,
        motor_rpm_under_load=rpm,shaft_output_power_W_at_provisional_10lbf=torque*rpm*2*math.pi/60))
out=dict(updated=p['updated'],pulley_turns=turns,endpoint_status=p['opening_endpoint_status'],
    stroke_time_is_hard_limit=p['stroke_time_is_hard_limit'],
    stroke_time_acceptance_basis=p['stroke_time_acceptance_basis'],
    motor_torque_Nm_at_provisional_10lbf=torque,
    minimum_normal_N_mu0p4_at_provisional_10lbf=force/.4,
    force_confirmed=False,force_confirmed_scope='The provisional 10lbf load is not a measured whole-stroke force.',
    force_measurement_available=p['turning_force_measured'],force_envelope_complete=p['force_envelope_complete'],
    normal_operating_force_confirmed=p['normal_operating_force_measured'],
    normal_force_basis_status=p['normal_force_basis_status'],
    clear_travel_breakaway=[dict(id=m['id'],force_N=m['accepted_net_turning_force_N'],
        force_lbf=m['accepted_net_turning_force_lbf'],motor_start_torque_Nm=m['motor_start_torque_Nm_at_current_tire'],
        running_force_measured=False,volume_basis=m['differential_volume_basis']) for m in clear],
    clear_travel_running=[dict(id=m['id'],force_N_reference=m['reference_net_turning_force_N'],
        force_lbf_reference=m['reference_net_turning_force_lbf'],motor_running_torque_Nm_reference=m['reference_motor_running_torque_Nm'],
        relation=m['force_relation_to_reference'],reference_is_measured_upper_bound=False,
        full_stroke_verified=m['full_stroke_running_force_verified'],volume_basis=m['differential_volume_basis']) for m in running],
    power_case_interpretation=p['design_load_basis'],
    temperature_estimated_peak_F=p['temperature_estimated_peak_F'],
    cases=cases,shaft_work_J_at_provisional_10lbf=torque*2*math.pi*turns/ratio,
    electrical_input_power_not_yet_sized=True,new_drivetrain_released=False)
(R/'calculations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
