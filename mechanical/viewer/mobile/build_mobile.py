"""Embed full CAD detail for the private phone browser viewer."""
from pathlib import Path
import base64,hashlib,json,re,subprocess,tempfile,argparse
parser=argparse.ArgumentParser();parser.add_argument("--site-checkout",type=Path,help="Explicit privateSite source checkout to update after opening its source workflow");args=parser.parse_args()
R=Path(__file__).resolve().parents[2];OUT=R/'output/mobile_private'
D=json.loads((OUT/'scene.json').read_text());full=json.loads((R/'output/model_data.json').read_text())
D['parameters']['pulley_width']=full['parameters']['pulley_width']
kin=(R/'viewer/kinematics.mjs').read_text().replace('export function createKinematics','function createKinematics')
script=(R/'viewer/mobile/preview.js').read_text()
code='(()=>{const SCENE='+json.dumps(D,separators=(',',':'))+';const COMPRESSED='+json.dumps(base64.b64encode((OUT/'scene.bin.gz').read_bytes()).decode())+';\n'+kin+'\n'+script+'\n})();'
html=(R/'viewer/mobile/fragment.html').read_text().replace('/* MOBILE_BUNDLE */',code)
# The private browser page is not constrained by the chat embed byte limit.
assert not re.search(r'<(?:!doctype|html|head|body)\b',html,re.I)
assert not re.search(r'<script[^>]+src=',html)and not re.search(r'\b(?:fetch|XMLHttpRequest|WebSocket)\s*\(',code)
assert 'http://'not in html and'https://'not in html
assert '\\"'not in html
with tempfile.TemporaryDirectory()as tmp:
 p=Path(tmp)/'viewer.js';p.write_text(code);subprocess.run(['node','--check',str(p)],check=True)
dest=OUT/'interactive_cad_mobile.html';dest.write_text(html)
page=(R/'viewer/mobile/phone_page.html').read_text().replace('<!-- CAD_CONTENT -->',html)
(OUT/'index.html').write_text(page)
if args.site_checkout:
 site=args.site_checkout/'dist';site.mkdir(parents=True,exist_ok=True);(site/'index.html').write_text(page)
audit=json.loads((OUT/'mesh_audit.json').read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(R/p)==h for p,h in audit['protected_files_unchanged'].items())
report=dict(passed=True,revision='T17.2 mobile display',html_bytes=len(html.encode()),html_sha256=sha(dest),native_sha256=audit['native_sha256'],self_contained=True,HTML_fragment=True,network_requests_required=False,geometry_simplified=False,delivery='private browser page',native_and_print_files_unchanged=True,browser_interaction_tested=False)
(OUT/'bundle_verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
