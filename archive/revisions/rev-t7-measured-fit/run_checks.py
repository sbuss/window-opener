"""Run independent read-only checks,including combined adjustment extremes."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,os,json,hashlib,itertools,sys
R=Path(__file__).resolve().parent;ROOT=R.parents[1];WORK=Path('/tmp/transom-t7-checks');WORK.mkdir(exist_ok=True)
exe=['/usr/bin/arch','-arm64','/Applications/FreeCAD.app/Contents/Resources/bin/python']
jobs=[]
for name in ['check_mount_alignment.py','check_countersunk.py','check_cover_retention.py','check_hinge_slots.py','check_print_and_bends.py','check_supplier_geometry.py','check_sleeve_substitution.py','check_measured_fit.py','check_calculations.py']:
 jobs.append((name,exe+[str(R/name)],{}))
jobs.append(('export_verification',exe+[str(ROOT/'research/verify_exports.py'),'--revision',str(R.relative_to(ROOT))],{}))
for hinge,slot in itertools.product((-1,0,1),(-3,0,3)):
 jobs.append((f'motion_hinge_{hinge}_slot_{slot}',exe+[str(R/'cad/verify_hanger.py')],dict(HINGE_X_OFFSET=str(hinge),SPRING_SLOT_OFFSET=str(slot))))
def run(job):
 name,args,env=job;log=WORK/(name+'.log')
 with log.open('w') as f:p=subprocess.run(args,env=os.environ|env,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
 return dict(name=name,exit_code=p.returncode,log=str(log),command=args)
prior={}
if '--retry-failed' in sys.argv:
 previous=json.loads((R/'output/check_suite.json').read_text())
 assert previous['native_sha256']==hashlib.sha256((R/'cad/transom_hybrid_rev_t7.FCStd').read_bytes()).hexdigest()
 prior={q['name']:q for q in previous['jobs'] if q['exit_code']==0}
 jobs=[j for j in jobs if j[0] not in prior]
results=list(prior.values())
with ThreadPoolExecutor(max_workers=3) as pool:
 for future in as_completed([pool.submit(run,j) for j in jobs]):
  q=future.result();results.append(q);print(q,flush=True)
baseline=json.loads((R/'research/baseline_native_hashes.json').read_text());preserved=all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in baseline.items())
report=dict(pass_all=preserved and all(q['exit_code']==0 for q in results),native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t7.FCStd').read_bytes()).hexdigest(),jobs=results,previous_native_files_preserved=preserved,previous_native_count=len(baseline),combined_hinge_spring_adjustment_cases=9,physical_validation=False)
(R/'output/check_suite.json').write_text(json.dumps(report,indent=2)+'\n');assert report['pass_all'],report
