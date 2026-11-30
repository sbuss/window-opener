"""Loopback-only revision review; no directory listing or arbitrary file serving."""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import mimetypes
R=Path(__file__).resolve().parent
allowed={}
for folder in ('output','cad','machining','reference','research','audit'):
 for p in (R/folder).iterdir():
  if p.suffix in ('.html','.json','.png','.svg','.step','.FCStd','.zip','.md','.csv','.dxf'):allowed['/'+folder+'/'+p.name]=p
for n in ('README.md','PARTS_CHANGES.md','PARTS_LIST.md','MANUFACTURING.md','PRICING.md','Q7_INTERFACE_CONTROL.md','Q8_INTERFACE_CONTROL.md','Q9_INTERFACE_CONTROL.md','Q10_INTERFACE_CONTROL.md','Q11_INTERFACE_CONTROL.md','Q12_INTERFACE_CONTROL.md','Q13_INTERFACE_CONTROL.md','Q14_INTERFACE_CONTROL.md','Q15_INTERFACE_CONTROL.md','Q16_INTERFACE_CONTROL.md','Q17_INTERFACE_CONTROL.md','LOAD_PATH_AUDIT.md','SENDCUTSEND_FEASIBILITY.md'):allowed['/'+n]=R/n
for n in ('BOARD_DESIGN.md','THERMAL_AUDIT.md','THERMAL_REQUIREMENTS.md'):allowed['/controls/rev-b/'+n]=R.parents[1]/'controls/rev-b'/n
for n in ('transom_value_rev_p.FCStd','transom_value_rev_p.step'):allowed['/revisions/rev-p-value/cad/'+n]=R.parent/'rev-p-value/cad'/n
for n in ('verification.json','delivery_checks.json','support_checks.json','comparison.png','cutaway.png','motion_pose.png'):
 allowed['/output/'+n]=R/'output'/n
for p in (R.parents[1]/'controls/rev-c').iterdir():
 if p.suffix in ('.md','.csv','.json','.svg','.yaml','.py','.txt'):allowed['/controls/rev-c/'+p.name]=p
class Handler(BaseHTTPRequestHandler):
 def setup(self):
  super().setup()
  self.connection.settimeout(20)
 def do_GET(self):
  path=unquote(urlsplit(self.path).path)
  if path=='/':self.send_response(302);self.send_header('Location','/output/comparison.html');self.end_headers();return
  p=allowed.get(path)
  if not p or not p.is_file():self.send_error(404);return
  data=p.read_bytes();typ=mimetypes.guess_type(p.name)[0] or 'application/octet-stream';self.send_response(200);self.send_header('Content-Type',typ+('; charset=utf-8' if typ.startswith('text/') else ''));self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
 def log_message(self,*args):pass
print('Rev Q: http://127.0.0.1:8775/output/comparison.html',flush=True)
ThreadingHTTPServer(('127.0.0.1',8775),Handler).serve_forever()
