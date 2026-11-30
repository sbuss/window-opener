"""Comparison only: no replacement is selected or physically qualified.

Run with Python 3; writes replacement_results.json in this directory.
Manufacturer values and source URLs are recorded in REPLACEMENT_COMPARISON.md.
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KGFCM_NM = 0.0980665
rim_width_mm = 22.225  # current design reference, not measured hardware
original_torque = 13.8 * KGFCM_NM
original_motor_heat = 12 * .48 - original_torque * 14 * 2 * math.pi / 60

def motor(part, current, rpm):
    torque = 21 * KGFCM_NM
    shaft_power = torque * rpm * 2 * math.pi / 60
    # Same conservative enclosure/board assumptions as calculate.py.
    # No solar; no battery charging; total 5 V budget 0.25 A, eta 0.85.
    area = .240 * .160 + 2 * .091 * (.240 + .160)
    rbox = 1 / (2 * area) + .003 / (.2 * area) + 1 / (3 * area)
    pdriver = current ** 2 * 1.10 + 12 * .010
    pbox = 5 * .25 / .85 + .10 + pdriver + current ** 2 * .1
    air = 50 + pbox * rbox
    return {
        'part': part, 'rated_torque_Nm': torque, 'rated_current_A': current,
        'rated_speed_rpm': rpm, 'input_W': 12 * current,
        'shaft_power_W': shaft_power, 'motor_plus_gear_heat_W': 12 * current - shaft_power,
        'heat_ratio_to_original_at_each_rated_point': (12 * current - shaft_power) / original_motor_heat,
        'published_operating_min_C': -10, 'published_operating_max_C': 60,
        'temperature_only_margin_at50C_K': 10, 'temperature_only_margin_at70C_K': -10,
        'stall_current_A': 20, 'stall_input_W': 240,
        'full_current_continuous_existing_driver_screen': {
            'box': 'candidate Hammond1554V2GY', 'Rbox_K_per_W_assumed': rbox,
            'external_ambient_C': 50, 'box_heat_W': pbox, 'internal_air_C': air,
            'driver_loss_W': pdriver,
            'driver_Tj_C_at_assumed_80_K_per_W': air + pdriver * 80,
            'driver_Tj_C_at_assumed_120_K_per_W': air + pdriver * 120,
        },
        'selected': False,
    }

results = {
    'status': 'analytical comparison only; no selected replacement or physical test',
    'wheel_candidate': {
        'catalog_row': 'Meridian MET-260-D; choose ML6 55A',
        'expanded_order_code_verified': False,
        'OD_mm_nominal_approximate': 50, 'tread_width_mm_nominal_approximate': 24,
        'bore_mm_nominal_approximate': 10, 'core_diameter_mm_nominal_approximate': 43.65,
        'hub_projection_mm_nominal_approximate': 10, 'hub_diameter_mm_nominal_approximate': 30,
        'overall_length_mm_derived': 24 + 10,
        'radial_polyurethane_thickness_mm_derived': (50 - 43.65) / 2,
        'published_operating_min_C': (-20 - 32) * 5 / 9,
        'published_operating_max_C': (200 - 32) * 5 / 9,
        'temperature_only_margin_at70C_K': (200 - 32) * 5 / 9 - 70,
        'rim_width_mm_design_reference': rim_width_mm,
        'one_side_centering_allowance_mm_nominal': (24 - rim_width_mm) / 2,
        'original_one_side_centering_allowance_mm_nominal': (25.4 - rim_width_mm) / 2,
        'radius_reduction_mm_nominal': (50.8 - 50) / 2,
        'tangential_force_N_at_original_motor_rated_torque': original_torque / .025,
        'friction_coefficient_assumed_for_example_only': .5,
        'normal_force_N_at_that_friction_assumption': original_torque / .025 / .5,
        'manufacturer_compression_set_percent_22h_at70C': 5,
        'selected': False,
    },
    'original_motor_rated_heat_W': original_motor_heat,
    'motor_candidates': [motor('ServoCity638264', .9, 15.6), motor('ServoCity638266', 1.2, 22)],
}
assert results['wheel_candidate']['one_side_centering_allowance_mm_nominal'] > .88
assert results['wheel_candidate']['temperature_only_margin_at70C_K'] > 23
assert all(m['full_current_continuous_existing_driver_screen']['driver_Tj_C_at_assumed_80_K_per_W'] > 150 for m in results['motor_candidates'])
(ROOT / 'replacement_results.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
