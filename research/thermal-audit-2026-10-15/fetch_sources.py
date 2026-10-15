"""Archive public primary thermal evidence. Never send messages or modify source docs."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen
import json

ROOT = Path(__file__).resolve().parent
SOURCES = {
    'motor_drawing.pdf': 'https://cdn.robotshop.com/rbm/a00a7635-653b-4220-aac9-b0c23c5c5e2c/0/0c61ab0d-4d78-4637-b7e9-8c2fee779b8a/927ed203_37SG-3530-EN.pdf',
    'drv8871.pdf': 'https://www.ti.com/lit/ds/symlink/drv8871.pdf',
    'mpm3610.pdf': 'https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MPM3610GQV-Z/document_id/2090/',
    'DS18B20.pdf': 'https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf',
    'DS2482-100.pdf': 'https://www.analog.com/media/en/technical-documentation/data-sheets/DS2482-100.pdf',
    'Alpha5102C.pdf': 'https://www.alphawire.com/disteAPI/SpecPDF/DownloadProductSpecPdf?productPartNumber=5102C',
    'Alpha5103C.pdf': 'https://www.alphawire.com/disteAPI/SpecPDF/DownloadProductSpecPdf?productPartNumber=5103C',
    'SMB-F626-2RS.pdf': 'https://www.smbbearings.com/firebrick/ckeditor/plugins/upload/Uploads/Documents/bearingpdfs/F626-2RS-flanged-miniature-bearing-6x19x6mm.pdf',
    'Panasonic-FR.pdf': 'https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1259.pdf',
    'GST60A-SPEC.pdf': 'https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF',
    'ina219.pdf': 'https://www.ti.com/lit/ds/symlink/ina219.pdf',
}

def fetch(item):
    name, url = item
    record = {'file': name, 'url': url, 'retrieved_utc': datetime.now(timezone.utc).isoformat()}
    try:
        response = urlopen(Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        data = response.read()
        if not data.startswith(b'%PDF'):
            raise ValueError('response is not a PDF; not archived as PDF')
        (ROOT / name).write_bytes(data)
        record.update(status='archived', final_url=response.url, bytes=len(data), sha256=sha256(data).hexdigest())
    except Exception as exc:
        record.update(status='failed', error=str(exc))
    return record

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=8) as pool:
        records = list(pool.map(fetch, SOURCES.items()))
    (ROOT / 'retrieval_manifest.json').write_text(json.dumps(records, indent=2) + '\n')
    for record in records:
        print(record['file'], record['status'], record.get('bytes', record.get('error')))
