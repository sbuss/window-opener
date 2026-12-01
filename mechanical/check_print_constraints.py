"""Bind the four-STL handoff to native export checks and a200mm print bed."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
J=json.loads((R/'output/build_report.json').read_text())
E=json.loads((R/'output/export_verification.json').read_text())
checks={'native_export_checks_pass':E['passed']and E['native_sha256']==J['native_sha256'],'four_print_parts':len(J['print_parts'])==4}
for part in J['print_parts']:
 dims=part['dimensions_mm'];checks[part['file']+'_200mm_bed_with5mm_brim']=dims[0]+10<=200 and dims[1]+10<=200 and dims[2]<=200
old=json.loads((R/'reference/retained_print_hashes.json').read_text())
checks['collar_STLs_unchanged']=all(hashlib.sha256((R/'print'/f).read_bytes()).hexdigest()==h for f,h in old.items()if f.startswith('07_'))
report=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],checks=checks,print_parts=J['print_parts'],slicer_validated=False,physical_validation=False,setup_notes=['Supplied orientations put chassis floor down and lid flat.','Six stock-module mount bosses may need paint-on support at their exposed lips;open bay provides access before electronics installation.','Keep support out of small through bores,external nut pockets and tie slots. Inspect the actual slice before printing.','No additional magnet capsules,sensor arms or extra chassis prints.'])
(R/'output/print_constraints.json').write_text(json.dumps(report,indent=2)+'\n');print('PRINT_CONSTRAINTS',report['passed']);assert report['passed']
