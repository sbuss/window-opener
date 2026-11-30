from pathlib import Path
import json,unittest
R=Path(__file__).resolve().parents[1]
class PickupRelease(unittest.TestCase):
 def test_clearance_names_include_sensor_recess(self):
  j=json.loads((R/'encoder/verification.json').read_text())
  self.assertEqual(j['carrier_to_capsule_gap_mm'],2.5)
  self.assertAlmostEqual(j['hall_case_to_capsule_gap_mm'],3.3)
  text=(R/'ENCODER.md').read_text()
  self.assertIn('carrier-to-capsule clearance',text)
  self.assertNotIn('nominal case-to-capsule gap',text)
 def test_eight_magnets_and_firmware_scale(self):
  j=json.loads((R/'encoder/verification.json').read_text())
  self.assertEqual(j['magnet_count'],8)
  self.assertAlmostEqual(j['magnet_pitch_deg'],45)
  self.assertGreater(j['minimum_capsule_edge_spacing_mm'],28)
  firmware=(R/'firmware/M5/controller.h').read_text()
  self.assertIn('PULSES_PER_REVOLUTION=8',firmware)
  self.assertIn('ENCODER_INSTALLED=true',(R/'firmware/M5/M5.ino').read_text())
if __name__=='__main__' :unittest.main()
