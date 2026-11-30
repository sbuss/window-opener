"""Bind the minimal printer handoff and reviews to their audited native model."""
from pathlib import Path
import json,hashlib,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
J=json.loads((R/'output/build_report.json').read_text());h=sha(R/'cad/transom_t16.FCStd');assert h==J['native_sha256']
names=['export_verification.json','motion_checks.json','load_screen.json','print_constraints.json','viewer_verification.json','viewer_motion_verification.json','camera_verification.json','visibility_verification.json','browser_verification.json','lid_service_checks.json','encoder_screen.json']
reports={n:json.loads((R/'output'/n).read_text())for n in names};assert all(q['passed']for q in reports.values())
for n in names[:4]+['browser_verification.json','lid_service_checks.json','encoder_screen.json']:assert reports[n]['native_sha256']==h,n
assert all(sha(ROOT/p)==v for p,v in J['source_hashes'].items())
m=json.loads((R/'print/PRINTER_ONLY_MANIFEST.json').read_text());assert m['native_sha256']==h and m['STL_count']==4
with zipfile.ZipFile(R/'print'/m['archive'])as z:
 assert len(z.namelist())==5 and z.testzip()is None
 for q in m['entries']:assert hashlib.sha256(z.read(q['name'])).hexdigest()==q['sha256']
for name,digest in reports['print_constraints.json']['STL_sha256'].items():assert sha(R/'print'/(name+'.stl'))==digest
assert len(list((R/'print').glob('*.stl')))==4
J.update(passed=True,validation_reports=names,physical_validation=False);(R/'output/build_report.json').write_text(json.dumps(J,indent=2)+'\n')
result=dict(passed=True,native_sha256=h,print_STLs=4,ZIP_entries=5,nominal_pair_tests=reports['export_verification.json']['nominal_pair_tests'],motion_poses=reports['motion_checks.json']['combined_linkage_release_poses'],minimum_sensor_gap_mm=reports['motion_checks.json']['minimum_sampled_distances_mm']['DRV5033_body_envelope / N801_magnet_2'],lid_removal_positions=reports['lid_service_checks.json']['removal_positions'],lid_removal_poses=reports['lid_service_checks.json']['removal_poses'],heat_clearance_budget_mm=reports['lid_service_checks.json']['thermal_budget']['remaining_length_clearance_mm'],support_access_screen_passed=True,slicer_validated=False,physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(result,indent=2)+'\n')
manifest={str(p.relative_to(R)):dict(bytes=p.stat().st_size,sha256=sha(p))for p in R.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix not in('.FCBak','.pyc')and p.name!='delivery_manifest.json'}
(R/'output/delivery_manifest.json').write_text(json.dumps(dict(files=manifest),indent=2)+'\n');print(json.dumps(result,indent=2))
