from pathlib import Path
import subprocess,tempfile,json,hashlib
R=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix='transom-controls-') as t:
 exe=Path(t)/'test_controller'
 subprocess.run(['clang++','-std=c++17','-Wall','-Wextra','-Werror','-fsanitize=address,undefined','-g',str(R/'test_controller.cpp'),'-o',str(exe)],check=True)
 result=subprocess.check_output([str(exe)],text=True).strip()
assert result=='19 control scenarios and 48 hardware-gate truth cases passed'
report=dict(scope='Host-only control core and Boolean hardware model; no embedded build, electrical validation or firmware flash',result=result,passed=True,hardware_validated=False,firmware_delivered=False,files={n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in ['controller.hpp','test_controller.cpp']})
(R/'test_results.json').write_text(json.dumps(report,indent=2)+'\n')
print(result)
