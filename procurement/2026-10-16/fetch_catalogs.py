"""Read public vendor product metadata;no carts/accounts/orders are modified."""
from pathlib import Path
import urllib.request,urllib.error,json,re,concurrent.futures,datetime
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
rows=json.loads((ROOT/'revisions/rev-s2-rear-entry/output/bom.json').read_text())
selected=[q for q in rows if any(d in q['url'] for d in ['servocity.com','gobilda.com','adafruit.com','andymark.com','robotshop.com','jwwinco.com','mwcomponents.com'])]
def fetch(q):
 url=q['url'];u=url
 if 'andymark.com/products/' in u or 'robotshop.com/products/' in u:u=u.split('?')[0]+'.json'
 req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; product-price-research)','Accept-Language':'en-US,en;q=0.9'})
 out=dict(id=q['id'],url=url,fetch_url=u,checked=datetime.datetime.now(datetime.timezone.utc).isoformat())
 try:
  with urllib.request.urlopen(req,timeout=35) as f:raw=f.read().decode('utf8',errors='replace');out['resolved_url']=f.url
  out['http_status']=200
  if u.endswith('.json'):
   data=json.loads(raw);out['product']=data.get('product',data)
  else:
   out['jsonld']=[s.strip() for s in re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>',raw,re.S|re.I)]
   out['price_context']=[raw[max(0,m.start()-100):m.end()+200] for m in re.finditer(r'(?:data-product-price-without-tax|"price"\s*:|itemprop=[\"\']price|\$\d+\.\d\d)',raw)][:20]
   out['title']=re.findall(r'<title[^>]*>(.*?)</title>',raw,re.S|re.I)
  (R/'evidence'/f"{q['id']}.json").write_text(json.dumps(out,indent=2)+'\n')
  return q['id'],200,out.get('title',[])
 except Exception as e:out['error']=str(e);(R/'evidence'/f"{q['id']}.json").write_text(json.dumps(out,indent=2)+'\n');return q['id'],str(e)
(R/'evidence').mkdir(exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for result in ex.map(fetch,selected):print(result,flush=True)
