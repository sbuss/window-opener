"""Archive public catalog text / links and original manufacturer CAD for fit review."""
import sys,json,re,hashlib,urllib.request,urllib.parse,html
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=45).read()
def page(url,slug):
    data=fetch(url).decode('utf-8');strip=lambda s:html.unescape(re.sub('<[^>]+>',' ',s)).strip()
    links=[{'text':strip(t),'url':urllib.parse.urljoin(url,html.unescape(u))} for u,t in re.findall(r'<a\b[^>]*href=["\x27]([^"\x27]+)["\x27][^>]*>(.*?)</a>',data,re.S|re.I)]
    out={'url':url,'links':links,'structured':re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',data,re.S),'text':strip(re.sub(r'<(script|style)\b.*?</\1>','',data,flags=re.S))}
    (ROOT/'research'/(slug+'.json')).write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__':
    out=page(sys.argv[1],sys.argv[2])
    q=sys.argv[3] if len(sys.argv)>3 else r'STEP|Spec Sheet|37mm|32mm|Hinge|8mm|CAD|PDF'
    print(json.dumps([x for x in out['links'] if re.search(q,x['text']+' '+x['url'],re.I)],indent=2))
