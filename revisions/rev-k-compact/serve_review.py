"""Loopback-only preview; explicit file allowlist, no directory browsing."""
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import mimetypes
R=Path(__file__).resolve().parent
FILES={'/':R/'output/comparison.html'}
for name in ('comparison.html','old_compare.html','new_compare.html','motion_review.html','comparison.png','cut_layout.png','verification.json','delivery_checks.json'):
 FILES['/output/'+name]=R/'output'/name
for name in ('README.md','PARTS_LIST.md','parts_list.csv'):FILES['/'+name]=R/name
for name in ('transom_compact_rev_k.FCStd','transom_compact_rev_k.step'):FILES['/cad/'+name]=R/'cad'/name
for name in ('README.md','manifest.json','K01_base.dxf','K01_base.step','K02_moving_cheek.dxf','K02_moving_cheek.step','K03_saddle.dxf','K03_saddle.step','K04_cap.dxf','K04_cap.step','K05_spring_rail.dxf','K05_spring_rail.step'):FILES['/cut-files/'+name]=R/'cut-files'/name
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  path=unquote(urlsplit(self.path).path)
  if path=='/':self.send_response(302);self.send_header('Location','/output/comparison.html');self.end_headers();return
  file=FILES.get(path)
  if file is None or not file.is_file():self.send_error(404);return
  data=file.read_bytes();typ=mimetypes.guess_type(file.name)[0] or 'application/octet-stream'
  self.send_response(200);self.send_header('Content-Type',typ+('; charset=utf-8' if typ.startswith('text/') else ''));self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
 def log_message(self,*args):pass
print('Rev K review: http://127.0.0.1:8768/output/comparison.html',flush=True)
HTTPServer(('127.0.0.1',8768),Handler).serve_forever()
