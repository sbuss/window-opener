"""Catch mobile exports that delete faces or distort CAD hardware."""
from pathlib import Path
import array, gzip, json, math

R = Path(__file__).resolve().parents[2]
source = json.loads((R / 'output/model_data.json').read_text())
scene = json.loads((R / 'output/mobile_private/scene.json').read_text())
binary = gzip.decompress((R / 'output/mobile_private/scene.bin.gz').read_bytes())
checked = 0
for part in source['parts']:
    if part['group'] in ('axes', 'glazing', 'rejected') or part['name'].startswith('Magnet_capsule') or part['name'] == 'ASA_Roof_cutaway':
        continue
    chunks = [m for m in scene['parts'] if m['name'] == part['name']]
    assert chunks, (part['name'], 'CAD part missing from phone export')
    assert sum(m['indexCount'] for m in chunks) == len(part['faces']) * 3, (
        part['name'], 'CAD faces lost in phone export')
    face_index = 0
    for chunk in chunks:
        positions = array.array('f' if chunk.get('positionType') == 'float32' else 'H')
        size = 4 if positions.typecode == 'f' else 2
        positions.frombytes(binary[chunk['positionOffset']:chunk['positionOffset'] + chunk['vertexCount'] * 3 * size])
        indices = array.array('H')
        indices.frombytes(binary[chunk['indexOffset']:chunk['indexOffset'] + chunk['indexCount'] * 2])
        for offset in range(0, len(indices), 3):
            expected = part['faces'][face_index]
            for j in range(3):
                vertex = indices[offset + j]
                actual = [chunk['minimum'][k] + positions[vertex * 3 + k] * chunk['step'][k] for k in range(3)]
                assert math.dist(actual, part['vertices'][expected[j]]) < 0.0001, (
                    part['name'], face_index, 'CAD surface distorted')
            face_index += 1
            checked += 1
print('Full source surface fidelity:', checked, 'triangles checked')
