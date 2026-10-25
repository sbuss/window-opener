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
if __name__=='__main__':unittest.main()
