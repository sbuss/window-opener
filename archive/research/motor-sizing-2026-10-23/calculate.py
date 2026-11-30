"""Motor sizing from actual drive radii and explicitly estimated rope load."""
from pathlib import Path
import hashlib,json,math
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
p=json.loads((R/'motors.json').read_text());tire_r=p['drive_wheel_diameter_mm']/2000;pulley_r=p['pulley_diameter_mm']/2000
lbf=4.4482216152605;kgcm=.0980665;ozin=.007061551652
load=p['pull_lbf']*lbf;torque=load*tire_r;target=torque*p['rated_torque_reserve_target']
source_native=ROOT/'revisions/rev-t7-measured-fit/cad/transom_hybrid_rev_t7.FCStd'
digest=hashlib.sha256(source_native.read_bytes()).hexdigest()
load_report=json.loads((ROOT/'revisions/rev-t7-measured-fit/output/load_checks.json').read_text())
assert digest==load_report['native_sha256']
ratio=tire_r/pulley_r
cases=[]
for pull in [3,5,7.5,10]:
    t=pull*lbf*tire_r
    cases.append(dict(pull_lbf=pull,pulley_torque_Nm=pull*lbf*pulley_r,motor_torque_Nm=t,selected_rated_margin=13.8*kgcm/t))
rows=[]
for m in p['motors']:
    tr=m['rated_torque_Nm'];speed=m['rated_speed_rpm'];prpm=speed*ratio
    heat=12*m['rated_current_A']-tr*2*math.pi*speed/60
    assert heat>0
    rows.append(dict(id=m['id'],sku=m['sku'],rated_margin=tr/torque,nominal_torque_screen=tr>=torque,
      twofold_reserve_screen=tr>=target,pulley_rpm_at_catalog_rated_point=prpm,
      reference_15_turn_minutes_at_catalog_rated_point=p['reference_pulley_turns']/prpm,
      rated_point_input_W=12*m['rated_current_A'],rated_point_output_W=tr*2*math.pi*speed/60,
      rated_point_loss_W=heat,price_delta_vs_selected_usd=round(m['price_usd']-15.58,2),
      ambient_target_status='unknown' if m['ambient_limit_C'] is None else ('at_published_limit_no_headroom' if math.isclose(m['ambient_limit_C'],p['ambient_target_C']) else 'within_published_range' if m['ambient_limit_C']>p['ambient_target_C'] else 'outside_review_estimate')))
es=next(m for m in p['motors'] if m['id']=='ES_selected')
# Interpolation between published no-load and rated points, not stall torque.
fraction=torque/es['rated_torque_Nm']
current=es['no_load_current_A']+(es['rated_current_A']-es['no_load_current_A'])*fraction
speed=es['no_load_speed_rpm']+(es['rated_speed_rpm']-es['no_load_speed_rpm'])*fraction
wiring=json.loads((ROOT/'controls/manual-m1/verification.json').read_text())['wire_route_assessment'];wireR=wiring['resistance_ohm']
Nlo,Nhi=load_report['operating_normal_range_N'];mu=.4
report=dict(date=p['date'],temperature_basis=p['temperature_basis'],native_sha256=digest,load_is_user_estimate=True,rope_outer_radius_is_conservative=True,
    worm_losses_already_in_rope_force=True,force_N=load,motor_torque_Nm=torque,pulley_torque_Nm=load*pulley_r,
    twofold_rated_torque_target_Nm=target,drive_to_pulley_speed_ratio=ratio,force_sensitivity=cases,motors=rows,
    selected_interpolation=dict(method='linear no-load to rated point at 12V; not a guaranteed curve',current_A=current,motor_rpm=speed,
       fifteen_pulley_turn_minutes=15/(speed*ratio),mechanical_output_W=torque*speed*2*math.pi/60,
       input_W=12*current,estimated_loss_W=12*current-torque*speed*2*math.pi/60,
       current_below_2p08A_supply=current<2.08,wire_resistance_ohm_at_65p6C=wireR,estimated_wire_drop_V=current*wireR,
       rated_current_wire_drop_V=es['rated_current_A']*wireR,source_limited_start_test_required=True),
    traction=dict(assumed_mu=mu,required_normal_force_N=load/mu,modeled_normal_range_N=[Nlo,Nhi],
       ideal_tangent_capacity_lbf=[mu*Nlo/lbf,mu*Nhi/lbf],lowest_traction_reserve=mu*Nlo/load,
       measured_mu=False,note='Motor torque reserve is not a whole-mechanism traction margin. Do not raise spring preload without rechecking loads.'),
    hot_service_qualified=False,physical_validation=False,geometry_changed=False)
assert abs(es['rated_torque_Nm']-13.8*kgcm)<1e-8
assert abs(next(m for m in p['motors'] if m['id']=='McMaster')['rated_torque_Nm']-400*ozin)<1e-8
assert next(r for r in rows if r['id']=='ES_selected')['twofold_reserve_screen']
assert not next(r for r in rows if r['id']=='DFRobot')['twofold_reserve_screen']
assert next(r for r in rows if r['id']=='DFRobot')['nominal_torque_screen']
assert report['selected_interpolation']['estimated_loss_W']>0
(R/'calculations.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['motor_torque_Nm','twofold_rated_torque_target_Nm','motors','selected_interpolation','traction']},indent=2))
