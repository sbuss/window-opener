import io
import unittest
import zipfile
from check_secrets import scan_bytes

class SecretScanTests(unittest.TestCase):
    def key(self):
        return b'AI' + b'za' + b'A' * 35

    def test_supplier_script_key_is_reported_without_value(self):
        findings = scan_bytes('supplier.html', b'?key=' + self.key() + b'&libraries=places')
        self.assertEqual(len(findings), 1)
        self.assertNotIn(self.key().decode(), repr(findings))

    def test_embedded_mesh_base64_is_not_treated_as_a_credential(self):
        self.assertEqual(scan_bytes('viewer.html', b'abc' + self.key() + b'xyz'), [])

    def test_firmware_pem_parser_marker_is_not_a_key(self):
        marker = b'-----BE' + b'GIN PRIVATE KEY-----'
        self.assertEqual(scan_bytes('firmware.bin', marker + b'\x00'), [])

    def test_complete_pem_is_reported(self):
        data = b'-----BE' + b'GIN PRIVATE KEY-----\n' + (b'A' * 64 + b'\n') * 3 + b'-----END PRIVATE KEY-----'
        self.assertEqual(len(scan_bytes('unsafe.pem', data)), 1)

    def test_zip_contents_are_checked(self):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('page.html', b'?key=' + self.key())
        self.assertEqual(len(scan_bytes('release.zip', stream.getvalue())), 1)

if __name__ == '__main__':
    unittest.main()
