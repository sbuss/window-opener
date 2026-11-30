"""Traceable VE2 motor/electrical/load/heat screen; calculations are not a hot-duty certification."""
from pathlib import Path
import json,math,hashlib
R=Path(__file__).resolve().parent;ROOT=R.parents[1];g=9.80665;rp=.063;rw=.0254;rev=49*rp/rw;stall=14*g/100;I0=.2;Is=5.5
wire=46*4.016/1000*(1+.00393*40);cases=[]
def screen(name,L,eff=1,Vs=12,driver_R=.2,motor_winding_C=25,wheel_r=rw,speed_factor=1):
 T=L*g*wheel_r/eff;I=I0+(Is-I0)*T/stall
 vm=Vs-I*(wire+.05+driver_R);copper=1+.00393*(motor_winding_C-25)
 # Solve zero-speed torque with the extra cable/driver drop at the
 # capacity current, rather than reusing voltage at the required load.
 series_R=wire+.05+driver_R
 supply_limited_T=stall*(Vs-I0*series_R)/(12*copper+(Is-I0)*series_R)
 current_limited_T=stall*(4.4-I0)/(Is-I0)
 available_stall=min(supply_limited_T,current_limited_T,25*g/100)
 low_limit_T=min(supply_limited_T,stall*(3.96-I0)/(Is-I0),25*g/100)
 rpm=330*speed_factor*(vm/12-copper*T/stall)
 seconds=49*rp/wheel_r*60/rpm if rpm>0 else None
 loss=vm*I-T*rpm*2*math.pi/60
 assert loss>0
 d=dict(name=name,litres=L,efficiency=eff,required_torque_Nm=T,current_A=I,supply_V=Vs,motor_V=vm,driver_path_R_ohm=driver_R,motor_winding_C=motor_winding_C,available_breakaway_torque_Nm=available_stall,supply_limited_zero_speed_torque_Nm=supply_limited_T,current_limited_torque_Nm=current_limited_T,current_limit_10percent_low_reserve_pct=(low_limit_T/T-1)*100,capacity_limiting_factor='current limit' if current_limited_T<supply_limited_T else 'supply and hot winding',stall_torque_reserve_pct=(available_stall/T-1)*100,motor_RPM=rpm,steady_stroke_s=seconds,motor_loss_W=loss,below_general_25pct_stall_current=I<=.25*Is)

 if 'breakaway' in name:
  d['steady_stroke_s']=None;d['speed_at_breakaway_load_RPM']=rpm;d['not_a_whole_stroke_load']=True
 cases.append(d);return d
nom=screen('1L running reference',1)
screen('1.1L and5percent external loss',1.1,.95)
screen('1.2L and10percent external loss',1.2,.90)
screen('Low supply,hot wire,hot winding,1.1L5percent loss',1.1,.95,11.64,.4,80,rw-.00035,.95)
start=screen('3L opening breakaway',3)
start_loss=screen('3L breakaway plus10percent external loss',3,.90)
hotstart=screen('3L breakaway plus10percent loss,low voltage/hot winding',3,.90,11.64,.4,80)
assert hotstart['stall_torque_reserve_pct']>0 and hotstart['current_A']<4.4
assert start['current_A']<4.4*.85 and nom['current_A']<1.375
# Independently check that capacity respects both the current ceiling and
# the zero-speed voltage equation, and reaches at least one limiting bound.
for q in (start,start_loss,hotstart):
 capacity=q['available_breakaway_torque_Nm']
 capacity_I=I0+(Is-I0)*capacity/stall
 capacity_V=q['supply_V']-capacity_I*(wire+.05+q['driver_path_R_ohm'])
 needed_zero_speed_V=12*(1+.00393*(q['motor_winding_C']-25))*capacity/stall
 assert capacity_I<=4.4+1e-9 and capacity_V>=needed_zero_speed_V-1e-9
 assert min(abs(capacity_I-4.4),abs(capacity_V-needed_zero_speed_V))<1e-8
