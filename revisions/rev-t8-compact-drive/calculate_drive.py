"""Traceable force/torque/work, motor sensitivities and whole-motor heat balance.
Pass means numerical consistency; it does not qualify the assembled mechanism.
"""
from pathlib import Path
import math,json,hashlib
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
S=json.loads((ROOT/'research/site-measurements-2026-10-23/measurements.json').read_text())
F=json.loads((ROOT/'research/fast-drive-2026-10-23/force_measurements.json').read_text())
P=json.loads((R/'cad/parameters.json').read_text())
by={q['id']:q for q in F['measurements']};g=9.80665
Rp=S['pulley_outside_diameter_mm']/2000;Rw=.0508/2;turns=49
rated=3.2*g/100;stall=22*g/100
measurements=[]
for q in F['measurements']:
 litres=q.get('differential_water_litres',q.get('differential_water_litres_reference'))
 force=litres*g;pulley_torque=force*Rp;wheel_torque=pulley_torque/Rp*Rw
 prior=q.get('motor_start_torque_Nm_at_current_tire',q.get('reference_motor_running_torque_Nm'))
 assert abs(wheel_torque-prior)<1e-10,q['id']
 measurements.append(dict(id=q['id'],litres_difference=litres,force_N=force,pulley_torque_Nm_outer_radius=pulley_torque,motor_torque_Nm_no_added_loss=wheel_torque,normal_operation=q['represents_normal_operating_force'],volume_basis_confirmed=q['differential_volume_confirmed']))
start=by['opening_breakaway_near_closed_clear_03']['differential_water_litres']*g
tr=g*Rw;ts=start*Rw
# Two independent routes through the ratio and work must agree.
ratio=Rp/Rw;roller_revs=turns*ratio
rope_work=g*(2*math.pi*Rp*turns);shaft_work=tr*2*math.pi*roller_revs
assert abs(rope_work-shaft_work)<1e-10
assert abs((start*Rp)/ratio-ts)<1e-12
# Source points: maximum no-load0.52A,rated2A and max-stall20A at min-stall22kgf.cm.
# Endpoints are separate catalog limits,not a measured correlated motor curve.
def local_current(t):return .52+(2-.52)*t/rated
def cross_current(t):return .52+(20-.52)*t/stall
wire_pair_40ft=40*4.016/1000*(1+.00393*40)
# Explicit installation allowance:6ft extra16AWG plus0.05ohm driver/fuse/connectors.
# Neither is an independently guaranteed production maximum.
path_R=wire_pair_40ft*46/40+.05
cases=[]
def case(name,litres,eff=1.,rope_r=Rp,wheel_r=Rw,supply=12.,low=False,cross=False):
 force=litres*g;tp=force*rope_r;surface=tp/Rp;torque=surface*wheel_r/eff
 current=cross_current(torque) if cross else local_current(torque)
 vm=supply-current*path_R
 n0,nr=(393.,350.) if low else (437.,389.)
 # First-order DC motor law: voltage changes intercept;torque changes speed drop.
 rpm=n0*vm/12-(n0-nr)*torque/rated
 seconds=turns*60/(rpm*wheel_r/Rp)
 pshaft=torque*rpm*2*math.pi/60;pin=vm*current;loss=pin-pshaft
 assert vm>6 and rpm>0 and loss>0
 row=dict(name=name,litres_difference=litres,rope_effective_radius_mm=rope_r*1000,tire_rolling_radius_mm=wheel_r*1000,external_drive_efficiency_assumption=eff,required_motor_torque_Nm=torque,rated_torque_margin_pct=(rated/torque-1)*100,current_A=current,current_model='cross-bound sensitivity' if cross else 'local-rated interpolation',motor_voltage_V=vm,motor_RPM=rpm,steady_stroke_seconds=seconds,motor_input_W=pin,shaft_output_W=pshaft,total_motor_loss_W=loss,within_catalog_rated_torque=torque<=rated)
 cases.append(row);return row
