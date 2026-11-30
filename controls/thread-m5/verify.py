#!/usr/bin/env python3
"""Targeted M5 release checks; no hardware testing is represented by this report."""
from pathlib import Path
import subprocess,sys,json,hashlib,os,csv,zipfile,argparse
parser=argparse.ArgumentParser();parser.add_argument("--controls-only",action="store_true",help="Firmware/docs-only change: retain manufacturing hash checks;skip fresh KiCad ERC/DRC");args=parser.parse_args()
P=Path(__file__).resolve().parent;env=os.environ.copy();env['KICAD_CONFIG_HOME']='/tmp/transom-kicad-config'
K=env.get('KICAD_CLI','/Volumes/KiCad/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
KP=env.get('KICAD_PYTHON','/Volumes/KiCad/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/Resources/Python.app/Contents/MacOS/Python')
def run(cmd):subprocess.run(list(map(str,cmd)),check=True,env=env)
run([sys.executable,'-m','unittest','discover','-s',P/'tests','-p','test_*.py'])
run(['c++','-std=c++17',P/'tests/controller_test.cpp','-o','/tmp/m5-release-tests']);run(['/tmp/m5-release-tests'])
if not args.controls_only:
 run([K,'sch','erc','--format','json','--exit-code-violations','--output','/tmp/m5-verify-erc.json',P/'hardware/M5.kicad_sch'])
 run([K,'pcb','drc','--format','json','--schematic-parity','--exit-code-violations','--output','/tmp/m5-verify-drc.json',P/'hardware/M5.kicad_pcb'])
 run([KP,P/'verify_hardware.py'])
checks={}
def check(name,result):
 checks[name]=bool(result);assert result,name
for filename,d in json.loads((P/'firmware/manifest.json').read_text())['binaries'].items():check('binary_'+filename,hashlib.sha256((P/'firmware/release'/filename).read_bytes()).hexdigest()==d['sha256'])
for filename,sha in json.loads((P/'firmware/manifest.json').read_text())['sources'].items():check('firmware_source_'+filename,hashlib.sha256((P/filename).read_bytes()).hexdigest()==sha)
for filename,sha in json.loads((P/'manufacturing/manifest.json').read_text()).items():check('export_'+filename,hashlib.sha256((P/filename).read_bytes()).hexdigest()==sha)
c=json.loads((P/'circuit.json').read_text());factory=[x for x in c['components']if x['assembly']=='factory'];cpl=list(csv.DictReader((P/'manufacturing/CPL-JLCPCB.csv').open()))
check('all_49_factory_placements',len(factory)==49 and {x['ref']for x in factory}=={x['Designator']for x in cpl})
check('all_23_factory_skus',len(list(csv.DictReader((P/'manufacturing/BOM-JLCPCB.csv').open())))==23)
with zipfile.ZipFile(P/'manufacturing/M5-gerbers.zip')as z:
 check('gerber_zip_matches_files',all(z.read(f.name)==f.read_bytes()for f in (P/'manufacturing/gerbers').iterdir()))
ledger=json.loads((P.parents[1]/'procurement/2026-10-25/purchase_ledger.json').read_text());check('stock_sum',round(sum(i['line_total']for i in ledger['items']),2)==ledger['stock_subtotal_usd']);check('no_false_delivered_quote',ledger['final_delivered_total_usd']is None)
text=(P/'firmware/M5/M5.ino').read_text();check('wifi_explicit', 'Matter.selectNetwork(MATTER_NETWORK_WIFI)'in text);check('USB_CDC_guard','#if !ARDUINO_USB_CDC_ON_BOOT'in text);check('latched_fault_edge','attachInterrupt(FAULT_PIN,onDriverEdge,FALLING)'in text and 'in.driver_edge=driverEdge'in text);check('atomic_stop','remoteStop.exchange(false)'in text)
result={'validation_scope':'Firmware/host tests and unchanged manufacturing hashes;no fresh KiCad ERC/DRC'if args.controls_only else'Full electronics release including fresh KiCad ERC/DRC','revision':'M5.3','passed':all(checks.values()),'checks':checks,'physical_validation':'Not performed; see COMMISSIONING.md','network':'Matter over Wi-Fi; BLE commissioning; no embedded network credentials','assembly_pricing':'Estimate by user choice; no factory approval or order'}
(P/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(len(checks),'additional release checks passed')
