"""Q9 specified tolerance budgets; input bands are source limits or explicit acceptance requirements."""
from pathlib import Path
import json,math,hashlib
R=Path(__file__).resolve().parents[1]
pivot_min=6.020-6.000;pivot_max=6.068-5.975
mismatch=2*.020*math.sin(math.radians(10)/2)+.020*2/97.5
pivot_end_min=10.000-9.800;pivot_end_max=10.050-9.550
hot_end_consumed=3*50e-6*50-10*12e-6*50
span_hot_consumed=97.5*23.6e-6*50 # extreme body70C/tube20C sensitivity
hot_end_total=hot_end_consumed+span_hot_consumed+.030
assert pivot_end_min-hot_end_total>.05
journal=(5.992-5.987,6.000-5.983)
outer=(19.010-19.000,19.021-18.992)
float_min=.10-15*(23.6e-6-12e-6)*50
motor_insertion=(19.7-4.05-10.05,20.3-3.95-9.95)
settle_max=(9.15-7.53)/2
cover_insertion=(9.7-3.05,10.3-2.95+settle_max)
clamp_insertion=(11.938-5.70,13.208-4.50) # all0..1.1mm selected shim stacks and pad tolerance
keeper_insertion=(15.7-4.1-5.0,16.3-3.9-3.0)
assert keeper_insertion[0]>=6.5 and keeper_insertion[1]<=9.401
assert pivot_min>0 and mismatch<pivot_min/2
assert pivot_end_min-hot_end_consumed>.19 and pivot_end_max<=.501
assert journal[0]>0 and journal[1]<.02 and outer[0]>.009
assert float_min>.09
assert motor_insertion[0]>5.5 and motor_insertion[1]<6.8
assert cover_insertion[1]<9.5 and 9.5-cover_insertion[1]>1
assert 25.4-86/math.pi/2-clamp_insertion[1]>3
out=dict(revision='Q9',native_sha256=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),
 scope='Worst-case arithmetic for controlled drawing/incoming bands. Not evidence that manufactured parts have been inspected.',
 calculated_budgets_pass=True,physical_validation=False,
 pivot=dict(diametral_clearance_mm=[pivot_min,pivot_max],total_sweep_deg=10,combined_axis_error_requirement_mm=.020,
 short_bush_mismatch_bound_mm=mismatch,minimum_radial_clearance_mm=pivot_min/2,axial_freedom_mm=[pivot_end_min,pivot_end_max],
 minimum_uniform70C_axial_freedom_mm=pivot_end_min-hot_end_consumed,minimum_axial_freedom_with_independent_span_growth_mm=pivot_end_min-hot_end_total),
 axle=dict(diametral_journal_clearance_mm=journal,outer_ring_clearance_mm=outer,rear_flange_min_gap_at70C_mm=float_min,
 intended_retention='641 on both inner journals/front outer only;rear outer unbonded axial slide'),
 motor_screws=dict(sku='2800-0004-0020',insertion_mm=motor_insertion,purchased_usable_thread_acceptance_mm=6.8),
 cover_screws=dict(sku='SSK-M4-10-A2',insertion_mm=cover_insertion,usable_thread_mm=9.5,thread_reserve_mm=9.5-cover_insertion[1],
 countersink_settlement_bound_mm=settle_max,minimum_counterbore_web_mm=2.95-(9.15-4.75)/2),
 front_capture=dict(keeper_thickness_mm=[3.9,4.1],old_strip_acceptance_assumed_mm=[3.0,5.0],M4_insertion_mm=keeper_insertion,through_wing_thickness_mm=8,minimum_effective_full_thread_required_mm=6.0,entry_break_max_mm=.4,maximum_through_tip_projection_mm=keeper_insertion[1]-8,lower_gap_is_measurement_gate=True),
 clamp=dict(sku='CR3379028',insertion_mm=clamp_insertion,pipe_clearance_min_mm=25.4-86/math.pi/2-clamp_insertion[1],
 unpublished_thread_depth_is_inspection_gate=True),
 status='Drawing budgets closed;actual hardware,load,thermal and installation acceptance remain required')
(R/'output/tolerance_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