nom=case('1L reference,outer rope radius,nominal motor',1.)
loaded=case('1L,0.35mm geometric tire compression',1.,wheel_r=Rw-.00035)
case('1.1L,5percent external loss',1.1,.95)
case('1.2L,10percent external loss',1.2,.90)
case('1L,54mm illustrative groove radius',1.,rope_r=.054)
case('1L,60mm illustrative groove radius',1.,rope_r=.060)
low=case('1L,low catalog speeds/11.4V/cross current',1.,wheel_r=Rw-.00035,supply=11.4,low=True,cross=True)
case('1.2L,10percent loss,low speeds/11.4V/cross current',1.2,.90,wheel_r=Rw-.00035,supply=11.4,low=True,cross=True)
minnormal=json.loads((R/'output/load_checks.json').read_text())['operating_normal_range_N'][0]
mu=start/minnormal
# At startup current chopping makes Vin*I an upper input estimate,not coil power.
start_energy_upper=12.6*8.5*.5
heat=[]
for row in (nom,max(cases,key=lambda q:q['total_motor_loss_W'])):
 energy=row['total_motor_loss_W']*30+start_energy_upper
 heat.append(dict(case=row['name'],motor_loss_W=row['total_motor_loss_W'],duration_s=30,startup_energy_upper_J=start_energy_upper,total_energy_J=energy,uniform_bulk_rise_C_at_assumed_211g=energy/(.211*450),uniform_bulk_rise_C_at_catalog_330g=energy/(.330*450),not_a_winding_hotspot_upper_bound=True))
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest(),audit_revision='T8.1',pass_all=True,scope='Arithmetic,units,energy identities and explicit sensitivities;not motor/traction/hot duty qualification',pulley_turns_reference=turns,pulley_outside_radius_mm=Rp*1000,tire_unloaded_radius_mm=Rw*1000,ratio_motor_revs_per_pulley_rev=ratio,motor_revolutions_per_49_pulley_turns=roller_revs,measurements=measurements,normal_start_force_N=start,normal_start_tire_torque_Nm=ts,running_force_reference_N=g,running_reference_is_upper_bound=False,running_tire_torque_Nm=tr,rated_motor_torque_Nm=rated,starting_torque_over_rated_ratio=ts/rated,starting_torque_below_gearbox_rated_tolerance=ts<10*g/100,running_reference_torque_reserve=rated/tr,opening_start_current_A_local_estimate=local_current(ts),opening_start_current_A_cross_bound_sensitivity=cross_current(ts),current_limit_nominal_A=8,current_limit_is_precise=False,running_current_A_local_estimate=local_current(tr),wire_pair_resistance_60C_ohm=wire_pair_40ft,installation_path_resistance_sensitivity_ohm=path_R,extra_conductor_length_allowance_ft=6,extra_contacts_driver_resistance_allowance_ohm=.05,nominal_motor_RPM_at_reference=nom['motor_RPM'],nominal_stroke_s=nom['steady_stroke_seconds'],low_voltage_low_speed_sensitivity_s=low['steady_stroke_seconds'],speed_model_correction='Voltage scales no-load intercept,not both intercept and torque drop',cases=cases,goal_seconds=[10,15],goal_is_hard_limit=False,mechanical_work_reference_J=rope_work,independent_motor_work_J=shaft_work,minimum_normal_N=minnormal,minimum_friction_coefficient_no_reserve=mu,traction_proven=False,published_motor_ambient_max_C=60,room_peak_140F_is_60C=True,thermal_sensitivity=dict(energy_balance_cases=heat,includes_no_load_brush_gear_and_winding_losses=True,old_160p8J_winding_only_is_not_total_heat=True,heat_capacity_J_kgK_assumed=450,catalog_mass_g=330,conservative_participating_mass_g=211,driver_location='shaded wall box',supply_full_output_100VAC_max_ambient_C=40,initial_commission_max_case_and_air_C=55,no_140F_whole_device_qualification=True),limits_need_measured_stopping_margin=True,motor_selection='Retain437RPM for attended short-stroke prototype;continuous worst-stroke load and thermal qualification not established',physical_validation=False)
assert abs(tr-.24908891)<1e-10 and abs(ts-.74726673)<1e-10
assert abs(roller_revs-121.53543307086615)<1e-9
assert abs(nom['required_motor_torque_Nm']-rated/1.259842519685)<1e-10
assert cross_current(stall)==20 and local_current(rated)==2
assert tr<rated and ts<10*g/100 and report['opening_start_current_A_cross_bound_sensitivity']<8.5
(R/'output/drive_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('normal_start_tire_torque_Nm','running_tire_torque_Nm','rated_motor_torque_Nm','opening_start_current_A_local_estimate','opening_start_current_A_cross_bound_sensitivity','nominal_stroke_s','low_voltage_low_speed_sensitivity_s')},indent=2))
for row in cases:print(row['name'],round(row['rated_torque_margin_pct'],2),round(row['steady_stroke_seconds'],2))
print('Total heat cases',heat)
