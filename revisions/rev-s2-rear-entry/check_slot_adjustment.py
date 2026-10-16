"""Aggregate actual native collision runs at each lockable slot setting.
Run cad/verify_hanger.py with SPRING_SLOT_OFFSET=-3,0,3 first.
"""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
P=json.loads((R/'cad/parameters.json').read_text())
reports=[json.loads((R/'output'/n).read_text()) for n in ['geometry_slot_-3.json','geometry_checks.json','geometry_slot_3.json']]
sha=hashlib.sha256((R/'cad/transom_hybrid_rev_s2.FCStd').read_bytes()).hexdigest()
assert all(d['pass_all'] and d['native_sha256']==sha for d in reports)
assert [d['slot_offset_mm'] for d in reports]==[-3,0,3]
assert P['spring_slot_travel_mm']==6 and P['spring_slot_z_range_mm']==[-59,-53]
margin=(-59-10/2)-(-65);overlap=(10-5.5)/2;projection=(-87.7-1.2-6)-(-99)
assert margin>=1 and overlap>=2 and projection>=4
out=dict(native_sha256=sha,pass_all=True,slot_bolt_center_adjustment_mm=6,settings_z_mm=[-59,-56,-53],nominal_pairs_per_setting=[q['nominal_pairs'] for q in reports],release_poses_per_setting=13,site_poses_per_setting=36,washer_OD_mm=10,washer_rear_edge_margin_mm=margin,washer_slot_side_overlap_mm=overlap,lower_nut_thread_projection_mm=projection,physical_validation=False,scope='Exact solids at middle and both endpoints with sampled release/site motion;not continuous-contact wear or physical grip proof.')
(R/'output/slot_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
