"""Embed the current phone display as a network-free in-conversation fragment."""
from pathlib import Path
import base64,hashlib,json,re,subprocess,tempfile
R=Path(__file__).resolve().parents[2];OUT=R/'output/mobile_private'
D=json.loads((OUT/'scene.json').read_text());full=json.loads((R/'output/model_data.json').read_text())
D['parameters']['pulley_width']=full['parameters']['pulley_width']
kin=(R/'viewer/kinematics.mjs').read_text().replace('export function createKinematics','function createKinematics')
script=(R/'viewer/mobile/preview.js').read_text()
code='(()=>{const SCENE='+json.dumps(D,separators=(',',':'))+';const COMPRESSED='+json.dumps(base64.b64encode((OUT/'scene.bin.gz').read_bytes()).decode())+';\n'+kin+'\n'+script+'\n})();'
html=(R/'viewer/mobile/fragment.html').read_text().replace('/* MOBILE_BUNDLE */',code)
assert len(html.encode())<1000000,('Inline fragment limit',len(html.encode()))
assert not re.search(r'<(?:!doctype|html|head|body)\b',html,re.I)
assert not re.search(r'<script[^>]+src=',html)and not re.search(r'\b(?:fetch|XMLHttpRequest|WebSocket)\s*\(',code)
assert 'http://'not in html and'https://'not in html
assert '\\"'not in html
with tempfile.TemporaryDirectory()as tmp:
 p=Path(tmp)/'viewer.js';p.write_text(code);subprocess.run(['node','--check',str(p)],check=True)
dest=OUT/'interactive_cad_mobile.html';dest.write_text(html)
thread=Path('/Users/sbuss/.codex/visualizations/2026/09/12/01a096de-cb83-7612-b97e-3791e3604c6e/window-opener-mobile.html');thread.write_text(html)
audit=json.loads((OUT/'mesh_audit.json').read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(R/p)==h for p,h in audit['protected_files_unchanged'].items())
report=dict(passed=True,revision='T16.1 mobile display',html_bytes=len(html.encode()),html_sha256=sha(dest),native_sha256=audit['native_sha256'],self_contained=True,HTML_fragment=True,network_requests_required=False,inline_limit_bytes=1000000,native_and_print_files_unchanged=True,browser_interaction_tested=False)
(OUT/'bundle_verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
