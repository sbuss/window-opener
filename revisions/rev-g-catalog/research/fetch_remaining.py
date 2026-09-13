from fetch_catalog import page
from concurrent.futures import ThreadPoolExecutor
import json
pairs=[('shim05','2807-series-stainless-steel-shim-4mm-id-x-7mm-od-0-50mm-thickness-12-pack'),('nylock4','m4-x-0-7mm-nylock-nut'),('washer4','2801-series-zinc-plated-steel-washer-4mm-id-x-8mm-od-25-pack'),('spacer6id2','1512-series-6mm-id-spacer-8mm-od-2mm-length-4-pack')]
pairs += [('screw'+str(n),f'm4-x-0-7mm-zinc-plated-socket-head-screw-{n}mm-length') for n in (9,10,12,16,18)]
pairs += [('spacer'+str(n),f'1502-series-4mm-id-spacer-6mm-od-{n}mm-length-4-pack') for n in (3,6,10)]
def work(p):
 slug,path=p
 try:
  d=page('https://www.servocity.com/'+path+'/',slug)
  prod=[json.loads(s) for s in d['structured'] if json.loads(s).get('@type')=='Product']
  return [slug,[(a.get('sku'),a.get('offers')) for a in prod], [a for a in d['links'] if 'STEP' in a['text']]]
 except Exception as e:return [slug,str(e)]
with ThreadPoolExecutor(max_workers=6) as ex:
 for r in ex.map(work,pairs):print(json.dumps(r))
