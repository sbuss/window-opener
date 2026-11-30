"""Portable current build package, with original project-relative links preserved."""
from pathlib import Path
import zipfile,json,hashlib
ROOT=Path(__file__).resolve().parents[2];P=Path(__file__).resolve().parent;R=P/'release';R.mkdir(exist_ok=True)
files=[]
for p in P.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(P)
 if any(v in rel.parts for v in ['release','build','__pycache__']):continue
 if p.suffix.lower()in ['.fcbak','.pyc','.log','.ses','.dsn'] or '.FCStd' in p.name and p.suffix!='.FCStd':continue
 if p.name.endswith('~') or p.suffix in ['.bak']:continue
 files.append(p)
T=ROOT/'revisions/rev-t9-value-drive'
for folder in ('cad','machining','sendcutsend','print','output'):
 for p in (T/folder).iterdir():
  if not p.is_file():continue
  if p.suffix not in ('.py','.json','.FCStd','.step','.stl','.dxf','.txt','.md','.zip','.html','.svg','.png'):continue
  if p.name.endswith('.zip')and p.name not in ('sendcutsend_rev_t9.zip','asa_print_rev_t9.zip'):continue
  files.append(p)
files.extend(p for p in T.glob('*.md'))
files.extend(p for p in (ROOT/'procurement/2026-10-25').iterdir()if p.is_file())
files.extend(ROOT/p for p in ('CURRENT_MODEL.md','PARTS_TO_BUY.md','VERSION_HISTORY.md'))
# Include currentT17 handoff assets;retainT9 only as preserved reference material.
M=ROOT/'revisions/rev-t17-bearing-spring'
for folder in ('cad','print','output'):
 for p in (M/folder).iterdir():
  if p.is_file()and p.suffix in ('.py','.json','.FCStd','.step','.stl','.txt','.html','.png','.zip')and not p.name.endswith(('.FCBak','.tar.gz')):files.append(p)
files.extend(p for p in M.iterdir()if p.is_file()and p.suffix in ('.md','.csv','.py'))

# Include PCB flashed binary release, excluded above only to prevent own ZIP recursion.
files.extend(p for p in (P/'firmware/release').glob('*.bin'))
manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(set(files))}
(R/'PACKAGE_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
out=R/'M5.3-build-package.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for p in sorted(set(files)):z.write(p,str(p.relative_to(ROOT)))
 z.write(R/'PACKAGE_SHA256.json','PACKAGE_SHA256.json')
with zipfile.ZipFile(out)as z:
 assert z.testzip()is None
 assert all(hashlib.sha256(z.read(name)).hexdigest()==sha for name,sha in manifest.items())
print(len(files),'files;',round(out.stat().st_size/1e6,2),'MB; all packaged hashes verified')
