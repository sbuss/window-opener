"""Read exact-variant public catalog fields; no account or cart access."""
import json, urllib.request, concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parent
families={
 'flat':('m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/',['SF4X20SS']),
 'wide':('fender-washer-a2-stainless-din-9021/',['WFE4X12SS']),
}

def get(entry):
 name,(slug,wanted)=entry;url='https://belmetric.com/'+slug
 try:
  s=urllib.request.urlopen(url,timeout=30).read().decode();p=s.index('window.stencilBootstrap("product", ')+len('window.stencilBootstrap("product", ')
  ctx=json.loads(json.JSONDecoder().raw_decode(s[p:])[0]);variants=ctx['gql']['site']['product']['variants']['edges'];out=[]
  for e in variants:
   v=e['node'];sku=v['sku']
   if sku not in wanted:continue
   fields={x['node']['key']:x['node']['value'] for x in v['metafields']['edges']}
   keep={k:val for k,val in fields.items() if k in ['Single Active Price','SKU Name','SKU Description','Overall Height','Thread Amount','Head Diameter','Head Height','Overall Length','Wrench Size','Outside Diameter','Inside Diameter','Thickness','Drive Size']}
   out.append(dict(sku=sku,fields=keep,prices=v.get('prices'),url=url,checked='2026-10-16',method='Public supplier catalog exact-variant metadata'))
  (R/('belmetric_'+name+'.json')).write_text(json.dumps(out,indent=2)+'\n')
  return name,out,('Unmatched requested SKU; available: '+', '.join(v['node']['sku'] for v in variants)) if len(out)!=len(wanted) else ''
 except Exception as e:return name,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for result in ex.map(get,families.items()):print(json.dumps(result),flush=True)
