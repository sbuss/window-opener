"""Targeted consistency checks for the R2 CAD delivery; no physical claims."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import ast, csv, hashlib, json, re, shutil, subprocess, tempfile, zipfile

R = Path(__file__).resolve().parent
ROOT = R.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
native = R / 'cad/transom_hanger_rev_r2.FCStd'
fingerprint = sha(native)
reports = ('build_report', 'comparison_metrics', 'export_verification',
           'geometry_checks', 'load_checks', 'stock_shaft_checks')
for name in reports:
    report = json.loads((R / 'output' / (name + '.json')).read_text())
    assert report['native_sha256'] == fingerprint, name
    if name in ('export_verification', 'geometry_checks', 'load_checks'):
        assert report['pass_all'], name
    if name == 'export_verification':
        assert report['checker_sha256'] == sha(ROOT / 'research/verify_exports.py')
    if name == 'stock_shaft_checks':
        assert report['nominal_interface_pass'] and not report['strength_capacity_confirmed']
baseline = ROOT / 'revisions/rev-q-machined/cad/transom_machined_rev_q.FCStd'
assert sha(baseline) == '489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d'
params = json.loads((R / 'cad/parameters.json').read_text())
data = json.loads((R / 'output/model_data.json').read_text())
assert params == data['parameters']
assert params['compression_spring_sku'] == '2006N318'
assert not {'spring_sku', 'pivot_pin_sku', 'clamp_sku', 'hinge_x'} & params.keys()
assert params['shaft_sku']=='2101-0006-0060'
names = {q['name'] for q in data['parts']}
assert not any(n.startswith(('Internal_', 'Rear_drop_', 'Pivot_end_', 'Extension_spring_')) for n in names)
assert {'Stock_rear_hinge_fixed_leaf', 'Stock_rear_hinge_moving_leaf',
        'Front_compression_spring', 'Rear_bent_hanger'} <= names

bom = json.loads((R / 'output/bom.json').read_text())
with (R / 'output/bom.csv').open() as f:
    csv_rows = list(csv.DictReader(f))
assert len(bom) == len(csv_rows) == 77
assert len({q['id'] for q in bom}) == len(bom)
by_id={q['id']:q for q in bom}
assert by_id['D11']['sku']=='2101-0006-0060' and by_id['D11']['quantity']==1
assert by_id['D11']['pack_price_usd']==3.39
assert not {'F41','F42','R06_axle'} & by_id.keys()
stock_part=next(q for q in data['parts'] if q['name']=='Stock_6mm_D_shaft')
assert stock_part['sku']=='2101-0006-0060'
for a, b in zip(bom, csv_rows):
    for key, val in a.items():
        assert str(val) == b[key], (a['id'], key)
    assert a['url'] and a['sku'] and a['quantity'] > 0
    if isinstance(a['pack_size'], int) and isinstance(a['packs'], int):
        assert a['packs'] * a['pack_size'] >= a['quantity']
    else:
        assert a['pack_size'] == '' and a['packs'] == 'Check seller'
    if not a['url'].startswith('http'):
        assert (R / a['url']).is_file(), a['url']

links = 0
scripts = 0
node = shutil.which('node')
assert node, 'Node runtime is required for viewer syntax checks'
with tempfile.TemporaryDirectory(prefix='r1-viewer-') as tmp:
    for page in (R / 'output').glob('*.html'):
        content = page.read_text()
        for href in re.findall(r'(?:href|src)="([^"]+)"', content):
            u = urlsplit(href)
            if u.scheme or not u.path:
                continue
            target = baseline if u.path == '/baseline.FCStd' else (
                R / unquote(u.path).lstrip('/') if u.path.startswith('/')
                else page.parent / unquote(u.path))
            assert target.is_file(), (page.name, href)
            links += 1
        for text in re.findall(r'<script[^>]*>(.*?)</script>', content, re.S):
            scripts += 1
            script = Path(tmp) / (str(scripts) + '.js')
            script.write_text(text)
            subprocess.run([node, '--check', str(script)], check=True,
                           capture_output=True, text=True)
for path in R.rglob('*.py'):
    ast.parse(path.read_text(), filename=str(path))

manifest = json.loads((R / 'machining/manifest.json').read_text())
assert manifest['manufacturing_release'] is False
assert len(manifest['parts']) == 5
assert sum(q['process']=='CNC milling' for q in manifest['parts'])==2
with zipfile.ZipFile(R / 'machining/rev-r2-review.zip') as zf:
    for part in manifest['parts']:
        name = part['quote_step']
        assert zf.read(name) == (R / 'machining' / name).read_bytes()
        if part.get('flat_dxf'):
            name = part['flat_dxf']
            assert zf.read(name) == (R / 'machining' / name).read_bytes()
    for name in ('MANUFACTURING.md', 'PARTS_LIST.md', 'STOCK_SHAFT.md', 'machining/manifest.json'):
        assert zf.read(Path(name).name) == (R / name).read_bytes()
result = dict(native_sha256=fingerprint, baseline_preserved=True,
              matching_reports=len(reports), bom_rows=len(bom),
              unresolved_pack_rows=[q['id'] for q in bom if q['pack_size'] == ''],
              local_html_links=links, viewer_scripts=scripts,
              source_syntax=True, archive_matches=True,
              physical_validation=False, manufacturing_release=False,
              source_sha256={str(p.relative_to(R)): sha(p)
                             for p in R.rglob('*.py')}, pass_all=True)
(R / 'output/delivery_checks.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
