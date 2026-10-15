"""Q16 ordinary housing machining budgets;functional shim selection replaces fine pivot fits."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];sha=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
s=json.loads((R/'output/stock_interface_checks.json').read_text());assert s['native_sha256']==sha
t=.127
motor=[19.7-(4+t)-(10+t),20.3-(4-t)-(10-t)]
bearing=[11.7-(4+t)-(3+t),12.3-(4-t)-(3-t)]
cover=[9.7-(3+t),10.3-(3-t)+(9.1+t-7.53)/2]
web=3-t-(9.1+t-(4.8-t))/2
keeper=[19.7-(6+t)-5-(4+t)-3.2,20.3-(6-t)-3-(4-t)-2.9]
clamp=[11.938-(4.55+t+1.1),13.208-(4.55-t)]
pipe=25.4-86/3.141592653589793/2-clamp[1]
assert min(motor)>5.4 and 7.1-max(motor)>.5
assert min(bearing)>4.4 and 6.1-max(bearing)>.5
assert 9.5-max(cover)>1.2 and web>.59 and min(keeper)>1.2 and pipe>2.9
out=dict(revision='Q16',native_sha256=sha,calculated_budgets_pass=True,physical_validation=False,machined_housing_tolerance_mm=t,pivot=s['pivot_budget'],motor_screws=dict(insertion_mm=motor,purchased_usable_thread_accept_min_mm=7.1),bearing_mount_screws=dict(insertion_mm=bearing,purchased_usable_thread_accept_min_mm=6.1),cover_screws=dict(insertion_mm=cover,thread_reserve_mm=9.5-max(cover),minimum_web_mm=web),front_jaw_tip_projection_mm=keeper,rear_clamp_insertion_mm=clamp,rear_clamp_nominal_bare_tube_reserve_mm=pipe,scope='Worst-case arithmetic for explicitly bounded dimensions. Selected shims and purchased-thread inspection required;not a manufactured lot certificate or force rating.')
(R/'output/tolerance_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
