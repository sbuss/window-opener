"""Bind the delivered prototype CAD,prints,engineering report and viewer to one native revision."""
from pathlib import Path
import json,hashlib,zipfile,csv,subprocess
R=Path(__file__).resolve().parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=json.loads((R/'output/build_report.json').read_text());h=J['native_sha256'];checks={}
checks['native_current']=sha(R/'cad/transom_t17.FCStd')==h
for n in ['export_verification','motion_checks','print_constraints','sensor_mount_checks']:
 q=json.loads((R/'output'/f'{n}.json').read_text());checks[n]=q['native_sha256']==h and q['passed']
q=json.loads((R/'output/load_screen.json').read_text());checks['loads_bound']=q['native_sha256']==h and q['calculation_complete'];checks['no_false_capacity_signoff']=not q['design_capacity_signoff']and not q['manufacturer_capacity_verified']
checks['review_cases_present']=any(c['case']=='full_motor_stall_at_solid_load_bound'for c in q['cases'])
m=json.loads((R/'print/PRINTER_ONLY_MANIFEST.json').read_text());checks['print_zip_bound']=m['native_sha256']==h and m['passed']
with zipfile.ZipFile(R/'print/window_opener_ASA_for_printer.zip')as z:checks['minimum_zip']=len(z.namelist())==5 and all(z.read(e['name'])==((R/'print'/e['name']).read_bytes()if e['name']!='README.txt'else(R/'print/PRINTER_README.txt').read_bytes())for e in m['entries'])
b=json.loads((R/'output/mobile_private/bundle_verification.json').read_text());checks['viewer_bound']=b['passed']and b['native_sha256']==h and not b['geometry_simplified']
rows=list(csv.DictReader((R/'assembly_bom.csv').open()));checks['one_spring']=len([r for r in rows if r['Model component']=='Front_compression_spring'])==1;checks['two_steel_plies']=len([r for r in rows if r['Model component'].startswith('Stock_spring_crossbar')])==2
checks['other_three_prints_unchanged']=all((R/'print'/f).read_bytes()==subprocess.check_output(['git','show','07f7eea:'+str((R/'print'/f).relative_to(R.parents[1]))],cwd=R.parents[1])for f in ['02_roof.stl','07_collar_A.stl','07_collar_B.stl'])
checks['no_old_posts']=not any(r['Model component'].startswith('Bridge_')for r in rows)
report=dict(passed=all(checks.values()),checks=checks,native_sha256=h,physical_validation=False,strength_signed_off=False,prototype_fit_package_ready=all(checks.values()))
(R/'output/delivery_verification.json').write_text(json.dumps(report,indent=2)+'\n');print('T17_DELIVERY',report['passed'],[k for k,v in checks.items()if not v]);assert report['passed']
