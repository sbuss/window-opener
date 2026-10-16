"""Read exact-variant public catalog fields; no account or cart access."""
import json, urllib.request, concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parent
families={
 'lock':('hex-lock-nut-3-punch-all-metal-a2-stainless-din-980/',['AML5SS']),
 'flat':('m6x1-0-flat-head-cap-screw-a2-stainless-iso-10642/',['SF6X16SS']),
 'socket':('m4x0-7-a2-stainless-din-912-allen-socket-head-cap-screw/',['BSH4X14SS','BSH4X20SS']),
 'jam':('jam-nut-a2-stainless-din-439/',['NJAM4SS','NJAM5SS','NJAM6SS']),
 'washer':('flat-washer-a2-stainless-din-125a/',['WF4SS','WF5SS']),
 'wide':('fender-washer-a2-stainless-din-9021/',['WFE5X15SS']),
 'button':('m3x0-5-button-head-cap-screw-a2-stainless-iso-7380-1/',['SB3X10SS']),
 'nut':('hex-nut-a2-stainless-din-934/',['NR3SS','NR4SS']),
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
  (R/'evidence'/('belmetric_'+name+'.json')).write_text(json.dumps(out,indent=2)+'\n')
  return name,out,('Unmatched requested SKU; available: '+', '.join(v['node']['sku'] for v in variants)) if len(out)!=len(wanted) else ''
 except Exception as e:return name,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for result in ex.map(get,families.items()):print(json.dumps(result),flush=True)
