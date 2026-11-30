"""Re-run current geometry evidence with bounded independent FreeCAD workers."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,hashlib,json,tempfile
R=Path(__file__).resolve().parents[2];PR=R.parents[1]
FC='/Applications/FreeCAD.app/Contents/Resources/bin/python'
sha=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
jobs=[('fit','audit/check_fit.py'),
      ('envelopes','audit/check_envelopes.py'),('supports','cad/check_supports.py'),
      ('roots','audit/check_root_sections.py'),('load','audit/check_load_paths.py'),
      ('drive','cad/check_drivetrain.py'),
      ('springs','cad/check_spring_mounts.py'),
      ('cover','audit/check_cover_revision.py'),('site0','cad/check_site.py','0'),
      ('site1','cad/check_site.py','1'),('site2','cad/check_site.py','2'),
      ('unified','research/q17/check_unified.py')]
logs=Path(tempfile.mkdtemp(prefix='transom-q17-checks-'))
def run(job):
    name,path,*args=job
    with (logs/(name+'.log')).open('w') as f:
        proc=subprocess.run([FC,str(R/path),*args],stdout=f,stderr=subprocess.STDOUT)
    result=dict(name=name,exit_code=proc.returncode,log=str(logs/(name+'.log')))
    print(json.dumps(result),flush=True)
    return result
# Stock checks feed direct-drop/tolerance reports;springs feed hook acceptance.
stock=run(('stock','cad/check_stock_interfaces.py'));assert stock['exit_code']==0
with ThreadPoolExecutor(max_workers=4) as pool:
    results=[f.result() for f in as_completed([pool.submit(run,j) for j in jobs])]
results.append(stock)
failed=[r for r in results if r['exit_code']]
assert not failed,failed
for job in [('direct','audit/check_direct_drops.py'),('hooks','cad/check_hook_acceptance.py'),('motion','cad/verify_machined.py'),('tolerances','audit/check_tolerances.py'),('seat','cad/export_seat_detail.py')]:
    r=run(job);assert r['exit_code']==0,r;results.append(r)
with (logs/'exports.log').open('w') as f:
    subprocess.run([FC,str(PR/'research/verify_exports.py'),'--revision','revisions/rev-q-machined'],stdout=f,stderr=subprocess.STDOUT,check=True)
assert hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()==sha
out=dict(native_sha256=sha,all_commands_passed=True,commands=results,logs=str(logs),physical_validation=False)
(R/'output/q17_validation_run.json').write_text(json.dumps(out,indent=2)+'\n')
print('All current geometry commands passed',sha,flush=True)
