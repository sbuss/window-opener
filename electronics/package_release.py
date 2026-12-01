"""Portable current build package, with original project-relative links preserved."""
from pathlib import Path
import zipfile,json,hashlib
ROOT=Path(__file__).resolve().parents[1];P=Path(__file__).resolve().parent;R=P/'release';R.mkdir(exist_ok=True)
files=[]
# A positive allowlist prevents superseded board designs from reappearing in
# the current handoff. M5.ses remains untouched in the working repository.
active={'build_firmware.py','setup_toolchain.py','setup_stock_tools.py','verify.py',
 'package_release.py','make_review.py','provision.py','update_ota.py',
 'packaging.json','toolchain.lock.json','verification.json','installation_bom.csv','review.html'}
for p in P.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(P)
 if '__pycache__'in rel.parts or 'build'in rel.parts:continue
 if len(rel.parts)==1 and(p.suffix=='.md'or p.name in active):files.append(p)
 elif rel.parts[0]=='stock'and p.suffix in('.py','.json','.txt'):files.append(p)
 elif rel.parts[:2]==('firmware','M6')and len(rel.parts)==3:files.append(p)
 elif str(rel) in (
  'drawings/make_wiring_manual.py', 'drawings/make_photo_guide.py',
  'drawings/T21-photo-connections.png', 'drawings/output/pdf/T21-photo-connections.pdf',
  'drawings/T21-wiring-1.png',
  'drawings/T21-wiring-2.png', 'drawings/output/pdf/T21-wiring-manual.pdf',
 ):files.append(p)
 elif rel.parts[:2] in [('drawings','photos'),('drawings','photo_wiring')]:files.append(p)
 elif rel.parts[0]=='drawings' and p.name.startswith('T21-photo-wiring') and p.suffix in ('.png','.pdf'):files.append(p)
 elif str(rel)=='firmware/manifest.json':files.append(p)
 elif str(rel)in('tests/controller_test.cpp','tests/smc_test.cpp','reference/purchase_ledger.json','research/vendor/fhac.pdf'):files.append(p)
# Current mechanics,including source/baseline dependencies;no historical releases.
M=ROOT/'mechanical'
for p in M.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(M)
 if any(v in rel.parts for v in ['node_modules','site','__pycache__','mobile_private']):continue
 if p.suffix.lower()in ['.fcbak','.pyc','.log','.ses','.dsn']or p.name.endswith('~')or'.FCStd'in p.name and p.suffix!='.FCStd':continue
 files.append(p)
files.append(ROOT/'README.md');files.extend((ROOT/'docs').rglob('*.md'));files.extend((ROOT/'scripts').glob('*.py'))
# Include only current flashed images;legacy PCB fabrication files are not a build dependency.
files.extend(p for p in (P/'firmware/release').glob('M6*.bin'))
manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(set(files))}
(R/'PACKAGE_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
out=R/'controller-build.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for p in sorted(set(files)):z.write(p,str(p.relative_to(ROOT)))
 z.write(R/'PACKAGE_SHA256.json','PACKAGE_SHA256.json')
with zipfile.ZipFile(out)as z:
 assert z.testzip()is None
 assert all(hashlib.sha256(z.read(name)).hexdigest()==sha for name,sha in manifest.items())
print(len(files),'files;',round(out.stat().st_size/1e6,2),'MB; all packaged hashes verified')
