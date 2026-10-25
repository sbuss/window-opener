"""Regression checks for the two integration gaps found after M4."""
import json,unittest
from pathlib import Path
R=Path(__file__).parent
class Tests(unittest.TestCase):
 def test_analog_buffer_present(self):
  by={p['id']:p for p in json.loads((R/'research/selection.json').read_text())['items']}
  self.assertEqual(by['BUF1']['sku'],'MCP6002-I/P')
 def test_stock_board_dimensions(self):
  p=json.loads((R/'placement.json').read_text())
  self.assertEqual(p['board_mm'],[81.28,50.8])
 def test_pad_level_connectivity_audited(self):
  p=json.loads((R/'assembly_checks.json').read_text());self.assertTrue(p['pass_all']);self.assertGreater(p['terminals'],100)
 def test_notch_left_dip_pin1_is_bottom_left(self):
  p=json.loads((R/'assembly_map.json').read_text());t={(x['ref'],x['pin']):x['pad'] for x in p['terminals']}
  self.assertEqual(t['HCT','1'],'F13');self.assertEqual(t['HCT','14'],'E13');self.assertEqual(t['BUF','1'],'F22');self.assertEqual(t['BUF','8'],'E22')
 def test_driver_components_up_header_order(self):
  p=json.loads((R/'assembly_map.json').read_text());t={(x['ref'],x['pin']):x['pad'] for x in p['terminals']}
  self.assertEqual(t['DRV','5V'],'C10');self.assertEqual(t['DRV','EN'],'C7');self.assertEqual(t['DRV','PH'],'C8')
 def test_regulator_face_points_to_row30(self):
  self.assertIn('marked face toward row30',(R/'ASSEMBLY.md').read_text())
if __name__=='__main__':unittest.main()
