from pathlib import Path
import urllib.request,json,re,concurrent.futures
R=Path(__file__).resolve().parent;ROOT=R.parents[1];rows=json.loads((ROOT/'revisions/rev-s2-rear-entry/output/bom.json').read_text())
rows=[q for q in rows if q['id']in['D04','D05','D07','D10','D11','P02','P03','S31','S32','F18','F45']]
def run(q):
 url=q['url'].replace('www.servocity.com','www.gobilda.com');o=dict(id=q['id'],url=url)
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25)as f:raw=f.read().decode();o['resolved_url']=f.url
  o['jsonld']=re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>',raw,re.S|re.I)
  o['price_context']=[raw[max(0,m.start()-100):m.end()+200] for m in re.finditer(r'(?:"price"\s*:|\$\d+\.\d\d)',raw)][:6]
 except Exception as e:o['error']=str(e)
 (R/'evidence'/('gobilda_'+q['id']+'.json')).write_text(json.dumps(o,indent=2)+'\n');print(q['id'],o.get('error','OK'),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6)as ex:list(ex.map(run,rows))
