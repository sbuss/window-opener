"""Read-only public supplier evidence snapshot; never submits forms or orders."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, html, json, re, urllib.request, urllib.parse
R=Path(__file__).resolve().parent
PROJECT=R.parents[1]
def fetch(item):
    ident,url=item
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=35) as response:
            data=response.read();final=response.url;ctype=response.headers.get('Content-Type','')
        if data.startswith(b'%PDF'):
            path=R/(ident+'.pdf');path.write_bytes(data)
        else:
            raw=data.decode('utf-8',errors='replace')
            strip=lambda s:html.unescape(re.sub('<[^>]+>',' ',s)).strip()
            links=[{'text':strip(t),'url':urllib.parse.urljoin(final,html.unescape(u))} for u,t in re.findall(r'<a\b[^>]*href=["\x27]([^"\x27]+)["\x27][^>]*>(.*?)</a>',raw,re.S|re.I)]
            out={'requested_url':url,'final_url':final,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'links':links,'text':re.sub(r'\s+',' ',strip(re.sub(r'<(script|style)\b.*?</\1>','',raw,flags=re.S))),'structured':re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',raw,re.S)}
            path=R/(ident+'.json');path.write_text(json.dumps(out,indent=2))
        return dict(id=ident,url=url,final_url=final,file=path.name,bytes=len(data),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),status='retrieved',note='Retrieval alone is not specification or stock verification.')
    except Exception as e:return dict(id=ident,url=url,status='fetch_failed',error=str(e))
if __name__=='__main__':
    rows=json.loads((PROJECT/'revisions/rev-p-value/research/bom.json').read_text())
    items=[(q['id'],q['url']) for q in rows if q['group']!='SendCutSend']
    items += [('motor_drawing','https://cdn.robotshop.com/rbm/a00a7635-653b-4220-aac9-b0c23c5c5e2c/0/0c61ab0d-4d78-4637-b7e9-8c2fee779b8a/927ed203_37SG-3530-EN.pdf'),('drv8871_datasheet','https://www.ti.com/lit/ds/symlink/drv8871.pdf'),('fischer_79443','https://www.fischer.hk/en-hk/products/installation-systems/pipe-clamps/two-screw-pipe-clamps/pipe-clamp-frs-plus/79443-frs-plus-25-30'),('suncor_u_bolt','https://suncorstainless.com/wp-content/imported/S0350-0_Stainless%20Steel%20U-Bolt%20Standard.pdf'),('caddy_454005','https://www.nvent.com/en-us/caddy/products/efs454005')]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results=list(pool.map(fetch,items))
    (R/'retrieval_manifest.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps([{k:q[k] for k in ('id','status')} for q in results]))
