"""Cost/force screening only; no replacement CAD or manufacturing files."""
from pathlib import Path
import json, math, hashlib
R=Path(__file__).resolve().parent; P=R.parents[1]
bom=json.loads((P/'revisions/rev-o-fabrication/research/bom.json').read_text()); b={q['id']:q for q in bom}
# Keep one P02 pack for retained wheel spacer: original two packs become one.
removed_known={'P01':6.98,'P02_one_pack':2.29,'P03':6.98,'P04':2.84,'P06':2.49,'P09':27.60}
replacement={'hinge_pair':5.47,'extension_spring_pair':2*5.49}
# Candidate cross-section coordinates relative to original hinge, mm.
# This is NOT an assembly/clearance result. Fixed anchor(-43,-23), moving(0,-58).
torque=1713.6; points=[]
for deg in range(9):
 a=math.radians(deg);x=58*math.sin(a);y=-58*math.cos(a);dx=-43-x;dy=-23-y
 L=math.hypot(dx,dy);arm=abs((x*dy-y*dx)/L)
 points.append(dict(release_deg=deg,length_mm=L,moment_arm_mm=arm,force_each_for_original_torque_N=torque/(2*arm)))
assert all(48 < q['length_mm'] < 80 for q in points)
# Nominal spring force must be adjusted/measured. Initial tension and rate unknown.
# If k <= 8 N/mm, 8deg extra extension remains below 8kgf at nominal target preload.
F0=points[0]['force_each_for_original_torque_N'];dl=points[-1]['length_mm']-points[0]['length_mm'];maxrate=(8*9.80665-F0)/dl
out=dict(status='concept screen, not replacement CAD',baseline_native_sha256=hashlib.sha256((P/'revisions/rev-o-fabrication/cad/transom_integrated_rev_o.FCStd').read_bytes()).hexdigest(),removed_known_pack_cost_usd=removed_known,replacement_candidate_prices_usd=replacement,known_gross_difference_before_new_mounting_usd=round(sum(removed_known.values())-sum(replacement.values()),2),unpriced_removals=['2 shoulder screws','4 flanged bushings','2 M5 washers','2 M5 nyloc nuts','reaming/tool requirement'],not_in_difference=['new hinge machine screws/nuts','spring seats/anchors/adjusters','changed plate and cover quote','shipping/tax','possible hinge alignment/play remedies'],pcb_mount_kit_original_usd=16.95,pcb_mount_kit_replacement_two_packs_usd=3.00,pcb_mount_saving_usd=13.95,pcb_mount_status='8 mount sets; thread/box/board clearance to confirm',candidate_geometry=points,nominal_target_force_each_N=F0,max_spring_rate_N_per_mm_for_8kgf_bound=maxrate,spring_initial_tension_and_rate_verified=False,clearance_verified=False,hinge_load_capacity_verified=False,physical_validation=False)
(R/'screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
