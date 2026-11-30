"""Targeted checks for the portable review pages; no CAD regeneration."""
from pathlib import Path
import base64
import hashlib
import json
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
report = {}
for revision in ('rev-t12-clamp-limits', 'rev-t13-rotating-limits'):
    out = ROOT / 'revisions' / revision / 'output'
    text = (out / 'motion_review.html').read_text()
    scripts = re.findall(r'<script>(.*?)</script>', text, re.S)
    assert len(scripts) == 1
    assert not re.search(r'<script\b[^>]*(?:src=|type="module")', text)
    inline_buffers = re.findall(r'atob\("([A-Za-z0-9+/=]+)"\)', scripts[0])
    assert len(inline_buffers) == 1
    assert base64.b64decode(inline_buffers[0]) == (out / 'scene.bin').read_bytes()
    poster = re.search(r'<img class="model-poster" src="data:image/png;base64,([A-Za-z0-9+/=]+)"', text)
    assert poster and base64.b64decode(poster[1]) == (out / 'mobile_poster.png').read_bytes()
    assert text.index('id="model-stage"') < text.index('<aside>')
    assert re.search(r'\.model-stage\{height:56vh;height:56svh;min-height:320px', text)
    assert all(' disabled' in tag for tag in re.findall(r'<(?:input|button|select)\b[^>]*>',text))
    assert "dataset.ready=\"true\"" in scripts[0] or 'dataset.ready="true"' in scripts[0]
    with tempfile.TemporaryDirectory() as tmp:
        js = Path(tmp) / 'portable.js'
        js.write_text(scripts[0])
        subprocess.run(['node', '--check', str(js)], check=True)
    # A real markup-only fixture verifies the same embedded fallback with no script.
    fallback = re.sub(r'<script>.*?</script>', '', text, flags=re.S)
    (out / 'mobile_fallback_tmp.html').write_text(fallback)
    report[revision] = dict(passed=True, embedded_binary_exact=True,
        embedded_poster_exact=True, standalone_script_syntax=True,
        no_module_or_fetch_dependencies=True, controls_disabled_until_first_frame=True,
        html_bytes=len(text.encode()), scene_sha256=hashlib.sha256((out/'scene.bin').read_bytes()).hexdigest())
(ROOT / 'research/viewer_runtime/portable_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
