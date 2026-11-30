"""Loopback-only review with an explicit per-file allowlist."""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import mimetypes
R=Path(__file__).resolve().parent;allowed={}
for folder in ('output','cad','machining','research','print','sendcutsend'):
 for p in (R/folder).iterdir():
  if p.suffix in ('.html','.json','.png','.svg','.step','.FCStd','.zip','.md','.csv','.dxf','.stl'):allowed['/'+folder+'/'+p.name]=p
for p in R.glob('*.md'):allowed['/'+p.name]=p
allowed['/baseline.FCStd']=R.parent/'rev-s1-slotted-spring/cad/transom_hybrid_rev_s1.FCStd'
class Handler(BaseHTTPRequestHandler):
 def setup(self):super().setup();self.connection.settimeout(20)
 def do_GET(self):
  path=unquote(urlsplit(self.path).path)
  if path=='/':self.send_response(302);self.send_header('Location','/output/comparison.html');self.end_headers();return
  p=allowed.get(path)
  if p is None or not p.is_file():self.send_error(404);return
  data=p.read_bytes();typ=mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
  self.send_response(200);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
 def log_message(self,*args):pass
print('S http://127.0.0.1:8780/output/comparison.html',flush=True)
ThreadingHTTPServer(('127.0.0.1',8780),Handler).serve_forever()
