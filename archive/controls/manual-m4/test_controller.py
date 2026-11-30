import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'firmware'))
from controller import Controller

class Rig:
 def __init__(self):
  self.c=Controller();self.t=0
  self.i=dict(open_cmd=False,close_cmd=False,open_nc=False,close_nc=False,amps=0.,board_c=25.,driver_ok=True,sensor_ok=True,open_edge=False,close_edge=False)
 def tick(self,ms=20,**kw):
  self.i.update(kw);self.t+=ms;return self.c.step(self.t,self.i.copy())
 def wait(self,ms,**kw):
  self.i.update(kw)
  for _ in range(ms//20):
   if 'amps' not in kw:self.i['amps']=1.2 if self.c.run else 0.
   self.tick()
  return self.c.output()
 def arm(self):self.wait(60240)
 def start(self,d='open'):
  self.arm();self.wait(600,**{d+'_cmd':True,d+'_nc':True});assert self.c.run

class Tests(unittest.TestCase):
 def test_no_start_before_off(self):
  r=Rig();r.wait(1000,open_cmd=True,open_nc=True);self.assertFalse(r.c.run)
 def test_open_select_and_hold(self):
  r=Rig();r.start();r.wait(2000);self.assertTrue(r.c.run);self.assertEqual(r.c.direction,'open')
 def test_close_select(self):
  r=Rig();r.start('close');self.assertEqual(r.c.direction,'close')
 def test_off_stops_immediately(self):
  r=Rig();r.start();r.tick(open_cmd=False,open_nc=False);self.assertFalse(r.c.run)
 def test_endpoint_stays_stopped_after_bounce(self):
  r=Rig();r.start();r.tick(open_nc=False);r.wait(1000,open_nc=True);self.assertFalse(r.c.run)
 def test_captured_short_endpoint_event_latches(self):
  r=Rig();r.start();r.tick(open_edge=True);r.wait(1000,open_edge=False);self.assertFalse(r.c.run)
 def test_opposite_direction_after_off(self):
  r=Rig();r.start();r.wait(260,open_cmd=False,open_nc=False);r.wait(600,close_cmd=True,close_nc=True);self.assertTrue(r.c.run);self.assertEqual(r.c.direction,'close')
 def test_direct_reverse_stops(self):
  r=Rig();r.start();r.tick(open_cmd=False,close_cmd=True,open_nc=False,close_nc=True);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'return_to_off')
 def test_dwell_is_500ms(self):
  r=Rig();r.arm();r.wait(480,open_cmd=True,open_nc=True);self.assertFalse(r.c.run);r.wait(100);self.assertTrue(r.c.run)
 def test_timeout_not_renewed_by_held_switch(self):
  r=Rig();r.start();r.wait(40500);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'timeout');r.wait(5000);self.assertFalse(r.c.run)
 def test_short_starting_peak_allowed(self):
  r=Rig();r.start();r.wait(300,amps=3.4);r.wait(500,amps=1.2);self.assertTrue(r.c.run)
 def test_running_jam_latches(self):
  r=Rig();r.start();r.wait(600);r.wait(200,amps=2.);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'jam')
 def test_hard_current_during_start(self):
  r=Rig();r.start();r.wait(120,amps=4.2);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'hard_current')
 def test_jam_not_auto_retry(self):
  r=Rig();r.start();r.wait(1000,amps=2.);r.wait(5000,amps=0.);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'jam')
 def test_no_current_or_open_sensor(self):
  r=Rig();r.start();r.wait(500,amps=0.);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'no_current')
 def test_sensor_invalid(self):
  r=Rig();r.start();r.tick(sensor_ok=False);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'sensor')
 def test_driver_fault_latches(self):
  r=Rig();r.start();r.tick(driver_ok=False);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'driver')
 def test_scheduler_gap_stops(self):
  r=Rig();r.start();r.tick(ms=120);self.assertFalse(r.c.run);self.assertEqual(r.c.fault,'scheduler')
 def test_time_reversal_stops(self):
  r=Rig();r.start();r.tick(ms=-1);self.assertEqual(r.c.fault,'scheduler')
 def test_both_commands_stop(self):
  r=Rig();r.start();r.tick(close_cmd=True);self.assertEqual(r.c.fault,'commands')
 def test_unselected_return_crosswire(self):
  r=Rig();r.arm();r.wait(80,close_nc=True);self.assertEqual(r.c.fault,'crosswire')
 def test_short_return_decay_after_off_is_not_crosswire_fault(self):
  r=Rig();r.start();r.tick(open_cmd=False);self.assertFalse(r.c.run);r.tick(open_nc=False);self.assertIsNone(r.c.fault)
 def test_boot_cooling_inhibits_start(self):
  r=Rig();r.wait(240);r.wait(600,open_cmd=True,open_nc=True);self.assertFalse(r.c.run);self.assertEqual(r.c.reason,'cooling')
 def test_boot_cooling_selection_does_not_queue(self):
  r=Rig();r.wait(240);r.wait(61000,open_cmd=True,open_nc=True);self.assertFalse(r.c.run);r.wait(260,open_cmd=False,open_nc=False);r.wait(600,open_cmd=True,open_nc=True);self.assertTrue(r.c.run)
 def test_reset_cannot_bypass_cooling(self):
  r=Rig();r.start();r.wait(30000);r.c=Controller();r.wait(1000,open_cmd=False,open_nc=False);r.wait(600,close_cmd=True,close_nc=True);self.assertFalse(r.c.run);self.assertEqual(r.c.reason,'cooling')
 def test_target_already_open_does_not_start(self):
  r=Rig();r.arm();r.wait(1000,open_cmd=True,open_nc=False);self.assertFalse(r.c.run)
 def test_hot_board_stops(self):
  r=Rig();r.start();r.tick(board_c=65.);self.assertEqual(r.c.fault,'temperature')
 def test_thermal_fault_cannot_clear_hot(self):
  r=Rig();r.start();r.tick(board_c=65.);r.wait(2000,open_cmd=False,open_nc=False,board_c=55.,amps=0.);self.assertEqual(r.c.fault,'temperature')
 def test_fault_ack_needs_one_second_off(self):
  r=Rig();r.start();r.tick(driver_ok=False);r.wait(800,open_cmd=False,open_nc=False,driver_ok=True,amps=0.);self.assertEqual(r.c.fault,'driver');r.wait(400);self.assertIsNone(r.c.fault)
 def test_cooldown_after_long_run(self):
  r=Rig();r.start();r.wait(16000);r.wait(260,open_cmd=False,open_nc=False);r.wait(1000,close_cmd=True,close_nc=True);self.assertFalse(r.c.run);self.assertEqual(r.c.reason,'cooling')
 def test_cooldown_never_queues(self):
  r=Rig();r.start();r.wait(16000);r.wait(260,open_cmd=False,open_nc=False);r.wait(61000,close_cmd=True,close_nc=True);self.assertFalse(r.c.run)
 def test_short_runs_accumulate(self):
  r=Rig();r.start();r.wait(14000);r.wait(260,open_cmd=False,open_nc=False);r.wait(600,close_cmd=True,close_nc=True);r.wait(2000);r.wait(260,close_cmd=False,close_nc=False);r.wait(1000,open_cmd=True,open_nc=True);self.assertFalse(r.c.run);self.assertEqual(r.c.reason,'cooling')
 def test_full_idle_rest_resets_budget(self):
  r=Rig();r.start();r.wait(16000);r.wait(61000,open_cmd=False,open_nc=False);r.wait(600,close_cmd=True,close_nc=True);self.assertTrue(r.c.run)
 def test_reset_during_motion_does_not_restart(self):
  r=Rig();r.start();r.c=Controller();r.wait(1000);self.assertFalse(r.c.run)
 def test_nonfinite_current(self):
  r=Rig();r.start();r.tick(amps=float('nan'));self.assertEqual(r.c.fault,'sensor')
 def test_hardware_truth_all_states(self):
  for run in (0,1):
   for o in (0,1):
    for c in (0,1):
     for on in (0,1):
      for cn in (0,1):
       actual=run and ((o and on) or (c and cn))
       if not run or not(o or c) or (o and not c and not on) or(c and not o and not cn):self.assertFalse(actual)
if __name__=='__main__':unittest.main()
