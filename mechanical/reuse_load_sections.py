"""Carry forward exact unchanged mechanical-section inputs after removing a non-load rail."""
from pathlib import Path
import json,subprocess,hashlib,re
R=Path(__file__).resolve().parent;ROOT=R.parent;PREFIX='revisions/rev-t17-bearing-spring/'
def baseline(name):
 p=R/'reference/load_baseline'/Path(name).name
 expected=json.loads((p.parent/'manifest.json').read_text())['sha256'][p.name]
 assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
 return json.loads(p.read_text())
old=baseline('output/model_data.json');now=json.loads((R/'output/model_data.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
ob={q['name']:q for q in old['parts']};nb={q['name']:q for q in now['parts']}
keys=set(re.findall(r"P\['([^']+)'\]",(R/'calculate_loads.py').read_text()));assert all(old['parameters'][k]==now['parameters'][k]for k in keys)
parts=['Stock_spring_crossbar','Stock_spring_crossbar_upper','Stock_bearing_floor_clamp','Stock_bearing_cartridge','Stock_6mm_D_shaft','Stock_front_plate','Stock_front_straight','Motor_clamp_37','Stock_rear_angle','Stock_rear_hinge_moving_leaf']
for n in parts:assert ob[n]['vertices']==nb[n]['vertices']and ob[n]['faces']==nb[n]['faces'],n
for file in['section_properties.json','engineering_sections.json']:
 d=baseline('output/'+file);d['inherited_from_native_sha256']=d['native_sha256'];d['native_sha256']=J['native_sha256'];d['inheritance_basis']='Exact retained mesh identity and all load-calculation parameters match preserved T17;removed upper rail was not credited by these net-section/floor calculations.';(R/'output'/file).write_text(json.dumps(d,indent=2)+'\n')
report=dict(passed=True,native_sha256=J['native_sha256'],baseline_commit='07f7eea',unchanged_mechanical_parts=parts,unchanged_load_parameters=sorted(keys),rail_stiffness_credited=False)
(R/'output/load_section_inheritance.json').write_text(json.dumps(report,indent=2)+'\n');print('RETAINED_LOAD_GEOMETRY_PASS')
