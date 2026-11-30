"""Read exact current T7 supplier metadata; never access carts or place orders."""
from pathlib import Path
import concurrent.futures, datetime, json, re, urllib.request

R = Path(__file__).resolve().parent
ROOT = R.parents[1]
ROWS = json.loads((ROOT / 'revisions/rev-t7-measured-fit/output/bom.json').read_text())
(R / 'evidence').mkdir(exist_ok=True)

def fetch(entry):
    url, parts = entry
    result = dict(url=url, checked=datetime.datetime.now(datetime.timezone.utc).isoformat(), items=[])
    try:
        request_url = url.split('?')[0] + '.json' if 'andymark.com/' in url else url
        raw = urllib.request.urlopen(request_url, timeout=25).read().decode()
        if 'belmetric.com/' in url:
            marker = 'window.stencilBootstrap("product", '
            ctx = json.JSONDecoder().raw_decode(raw.split(marker, 1)[1])[0]
            if isinstance(ctx, str):
                ctx = json.loads(ctx)
            variants = ctx['gql']['site']['product']['variants']['edges']
            for row in parts:
                v = next(e['node'] for e in variants if e['node']['sku'] == row['sku'])
                fields = {f['node']['key']: f['node']['value'] for f in v['metafields']['edges']}
                result['items'].append(dict(id=row['id'], sku=row['sku'], price=float(fields['Single Active Price']),
                    fields={k:v for k,v in fields.items() if k in ('Single Active Price','SKU Name','SKU Description','Overall Length','Washer Height','Inner Diameter','Outer Diameter','Overall Height')}))
        elif 'gobilda.com/' in url:
            blocks = re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', raw, re.S|re.I)
            for block in blocks:
                obj = json.loads(block)
                if obj.get('@type') == 'Product':
                    result['product'] = obj
                    for row in parts:
                        assert obj['sku'] == row['sku'], (obj['sku'], row['sku'])
                        offers = obj['offers']
                        result['items'].append(dict(id=row['id'], sku=row['sku'], price=float(offers['price']), availability=offers.get('availability')))
        elif 'andymark.com/' in url:
            obj = json.loads(raw)['product']
            for row in parts:
                v = next(v for v in obj['variants'] if v['sku'] == row['sku'])
                result['items'].append(dict(id=row['id'],sku=row['sku'],price=float(v['price']),variant=v))
    except Exception as exc:
        result['error'] = str(exc)
    name = '_'.join(p['id'] for p in parts)
    (R / 'evidence' / (name + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    return dict(ids=name, items=result['items'], error=result.get('error'))

if __name__ == '__main__':
    grouped = {}
    for row in ROWS:
        if row['vendor'] in ('BelMetric','goBILDA','AndyMark'):
            grouped.setdefault(row['url'].split('?')[0], []).append(row)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        for result in executor.map(fetch, grouped.items()):
            print(json.dumps(result), flush=True)
