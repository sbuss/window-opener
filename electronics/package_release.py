"""Portable current build package, with original project-relative links preserved."""
from pathlib import Path
import zipfile,json,hashlib
ROOT=Path(__file__).resolve().parents[1];P=Path(__file__).resolve().parent;R=P/'release';R.mkdir(exist_ok=True)
files=[]
for p in P.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(P)
 if any(v in rel.parts for v in ['release','build','__pycache__']):continue
 if p.suffix.lower()in ['.fcbak','.pyc','.log','.ses','.dsn'] or '.FCStd' in p.name and p.suffix!='.FCStd':continue
 if p.name.endswith('~') or p.suffix in ['.bak']:continue
 files.append(p)
# Current mechanics,including source/baseline dependencies;no historical releases.
M=ROOT/'mechanical'
for p in M.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(M)
 if any(v in rel.parts for v in ['node_modules','site','__pycache__','mobile_private']):continue
 if p.suffix.lower()in ['.fcbak','.pyc','.log','.ses','.dsn']or p.name.endswith('~')or'.FCStd'in p.name and p.suffix!='.FCStd':continue
 files.append(p)
files.append(ROOT/'README.md');files.extend((ROOT/'docs').rglob('*.md'));files.extend((ROOT/'scripts').glob('*.py'))
# Include PCB flashed binary release, excluded above only to prevent own ZIP recursion.
files.extend(p for p in (P/'firmware/release').glob('*.bin'))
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
