"""Independent speed/work units, current requirements and buying-status checks."""
from pathlib import Path
import hashlib,json,math,re
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
p=json.loads((R/'requirements.json').read_text());c=json.loads((R/'calculations.json').read_text())
assert p['pulley_turns_measured'] and p['pulley_turns_estimate']==[49,49]
assert p['stroke_time_is_hard_limit'] is False and c['stroke_time_is_hard_limit'] is False
assert p['turning_force_measured'] and c['force_measurement_available']
assert p['force_envelope_complete'] is False and c['force_confirmed'] is False
measurement=json.loads((R/'force_measurements.json').read_text())['measurements'][0]
assert measurement['differential_volume_confirmed']
assert measurement['measurement_classification']=='release_from_end_of_travel_contact'
assert measurement['represents_normal_operating_force'] is False
assert p['normal_operating_force_measured'] and c['normal_operating_force_confirmed']
clear=json.loads((R/'force_measurements.json').read_text())['measurements'][1]
assert clear['measurement_classification']=='clear_travel_breakaway' and clear['represents_normal_operating_force']
assert math.isclose(clear['loaded_side_water_litres']-clear['other_container_water_litres'],2.7,rel_tol=1e-12)
assert math.isclose(clear['accepted_net_turning_force_N'],2.7*9.80665,rel_tol=1e-12)
assert math.isclose(c['clear_travel_breakaway'][0]['motor_start_torque_Nm'],clear['accepted_net_turning_force_N']*.0254,rel_tol=1e-12)
assert clear['running_force_measured'] is False and 'Interpreted' in clear['differential_volume_basis']
readings=json.loads((R/'force_measurements.json').read_text())['measurements']
opening=next(m for m in readings if m['id']=='opening_breakaway_near_closed_clear_03')
run=next(m for m in readings if m['id']=='opening_running_clear_04')
assert math.isclose(opening['loaded_side_water_litres']-opening['other_container_water_litres'],3,rel_tol=1e-12)
assert math.isclose(opening['accepted_net_turning_force_N'],3*9.80665,rel_tol=1e-12)
assert math.isclose(opening['motor_start_torque_Nm_at_current_tire'],3*9.80665*.0254,rel_tol=1e-12)
assert run['force_relation_to_reference']=='slightly_greater_than' and run['reference_is_exact_measurement'] is False
assert math.isclose(run['reference_net_turning_force_lbf'],9.80665/4.4482216152605,rel_tol=1e-12)
assert c['clear_travel_running'][0]['reference_is_measured_upper_bound'] is False
assert len(c['clear_travel_breakaway'])==2 and len(c['clear_travel_running'])==1
assert 'stop before' in p['opening_endpoint_status']
diff=measurement['loaded_side_water_litres']-measurement['other_container_water_litres']
assert diff==measurement['added_water_litres']==4
assert math.isclose(measurement['accepted_net_turning_force_N'],diff*9.80665,rel_tol=1e-12)
assert math.isclose(measurement['motor_start_torque_Nm_at_current_tire'],diff*9.80665*.0254,rel_tol=1e-12)
assert c['new_drivetrain_released'] is False
travel=49*math.pi*.126;force=10*4.4482216152605
for row in c['cases']:
    independent_rpm=travel/row['stroke_seconds']/(math.pi*.0508)*60
    assert math.isclose(independent_rpm,row['motor_rpm_under_load'],rel_tol=1e-12)
    assert math.isclose(force*travel/row['stroke_seconds'],row['shaft_output_power_W_at_provisional_10lbf'],rel_tol=1e-12)
assert math.isclose(c['shaft_work_J_at_provisional_10lbf'],force*travel,rel_tol=1e-12)
ledger=json.loads((ROOT/'procurement/2026-10-23/purchase_ledger.json').read_text())
assert ledger['purchasing_release_status']=='superseded_for_new_speed_requirement'
for f in ['PARTS_TO_BUY.md','procurement/2026-10-23/BUYING_LIST.md','procurement/2026-10-23/buying_list.html','revisions/rev-t7-measured-fit/output/parts_list.html']:
    text=(ROOT/f).read_text();assert 'Purchasing revision required' in text and '49 pulley turns' in text,f
links=0
for link in re.findall(r'\]\(([^)]+)\)',(R/'README.md').read_text()):
    if link.startswith('https:'):continue
    assert (R/link).is_file(),link;links+=1
digest=hashlib.sha256((ROOT/'revisions/rev-t7-measured-fit/cad/transom_hybrid_rev_t7.FCStd').read_bytes()).hexdigest()
assert digest=='bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc'
# Candidate screen checks: independently recover travel from speed and circumference.
screen=json.loads((R/'candidate_screen.json').read_text())
assert screen['new_drivetrain_released'] is False and screen['geometry_changed'] is False
assert screen['stroke_time_is_hard_limit'] is False
assert '638284' in screen['preferred_integration_candidate']
for candidate in screen['compact_638284_50p8mm']:
    for row in candidate.values():
        moved_m=row['estimated_motor_rpm']/60*row['steady_speed_equivalent_stroke_s']*math.pi*.0508
        assert math.isclose(moved_m,travel,rel_tol=1e-12)
for row in screen['saturn_5303_2402_0051_76p2mm']:
    moved_m=row['estimated_motor_rpm']/60*row['steady_speed_equivalent_stroke_s']*math.pi*.0762
    assert math.isclose(moved_m,travel,rel_tol=1e-12)
assert screen['compact_638284_50p8mm'][0]['nominal']['steady_speed_equivalent_stroke_s']<15
assert screen['compact_638284_50p8mm'][0]['lower_catalog_speed_endpoint_sensitivity']['steady_speed_equivalent_stroke_s']>15
assert screen['compact_rated_load_torque_Nm']<run['reference_motor_running_torque_Nm']
assert screen['compact_catalog_min_stall_torque_Nm']>opening['motor_start_torque_Nm_at_current_tire']
for name,sha in screen['archived_source_sha256'].items():
    f=R/'sources'/name
    assert f.read_bytes().startswith(b'%PDF')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
for link in re.findall(r'\]\(([^)]+)\)',(R/'CANDIDATE_SCREEN.md').read_text()):
    if not link.startswith('https:'):assert (R/link).is_file(),link
report=dict(status='PASS',requirements_recorded=p,independent_speed_and_power_cases=2,
    candidate_screen_checked=True,archived_motor_sheets_checked=len(screen['archived_source_sha256']),
    source_native_sha256=digest,local_links_checked=links,buyer_status_banners=4,
    geometry_changed=False,new_drivetrain_released=False)
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS:49-turn speed/work calculations,requirement provenance,4buying notices and preserved native hash.')
