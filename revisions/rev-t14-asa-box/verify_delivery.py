"""Verify the printer handoff, bundled viewer and final digital release status."""
from pathlib import Path
import json,hashlib,base64,re,tempfile,subprocess,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reports={n:json.loads((R/'output'/n).read_text())for n in ['export_verification.json','motion_checks.json','load_screen.json','viewer_verification.json','viewer_motion_verification.json','camera_verification.json','fastener_audit.json','crosspin_access.json','material_verification.json','print_change_audit.json']}
assert all(q['passed']for q in reports.values())
review=json.loads((R/'output/crosspin_review.json').read_text());assert review['reviewed']and not review['critical_or_important_open_issues']
assert review['native_sha256']==reports['export_verification.json']['native_sha256']
assert reports['load_screen.json']['native_sha256']==review['native_sha256']
assert json.loads((R/'output/section_properties.json').read_text())['native_sha256']==review['native_sha256']
assert reports['material_verification.json']['native_sha256']==review['native_sha256']
for row in reports['print_change_audit.json']['rows']:assert sha(R/'print'/row['file'])==row['sha256']
manifest=json.loads((R/'print/PRINT_MANIFEST.json').read_text());zpath=R/'print/T14_ASA_print_package.zip'
with zipfile.ZipFile(zpath)as z:
 assert z.testzip()is None
 assert json.loads(z.read('T14_ASA_Print/PRINT_MANIFEST.json'))==manifest
 names=z.namelist();assert len([n for n in names if n.endswith('.stl')])==8
 for name,row in manifest['files'].items():
  raw=z.read('T14_ASA_Print/'+name);assert len(raw)==row['bytes']and hashlib.sha256(raw).hexdigest()==row['sha256']
 assert not any('/FIT_'in n or '03_nose'in n for n in names)
for name in['motion_review.html','render.html']:
 p=R/'output'/name;s=p.read_text();scripts=re.findall(r'<script>(.*?)</script>',s,re.S);assert len(scripts)==1
 assert not re.search(r'<script\b[^>]*(?:src=|type="module")',s)
 embedded=re.findall(r'atob\("([A-Za-z0-9+/=]+)"\)',scripts[0]);assert len(embedded)==1 and base64.b64decode(embedded[0])==(R/'output/scene.bin').read_bytes()
 poster=re.search(r'<img class="model-poster" src="data:image/png;base64,([A-Za-z0-9+/=]+)"',s);assert poster and base64.b64decode(poster[1])==(R/'output/mobile_poster.png').read_bytes()
 for uri in re.findall(r'href=["\']([^"\']+)',s):
  if uri.startswith(('http:','https:','#')):continue
  assert(p.parent/uri.split('?')[0]).exists(),uri
 with tempfile.TemporaryDirectory()as tmp:
  js=Path(tmp)/'viewer.js';js.write_text(scripts[0]);subprocess.run(['node','--check',str(js)],check=True)
j=json.loads((R/'output/build_report.json').read_text());assert sha(R/'cad/transom_asa_t14.FCStd')==j['native_sha256'];assert all(sha(ROOT/p)==h for p,h in j['source_hashes'].items())
j.update(passed=True,validation_status='Completed digital working-prototype design;physical commissioning required',validation_reports=list(reports));(R/'output/build_report.json').write_text(json.dumps(j,indent=2)+'\n')
result=dict(passed=True,printer_STL_count=8,printer_quantity_total=15,zip_bytes=zpath.stat().st_size,zip_sha256=sha(zpath),native_sha256=j['native_sha256'],self_contained_viewer=True,embedded_binary_and_poster_exact=True,browser_interaction_tested=False,browser_limitation='Local browser use disabled in Work settings;actual CAD geometry rendered offline and viewer syntax/matrices/camera behavior verified.',geometry_export_checks=reports['export_verification.json']['check_count'],nominal_exact_pairs=reports['export_verification.json']['nominal_pair_tests'],combined_linkage_release_poses=reports['motion_checks.json']['combined_linkage_release_poses'],minimum_clearances_mm=reports['motion_checks.json']['minimum_sampled_distances_mm'],physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
