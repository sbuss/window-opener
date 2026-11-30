"""Reproduce the estimate-based torque screen; this is not a load test."""
from pathlib import Path
import csv
import json
import math

ROOT = Path(__file__).resolve().parent.parent
field = json.loads((ROOT / 'cad/field_measurements.json').read_text())
motor = json.loads((ROOT / 'cad/motor_selection.json').read_text())
params = json.loads((ROOT / 'cad/parameters.json').read_text())
force = field['rope_pull_estimate_lbf'] * 4.4482216152605
radius_ratio = (field['circumference_at_tape_path'] / math.pi) / params['pulley_od']
required = force * radius_ratio * 0.0254 / motor['transmission_efficiency_assumption']
rated = motor['rated_torque_kgf_cm'] * 0.0980665
old_rated = motor['previous_rated_torque_kgf_cm'] * 0.0980665
pulley_rpm = motor['rated_rpm'] * 50.8 / params['pulley_od']
rows = list(csv.DictReader((ROOT / 'parts_list.csv').open()))
line = next(r for r in rows if r['id'] == 'M01')
assert line['sku'] == motor['sku']
assert float(line['price_per_pack_usd']) == motor['price_usd']
for row in rows:
    assert round(int(row['packs_to_buy']) * float(row['price_per_pack_usd']), 2) == float(row['line_total_usd'])
report = {
    'basis': 'Subjective user estimate; 2x load allowance and 90% efficiency are design assumptions.',
    'rope_pull_estimate_lbf': field['rope_pull_estimate_lbf'],
    'rope_pull_estimate_N': force,
    'required_motor_torque_Nm': required,
    'chosen_allowance_lbf': field['rope_pull_estimate_lbf'] * motor['load_allowance_factor'],
    'required_with_allowance_Nm': required * motor['load_allowance_factor'],
    'selected_rated_torque_Nm': rated,
    'selected_torque_reserve_ratio': rated / required,
    'previous_torque_reserve_ratio': old_rated / required,
    'selected_rated_pulley_rpm': pulley_rpm,
    'seconds_for_12_pulley_turns_at_rated_speed': 12 / pulley_rpm * 60,
    'bom_rows_arithmetic_checked': len(rows),
    'limits': 'No proven traction, spring preload, clamp/hinge/old-mechanism rating, thermal duty or installed jam cutoff. Actual rope radius and peak force remain unmeasured.'
}
(ROOT / 'output/motor_sizing.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
