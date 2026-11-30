"""Package unchanged CAD meshes as indexed GPU buffers and a local Three.js page."""
from pathlib import Path
import array
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent


def function(source, name):
    start = source.index('function ' + name + '(')
    body = source.index('{', start)
    depth = 1
    end = body + 1
    while depth:
        depth += (source[end] == '{') - (source[end] == '}')
        end += 1
    return source[start:end]


def build(source, data, output):
    # Keep the established motion equations, independently test their affine GPU
    # representation. No native CAD, tessellation or manufacturing file changes.
    names = ['solve', 'body', 'spring', 'limitDep', 'transformPart']
    functions = '\n'.join(function(source, n) for n in names)
    functions = functions.replace('spring(p,m)', 'spring(p,m,releaseDegrees)')
    functions = functions.replace("+el('release').value", 'releaseDegrees')
    functions = functions.replace('transformPart(p,m,s,theta)',
                                  'transformPart(p,m,s,theta,releaseDegrees=0)')
    (HERE / 'kinematics.mjs').write_text(
        '/* Motion equations retained from the T12 CAD review. */\n'
        'export function createKinematics(P){\n' + functions +
        '\nreturn {solve,body,spring,limitDep,transformPart};\n}\n')

    binary = bytearray()
    # Display palette is separate from the preserved CAD geometry/part metadata.
    printed = {'ASA_Main_tray','ASA_Roof_bridge','ASA_Front_jaw','ASA_Rear_hanger',
               'Hall_carrier_ASA','ASA_Main_tray_cutaway','ASA_Roof_cutaway',
               'LIMIT_collar_half_A','LIMIT_collar_half_B'}
    display_colors = {}
    for part in data['parts']:
        name = part['name']
        if name in printed or name.startswith('Magnet_capsule_'):
            display_colors[name] = [.24,.55,.68]
        elif name.startswith('ASA_'):
            display_colors[name] = [.81,.84,.88]
    for name in display_colors:
        if name.startswith('ASA_metal_eye_'):display_colors[name]=[.30,.33,.36]
    for part in data['parts']:
        if part['name'].startswith(('Stock_front','Stock_spring','Strap_','Spring_')):display_colors[part['name']]=[.73,.76,.79]
    metadata = {'parameters': data['parameters'], 'parts': [],
                'displayColors': display_colors}
    for part in data['parts']:
        entry = {k: v for k, v in part.items() if k not in ('vertices', 'faces')}
        points = array.array('f', (n for v in part['vertices'] for n in v))
        kind = 'H' if len(part['vertices']) <= 65536 else 'I'
        indices = array.array(kind, (i for f in part['faces'] for i in f))
        if sys.byteorder != 'little':
            points.byteswap()
            indices.byteswap()
        while len(binary) % 4:
            binary.append(0)
        entry['positionOffset'] = len(binary)
        entry['vertexCount'] = len(part['vertices'])
        binary.extend(points.tobytes())
        entry['indexOffset'] = len(binary)
        entry['indexCount'] = len(indices)
        entry['indexType'] = 'uint16' if kind == 'H' else 'uint32'
        binary.extend(indices.tobytes())
        entry['bounds'] = [[min(p[i] for p in part['vertices']) for i in range(3)],
                           [max(p[i] for p in part['vertices']) for i in range(3)]]
        metadata['parts'].append(entry)
    (output / 'scene.bin').write_bytes(binary)
    (output / 'scene.json').write_text(json.dumps(metadata, separators=(',', ':')))
    metadata_hash = hashlib.sha256((output / 'scene.json').read_bytes()).hexdigest()[:12]
    binary_hash = hashlib.sha256(binary).hexdigest()[:12]
    module_hash = hashlib.sha256((HERE / 'three-viewer.mjs').read_bytes() +
                                  (HERE / 'kinematics.mjs').read_bytes() +
                                  (HERE / 'camera-framing.mjs').read_bytes()).hexdigest()[:12]
    page = source[:source.index('<script>')]
    page = page.replace('id="crank" type="range" min="-68" max="48" step=".5"',
                        'id="crank" type="range" min="-68" max="48" step=".01"')
    page = page.replace('Corrected housing-pivot motion', 'Interactive CAD model')
    page = page.replace('</aside>', '''<details id="diagnostics"><summary>Viewer performance</summary>
<p id="renderer-status" role="status">Loading GPU meshes…</p>
<button id="benchmarkRun">Measure orbit</button>
<pre id="benchmarkResult" style="white-space:pre-wrap;font-size:11px"></pre></details></aside>''')
    page += f'''<script type="module" src="../viewer/three-viewer.mjs?v={module_hash}"
data-scene="scene.json?v={metadata_hash}" data-buffer="scene.bin?v={binary_hash}"></script></html>'''
    sys.path.insert(0, str(HERE.parents[2] / 'research/viewer_runtime'))
    from portable import package
    page, portable = package(page, HERE, output)
    (output / 'motion_review.html').write_text(page)
    render = page.replace('</style>',
        'aside{display:none}.layout{display:block;height:calc(100vh - 92px)}'
        '.model-stage{height:calc(100vh - 92px)!important;max-height:none}'
        'canvas{height:100%!important;width:100%!important}'
        'header{height:92px;padding:18px 26px}</style>')
    render = render.replace('value="18"', 'value="48"').replace(
        'Clamp-on limits · No flange drilling', 'Clamp-on limits · One metal clamp')
    (output / 'render.html').write_text(render)
    (output / 'renderer_manifest.json').write_text(json.dumps({
        'renderer': 'Three.js r180 WebGLRenderer, retained indexed buffers',
        'parts': len(data['parts']),
        'vertices': sum(len(p['vertices']) for p in data['parts']),
        'triangles': sum(len(p['faces']) for p in data['parts']),
        'source_model_sha256': hashlib.sha256((output / 'model_data.json').read_bytes()).hexdigest(),
        'scene_bytes': len(binary),
        'geometry_simplified': False,
        'portable': portable,
        'runtime_network_dependencies': [],
    }, indent=2) + '\n')
