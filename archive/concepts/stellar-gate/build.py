"""Create the inline review and matching standalone SVG material previews.

The small DOM harness uses the same renderer as the inline review. No separate
geometry implementation can drift from the displayed default.
"""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def build():
    data = json.loads((ROOT/'data/nearby-systems.json').read_text())
    params = json.loads((ROOT/'parameters.json').read_text())
    wedding = json.loads((ROOT/'data/wedding-sky.json').read_text())
    script = (ROOT/'gate-scene.js').read_text()
    fragment = (ROOT/'template.html').read_text().replace('__SYSTEMS__', json.dumps(data, separators=(',', ':'))).replace('__PARAMETERS__', json.dumps(params)).replace('__WEDDING__', json.dumps(wedding, separators=(',', ':'))).replace('__SCRIPT__', script)
    (ROOT/'stellar-gate.html').write_text(fragment)
    harness = r'''
const fs = require('fs');
const folder = process.argv[1];
const data = fs.readFileSync(folder+'/data/nearby-systems.json','utf8');
const original = JSON.parse(fs.readFileSync(folder+'/parameters.json','utf8'));
const wedding = fs.readFileSync(folder+'/data/wedding-sky.json','utf8');
const script = fs.readFileSync(folder+'/gate-scene.js','utf8');
for (const mode of ['hemisphere','compressed','wedding']) {
 const elements = {};
 const element = key => elements[key] || (elements[key]={textContent:'',innerHTML:'',value:'',checked:false,addEventListener(){},querySelectorAll(){return [];}});
 element('[data-systems]').textContent=data;
 element('[data-parameters]').textContent=JSON.stringify({...original,default_projection:mode});
 element('[data-wedding]').textContent=wedding;
 const root={querySelector:element};
 global.document={getElementById:()=>root};
 global.window={addEventListener(){}};
 eval(script);
 fs.writeFileSync(folder+'/'+mode+'-concept.svg',element('[data-scene]').innerHTML);
}
'''
    subprocess.run(['node', '-e', harness, str(ROOT)], check=True)
    for mode in ('hemisphere','compressed','wedding'):
        subprocess.run(['rsvg-convert', '-w', '1080', '-o', str(ROOT/f'{mode}-concept.png'), str(ROOT/f'{mode}-concept.svg')], check=True)
    print('Built inline review and three matching SVG/PNG concept views.')


if __name__ == '__main__':
    build()