assert all(q['motor_RPM']>0 for q in cases)
heat=[]
for q in cases[:4]:
 duration=max(35,q['steady_stroke_s']);energy=q['motor_loss_W']*duration+12.36*4.84*.5
 heat.append(dict(case=q['name'],stroke_s=duration,total_loss_and_start_upper_J=energy,uniform_bulk_rise_C=energy/(.185*450),bulk_not_winding_hotspot_bound=True))
#Driver R=.4ohm conservative operating sensitivity,not a promised maximum.
driver_energy=.4*1.375**2*35+.4*3.405**2*.5
source=ROOT/'research/fast-drive-2026-10-23/force_measurements.json'
report=dict(revision='T9/VE2',native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t9.FCStd').read_bytes()).hexdigest(),force_source=str(source.relative_to(ROOT)),pass_all=True,physical_validation=False,normal_start_force_N=3*g,normal_start_torque_Nm=3*g*rw,running_reference_torque_Nm=g*rw,motor_revolutions_per_full_stroke=rev,reference_pulley_rotations=49,force_at_rope_outer_radius_is_conservative_for_groove=True,equal_1L_bucket_pretension_not_drive_force=True,running_reference_is_not_upper_bound=True,motor_spec=dict(sku=4742,no_load_RPM=330,no_load_A=.2,extrapolated_stall_Nm=stall,extrapolated_stall_A=5.5,general_continuous_current_recommendation_A=1.375,gearbox_continuous_torque_limit_Nm=10*g/100,gearbox_instantaneous_torque_limit_Nm=25*g/100,ambient_rating_C=None),reserve_basis='Zero-speed supply/load solved together; minimum of voltage capacity, nominal4.4Acurrent limit and instantaneous gearbox guide. This is a brief breakaway estimate,not continuous operating reserve or proved tire traction.',cases=cases,nominal_stroke_s=nom['steady_stroke_s'],accepted_user_time_target_s=[30,35],time_target_not_guarantee=True,current_limit_nominal_A=4.4,current_limit_10percent_high_screen_A=4.84,source_capacity_A=5,connector_rating_A=5,fuse_A=5,wire_power_AWG=16,wire_loop_40ft_R_at_60C_ohm=wire*40/46,installation_wire_46ft_R_at_60C_ohm=wire,remaining_series_contact_allowance_ohm=.05,driver_resistance_sensitivity_ohm=[.2,.4],supply_tolerance_min_V=11.64,logic_input_high_min_screen_V=5-1.,logic_input_required_V=1.8,conduit_fill_pct=100*(2*2.286**2+4*1.524**2)/9.906**2,thermal=dict(motor_energy_cases=heat,driver_35s_energy_sensitivity_J=driver_energy,driver_room_open_air_continuous_A=2.1,driver_wall_box_initial_max_air_C=40,driver_measured_board_stop_C=70,motor_case_and_head_air_stop_C=55,stroke_max_s=40,rest_min_s=60,breakaway_current_max_seconds=.5,running_current_acceptance_A=1.375,thermal_shutdown_is_auto_retry_not_jam_latch=True,motor_140F_not_qualified=True,temperature_measurement_tools_not_included=True),decision='Lower-current attended prototype accepted with unchanged short-stroke and hot-soak commissioning boundaries;not guaranteed140F operation. Running>1.375A after breakaway or start>.5s means stop/reassess,not silently increase current limit.')
(R/'output/drive_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('normal_start_torque_Nm','running_reference_torque_Nm','nominal_stroke_s','conduit_fill_pct')},indent=2))
for q in cases:print(q['name'],round(q['current_A'],3),round(q['steady_stroke_s'],1) if q['steady_stroke_s'] else 'brief start',round(q['stall_torque_reserve_pct'],1),q['below_general_25pct_stall_current'])
