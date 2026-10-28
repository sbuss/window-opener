"""Verify GPU packaging preserves every CAD mesh and mechanical release file."""
from pathlib import Path
import array
import hashlib
import json
import re
import subprocess
import sys

R = Path(__file__).resolve().parents[1]
ROOT = R.parents[1]
OUT = R / 'output'
data = json.loads((OUT / 'model_data.json').read_text())
meta = json.loads((OUT / 'scene.json').read_text())
binary = (OUT / 'scene.bin').read_bytes()
checks = {}
checks['same_parameters'] = meta['parameters'] == data['parameters']
checks['all_142_parts'] = len(meta['parts']) == len(data['parts']) == 142
max_error = 0
indices = 0
for old, new in zip(data['parts'], meta['parts']):
    assert all(new[k] == v for k, v in old.items() if k not in ('vertices', 'faces'))
    start = new['positionOffset']
    positions = array.array('f')
    positions.frombytes(binary[start:start + new['vertexCount'] * 12])
    if sys.byteorder != 'little':
        positions.byteswap()
    err = max(abs(a-b) for a,b in zip(positions, (x for v in old['vertices'] for x in v)))
    max_error = max(err, max_error)
    kind = 'H' if new['indexType'] == 'uint16' else 'I'
    idx = array.array(kind)
    start = new['indexOffset']
    idx.frombytes(binary[start:start + new['indexCount'] * idx.itemsize])
    if sys.byteorder != 'little':
        idx.byteswap()
    assert list(idx) == [i for face in old['faces'] for i in face]
    indices += len(idx)
checks['all_triangle_indices_exact'] = indices == 684082 * 3
checks['float32_error_under_0_00004mm'] = max_error < .00004
checks['no_decimation'] = sum(p['vertexCount'] for p in meta['parts']) == 342672
# Compare to the committed mechanical milestone, including its source meshes.
paths = [OUT / 'model_data.json', R / 'cad', R / 'print', R / 'mount_bom.csv']
preserved = []
for path in paths:
    for file in sorted(path.rglob('*')) if path.is_dir() else [path]:
        if not file.is_file() or file.suffix in ('.FCBak', '.pyc'):
            continue
        relative = file.relative_to(ROOT)
        old = subprocess.check_output(['git', 'show', f'c902a02:{relative}'], cwd=ROOT)
        assert hashlib.sha256(old).digest() == hashlib.sha256(file.read_bytes()).digest(), relative
        preserved.append(str(relative))
checks['mechanical_release_unchanged'] = True
links = []
for file in (OUT / 'motion_review.html', OUT / 'render.html'):
    text = file.read_text()
    for uri in re.findall(r'(?:href|src|data-scene|data-buffer)=["\']([^"\']+)', text):
        if uri.startswith(('http:', 'https:', '#', 'data:')):
            continue
        target = (file.parent / uri.split('?')[0]).resolve()
        assert target.exists(), target
        links.append(str(target))
checks['all_page_assets_local_and_present'] = True
for file in (R / 'viewer').glob('*.mjs'):
    subprocess.run(['node', '--check', str(file)], check=True)
checks['javascript_syntax'] = True
report = dict(passed=all(checks.values()), checks=checks,
              exact_triangles=indices // 3, max_float32_error_mm=max_error,
              local_links_checked=len(links), preserved_files=preserved)
(OUT / 'viewer_verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
assert report['passed']
