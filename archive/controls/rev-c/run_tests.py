from pathlib import Path
import subprocess,sys,json,hashlib
R=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(R/'sizing.py')],check=True)
result=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(R),'-p','test_*.py','-v'],capture_output=True,text=True)
print(result.stdout+result.stderr);assert result.returncode==0
out=dict(passed=True,scope='15policytests plus5YAML/Jinjafixuretests,including672temperature/position/directioncombinations;notliveHomeAssistant,ESPHomefirmwareorelectricalbenchvalidation',
    firmware_delivered=False,pcb_fabricated=False,physical_heat_validated=False,
    sources={n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in ('policy.py','test_policy.py','test_templates.py','home_assistant_package.yaml','sizing.py')},
    existing_motor_core='../rev-b/test_results.json')
(R/'test_results.json').write_text(json.dumps(out,indent=2)+'\n')
