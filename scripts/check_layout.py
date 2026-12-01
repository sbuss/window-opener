"""Check current entry points,documentation links and the minimal print handoff."""
from pathlib import Path
import ast,json,re,urllib.parse,zipfile
ROOT=Path(__file__).resolve().parents[1]
required=['README.md','mechanical/cad/assembly.FCStd','mechanical/cad/assembly.step','mechanical/print/opener-print-files.zip','mechanical/index.html','electronics/stock/modules.json','electronics/firmware/M6/M6.ino','electronics/firmware/release/M6.ino.merged.bin','electronics/firmware/release/M6.ino.signed.bin','electronics/release/controller-build.zip','docs/parts.md']
for p in required:assert(ROOT/p).is_file(),p
assert not any((ROOT/p).exists()for p in ['revisions','controls','cad','output'])
files=[ROOT/'README.md',*sorted((ROOT/'docs').glob('*.md')),*sorted((ROOT/'electronics').glob('*.md')),*(ROOT/'mechanical'/p for p in ['README.md','BUILDING.md','ASSEMBLY.md','SENSOR_BOARD.md'])]
links=0
for p in files:
 for uri in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if '://'in uri or uri.startswith('#'):continue
  target=p.parent/urllib.parse.unquote(uri.split('#')[0]);assert target.exists(),(p,uri);links+=1
for base in ['mechanical','electronics','scripts']:
 for p in(ROOT/base).rglob('*.py'):
  if any(v in p.parts for v in ['node_modules','site','reference']):continue
  ast.parse(p.read_text(),filename=str(p))
with zipfile.ZipFile(ROOT/'mechanical/print/opener-print-files.zip')as z:
 assert len(z.namelist())==5 and sum(p.endswith('.stl')for p in z.namelist())==4 and z.testzip()is None
print(f'Layout verified:{len(required)} entry points,{links} documentation links,four-STL printer handoff')
