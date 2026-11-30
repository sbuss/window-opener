"""Lossless display mesh packing; never regenerate CAD or simplify hardware."""
from pathlib import Path
import array, gzip, hashlib, json, re, sys

R = Path(__file__).resolve().parents[2]
OUT = R / 'output/mobile_private'
OUT.mkdir(exist_ok=True)
D = json.loads((R / 'output/model_data.json').read_text())
colors = json.loads((R / 'output/scene.json').read_text())['displayColors']
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
protected = [R / 'cad/transom_t17.FCStd', R / 'cad/transom_t17.step', R / 'output/model_data.json', *sorted((R / 'print').glob('*.stl'))]
before = {str(p.relative_to(R)): sha(p) for p in protected}
kinematics = (R / 'viewer/kinematics.mjs').read_text()
keys = set(re.findall(r'P\.([A-Za-z_][A-Za-z_0-9]*)', kinematics))
P = {k: D['parameters'][k] for k in sorted(keys)}
P['pulley_width'] = D['parameters']['pulley_width']
parts, binary = [], bytearray()

def emit(q, vertex_ids, faces):
    vertices = [q['vertices'][i] for i in vertex_ids]
    positions = array.array('f', (x for v in vertices for x in v))
    indices = array.array('H', (i for f in faces for i in f))
    if sys.byteorder != 'little':
        positions.byteswap(); indices.byteswap()
    while len(binary) % 4:
        binary.append(0)
    bounds = [[min(v[k] for v in vertices) for k in range(3)], [max(v[k] for v in vertices) for k in range(3)]]
    m = {k: q[k] for k in ('name', 'group', 'spring_moving', 'arm_moving', 'flex_index') if k in q}
    m.update(color=colors.get(q['name'], q['color']), minimum=[0, 0, 0], step=[1, 1, 1], maximum=bounds[1], bounds=bounds, positionType='float32', vertexCount=len(vertices), indexCount=len(indices), positionOffset=len(binary))
    binary.extend(positions.tobytes())
    m['indexOffset'] = len(binary)
    binary.extend(indices.tobytes())
    parts.append(m)

for q in D['parts']:
    if q['group'] in ('axes', 'glazing', 'rejected') or q['name'].startswith('Magnet_capsule') or q['name'] == 'ASA_Roof_cutaway':
        continue
    # Split only the index domain for WebGL1 compatibility. Every original
    # triangle is retained, in order, with its original vertices and winding.
    mapping, vertex_ids, faces = {}, [], []
    for face in q['faces']:
        if len(mapping) + sum(i not in mapping for i in face) > 65535:
            emit(q, vertex_ids, faces)
            mapping, vertex_ids, faces = {}, [], []
        for i in face:
            if i not in mapping:
                mapping[i] = len(vertex_ids); vertex_ids.append(i)
        faces.append([mapping[i] for i in face])
    if faces:
        emit(q, vertex_ids, faces)

(OUT / 'scene.json').write_text(json.dumps(dict(parameters=P, parts=parts), separators=(',', ':')))
(OUT / 'scene.bin.gz').write_bytes(gzip.compress(binary, compresslevel=9, mtime=0))
assert all(sha(R / p) == h for p, h in before.items())
report = dict(passed=True, display_only=True, source_mesh_sha256=sha(R / 'output/model_data.json'), native_sha256=sha(R / 'cad/transom_t17.FCStd'), protected_files_unchanged=before, original_triangle_count=sum(len(p['faces']) for p in D['parts']), display_triangle_count=sum(p['indexCount'] // 3 for p in parts), geometry_simplified=False, coordinate_type='float32', LOD=[], compressed_bytes=(OUT / 'scene.bin.gz').stat().st_size, raw_bytes=len(binary), omitted='Axes, glazing, rejected reference geometry and unused lid section only; all displayed CAD faces are retained.')
(OUT / 'mesh_audit.json').write_text(json.dumps(report, indent=2) + '\n')
print('PHONE_SCENE', report['display_triangle_count'], 'triangles;', report['compressed_bytes'], 'compressed bytes')
