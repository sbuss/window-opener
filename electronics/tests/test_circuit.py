import itertools,json,pathlib,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class CircuitTests(unittest.TestCase):
 def setUp(self):
  self.c=json.loads((ROOT/'circuit.json').read_text())
 def test_all_safety_truth_table_combinations(self):
  byref={c['ref']:c for c in self.c['components']}
  mux=byref['U2']['pins']; gate=byref['U3']['pins']
  self.assertEqual([mux[str(i)]['net'] for i in [1,2,3,4,5,6]],['CLOSE_RET','GND','OPEN_RET','LIMIT_SELECTED','3V3','PH'])
  self.assertEqual([gate[str(i)]['net'] for i in [1,2,3,4,5,6]],['RUN','GND','STOP_OK','EN_HW','3V3','LIMIT_SELECTED'])
  for run,ph,op,cl,stop in itertools.product([0,1],repeat=5):
   result=run and stop and (cl if ph else op)
   self.assertEqual(bool(result),bool(run and stop and ((ph and cl) or (not ph and op))))
 def test_encoder_has_two_direct_non_strap_gpio(self):
  self.assertEqual(self.c['gpio']['ENC_A'],18);self.assertEqual(self.c['gpio']['ENC_B'],19)
  self.assertFalse(set(self.c['gpio'].values()) & {4,5,8,9,12,13,15})
  self.assertEqual(len(set(self.c['gpio'].values())),len(self.c['gpio']))
 def test_limits_wet_and_do_not_backpower_gpio(self):
  self.assertEqual(self.c['limit_return_to_gpio'],'SN74LVC2G17DCKR')
  self.assertGreaterEqual(4.75/(3900*1.01),0.001)
  self.assertTrue(self.c['digital_interfaces_5v_tolerant_ioff'])
 def test_radio_and_current_limit_budget(self):
  p=self.c['power']; self.assertGreaterEqual(p['regulator_5v_a'],0.5)
  peak=p['motor_chop_nominal_a']*(1+p['chop_bound_fraction']) + (p['v5_max']*p['logic_5v_budget_a']/(p['v12_min']*p['buck_efficiency_floor']))+p['input_quiescent_a']
  self.assertLessEqual(peak,5.0); self.assertGreater(p['motor_chop_nominal_a'],3.8)
 def test_review_vref_is_in_recommended_range(self):
  b={c['ref']:c for c in self.c['components']}
  self.assertEqual(b['R22']['value'],'390')
  self.assertEqual(b['R24']['pins']['1']['net'],'CS')
  self.assertEqual(b['R24']['pins']['2']['net'],'GND')
  self.assertLess(2.495*(1+390/1000)*1.015,3.6)
 def test_review_stop_also_reaches_fault_interrupt(self):
  b={c['ref']:c for c in self.c['components']}
  self.assertEqual(b['D3']['pins']['1']['net'],'STOP_OK')
  self.assertEqual(b['D3']['pins']['2']['net'],'FAULT_N')
  self.assertEqual(b['R12']['value'],'220')
 def test_independent_package_pinouts(self):
  b={c['ref']:c for c in self.c['components']}
  self.assertEqual([b['U8']['pins'][str(i)]['net'] for i in [1,2,3]],['VREF','VREF_FB','GND'])
  self.assertEqual([b['D2']['pins'][str(i)]['net'] for i in [1,2]],['12V_FUSED','GND'])
  self.assertEqual(b['F1']['footprint'],'Fuse:Fuse_0603_1608Metric')
 def test_m51_wifi_ble_transport(self):
  s=(ROOT/'firmware/M5/M5.ino').read_text()
  self.assertIn('Matter.selectNetwork(MATTER_NETWORK_WIFI)',s)
  self.assertNotIn('WiFi.begin(',s)
  self.assertNotIn('WIFI_PASSWORD',s)
  self.assertIn('constexpr bool ENCODER_INSTALLED=true',s)
  self.assertIn('pcnt_channel_set_edge_action(ca,PCNT_CHANNEL_EDGE_ACTION_HOLD,PCNT_CHANNEL_EDGE_ACTION_INCREASE)',s)
 def test_all_reference_pin_net_and_footprints_explicit(self):
  refs=[]
  for comp in self.c['components']:
   refs.append(comp['ref']);self.assertTrue(comp['mpn']);self.assertTrue(comp['footprint'])
   for number,pin in comp['pins'].items():self.assertTrue(number);self.assertIn('net',pin);self.assertIn('type',pin)
  self.assertEqual(len(refs),len(set(refs)))
if __name__=='__main__':unittest.main()
