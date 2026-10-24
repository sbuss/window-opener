from pathlib import Path
import math,json,hashlib
R=Path(__file__).resolve().parent
pulley=.126;tire=.0508;turns=49;g=9.80665
start=3*g;running=g;torque=start*tire/2;tr=running*tire/2
rated=3.2*.0980665;stall=22*.0980665
current=.52+(2-.52)*tr/rated;start_current=.52+(2-.52)*torque/rated
conservative_start=.52+20*torque/stall
r20=40*4.016/1000;r60=r20*(1+.00393*40)
voltage=12-current*r60
rpm=(437-(437-389)*tr/rated)*voltage/12
# Speed slope near no-load/rated point only;do not extrapolate to stalled torque as a guaranteed curve.
time=turns*60/(rpm*tire/pulley)
slowrpm=(393-(437-389)*1.15*tr/rated)*(11.4-2.83*r60)/12
slowtime=turns*60/(slowrpm*tire/pulley)
minnormal=json.loads((R/'output/load_checks.json').read_text())['operating_normal_range_N'][0]
mu=start/minnormal
copper_running=current**2*.6
loss_energy_30s=2.83**2*.6*30+conservative_start**2*.6*.5
# Conservative assumed participating mass;catalog assembled motor mass323g.
thermal_capacity=.211*450
bulk_rise=loss_energy_30s/thermal_capacity
solar_white=600*.017*.3;solar_dark=600*.017*.9;ua=5*.05
cases=[]
for room in (38,45,50,60):cases.append(dict(room_C=room,white_solar_only_rise_C=solar_white/ua,estimated_white_air_C=room+solar_white/ua,dark_solar_only_rise_C=solar_dark/ua))
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest(),pass_all=True,pulley_turns_reference=turns,normal_start_force_N=start,normal_start_tire_torque_Nm=torque,running_force_reference_N=running,running_reference_is_upper_bound=False,running_tire_torque_Nm=tr,rated_motor_torque_Nm=rated,running_reference_torque_reserve=rated/tr,opening_start_current_A_local_estimate=start_current,opening_start_current_A_cross_bound_sensitivity=conservative_start,running_current_A_local_estimate=current,wire_pair_resistance_60C_ohm=r60,nominal_motor_RPM_at_reference=rpm,nominal_stroke_s=time,low_voltage_low_speed_sensitivity_s=slowtime,goal_seconds=[10,15],goal_is_hard_limit=False,minimum_normal_N=minnormal,minimum_friction_coefficient_no_reserve=mu,traction_proven=False,published_motor_ambient_max_C=60,room_peak_140F_is_60C=True,thermal_sensitivity=dict(energy_for_30s_run_plus_half_second_start_J=loss_energy_30s,whole_motor_heat_capacity_assumed_J_K=thermal_capacity,uniform_bulk_rise_C=bulk_rise,if_only_20_percent_mass_participates_rise_C=bulk_rise/.2,model_is_not_hotspot_upper_bound=True,solar_cases=cases,solar_assumptions='600W/m2 transmitted irradiance,0.017m2 projected area,absorptivity0.3 white/0.9 dark,h5W/m2K on0.05m2;not measured',driver_location='shaded wall box',supply_full_output_100VAC_max_ambient_C=40,initial_commission_max_case_and_air_C=55,no_140F_whole_device_qualification=True),limits_need_measured_stopping_margin=True,physical_validation=False)
assert tr<rated and torque<10*.0980665
assert conservative_start<8.5 and current<2
assert 17<time<23 and slowtime<25
assert mu<.42
assert r60*8.5<2 and loss_energy_30s<200
(R/'output/drive_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
