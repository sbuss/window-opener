import struct
import unittest
from smc_config import configure, current_ma, verify, SIZE


class ConfigurationTest(unittest.TestCase):
    def fixture(self):
        data = bytearray(SIZE)
        # Manufacturer SDK defaults for the 24v12. Thermal fields must survive.
        struct.pack_into('<HH', data, 16, 800, 700)
        struct.pack_into('<HH', data, 40, 993, 8057)
        return bytes(data)

    def test_independent_nc_limits_and_watchdog(self):
        data = configure(self.fixture())
        self.assertTrue(verify(data))
        self.assertEqual(data[78:80], bytes([1, 1]))  # AN1: forward, pullup
        self.assertEqual(data[94:96], bytes([2, 1]))  # AN2: reverse, pullup
        self.assertEqual(struct.unpack_from('<H', data, 12)[0], 25)
        self.assertEqual(data[16:20], self.fixture()[16:20])

    def test_current_limit_rounds_down_and_preserves_calibration(self):
        data = configure(self.fixture())
        limit, offset, scale = struct.unpack_from('<HHH', data, 38)
        self.assertLessEqual(current_ma(limit, offset, scale), 4000)
        self.assertGreater(current_ma(limit, offset, scale), 3900)
        self.assertEqual((offset, scale), (993, 8057))

    def test_reject_wrong_size_and_bad_calibration(self):
        with self.assertRaises(ValueError):
            configure(b'\x00' * 131)
        bad = bytearray(self.fixture())
        struct.pack_into('<H', bad, 42, 0)
        with self.assertRaises(ValueError):
            configure(bad)

    def test_readback_detects_unsafe_configuration(self):
        good = configure(self.fixture())
        for index in (0, 7, 12, 38, 78, 79, 94, 95, 112, 124):
            bad = bytearray(good)
            bad[index] ^= 1
            self.assertFalse(verify(bad), index)


if __name__ == '__main__':
    unittest.main()
