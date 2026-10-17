"""Loopback-only video player with byte ranges;explicit deliverable allowlist."""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import mimetypes,re
ROOT=Path(__file__).resolve().parents[2]/'output/design_history'
ALLOWED={'index.html','transom_design_evolution.mp4','captions.vtt','poster.jpg','first-version.jpg','current-version.jpg','chapter_contact_sheet.jpg','TRANSCRIPT.md','README.md','manifest.json','verification.json'}
class Handler(BaseHTTPRequestHandler):
 def do_HEAD(self):self.deliver(False)
 def do_GET(self):self.deliver(True)
 def deliver(self,body):
  name=unquote(urlsplit(self.path).path).lstrip('/') or 'index.html'
  if name not in ALLOWED or not (ROOT/name).is_file():self.send_error(404);return
  p=ROOT/name;size=p.stat().st_size;lo=0;hi=size-1;status=200
  r=self.headers.get('Range')
  if r:
   match=re.fullmatch(r'bytes=(\d*)-(\d*)',r)
   if not match:self.send_error(416);return
   a,b=match.groups()
   if not a and b:lo=max(0,size-int(b))
   else:lo=int(a or 0);hi=min(size-1,int(b)) if b else size-1
   if lo>hi or lo>=size:self.send_response(416);self.send_header('Content-Range',f'bytes */{size}');self.end_headers();return
   status=206
  self.send_response(status);self.send_header('Content-Type','text/vtt' if p.suffix=='.vtt' else mimetypes.guess_type(name)[0] or 'application/octet-stream');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Length',str(hi-lo+1));self.send_header('Cache-Control','no-store')
  if status==206:self.send_header('Content-Range',f'bytes {lo}-{hi}/{size}')
  self.end_headers()
  if body:
   try:
    with p.open('rb') as f:
     f.seek(lo);remaining=hi-lo+1
     while remaining:
      block=f.read(min(1024*1024,remaining))
      if not block:break
      self.wfile.write(block);remaining-=len(block)
   except (BrokenPipeError,ConnectionResetError):pass
 def log_message(self,*args):pass
if __name__=='__main__':
 print('Video: http://127.0.0.1:8786/',flush=True)
 ThreadingHTTPServer(('127.0.0.1',8786),Handler).serve_forever()
