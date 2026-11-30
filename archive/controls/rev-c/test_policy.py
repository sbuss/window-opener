import unittest
from policy import Policy, Sample, intent


class PolicyTests(unittest.TestCase):
    def make(self, mode='Indoor temperature'):
        p=Policy();p.mode=mode;p.set_automatic(True);return p

    def step(self,p,t,room=80,**kwargs):
        args=dict(now=t,position='closed',ready=True,fault=False,indoor=Sample(room,t))
        args.update(kwargs);return p.decide(**args)

    def test_boot_is_manual(self):
        self.assertIsNone(self.step(Policy(),100))

    def test_hysteresis_and_equal_thresholds(self):
        for f in (70,72,75):
            self.assertIsNone(intent('Indoor temperature','closed',0,Sample(f,0)))
        self.assertEqual(intent('Indoor temperature','closed',0,Sample(75.01,0)),'open')
        self.assertEqual(intent('Indoor temperature','open',0,Sample(69.99,0)),'close')

    def test_two_minute_dwell(self):
        p=self.make();self.assertIsNone(self.step(p,0));self.assertIsNone(self.step(p,119))
        self.assertEqual(self.step(p,120),'open')

    def test_temperature_excursion_resets_dwell(self):
        p=self.make();self.step(p,0);self.step(p,110,room=74);self.step(p,120)
        self.assertIsNone(self.step(p,239));self.assertEqual(self.step(p,240),'open')

    def test_stale_nonfinite_future_readings(self):
        for sample in (Sample(80,0),Sample(float('nan'),200),Sample(float('inf'),200),Sample(80,201)):
            self.assertIsNone(intent('Indoor temperature','closed',200,sample))

    def test_manual_cancels_pending_and_stays_off(self):
        for cmd in ('open','close','stop'):
            p=self.make();self.step(p,0);self.assertEqual(p.manual(cmd),cmd)
            self.assertIsNone(self.step(p,2000));self.assertFalse(p.automatic)

    def test_unknown_fault_disables_auto(self):
        for f in (True,None,'unavailable'):
            p=self.make();self.assertIsNone(self.step(p,0,fault=f));self.assertFalse(p.automatic)

    def test_moving_unknown_and_not_ready(self):
        for pos,ready in [('opening',True),('closing',True),('unknown',True),('closed',False)]:
            p=self.make();self.step(p,0)
            self.assertIsNone(self.step(p,120,position=pos,ready=ready))

    def test_no_repeat_until_motion_acknowledged(self):
        p=self.make();self.step(p,0);self.assertEqual(self.step(p,120),'open')
        self.assertIsNone(self.step(p,1200))

    def test_cooldown_after_ack(self):
        p=self.make();self.step(p,0);self.step(p,120);self.step(p,121,position='opening',ready=False)
        self.step(p,200,position='open',room=65)
        self.assertIsNone(self.step(p,719,position='open',room=65))
        self.assertEqual(self.step(p,720,position='open',room=65),'close')

    def test_free_cooling_and_outdoor_limits(self):
        for f,result in ((60,'open'),(78,None),(79,'close'),(80,'close'),(50,'close'),(86,'close')):
            self.assertEqual(intent('Free cooling','closed',0,Sample(80,0),Sample(f,0)),result)
        self.assertIsNone(intent('Free cooling','closed',200,Sample(80,200),Sample(60,0)))

    def test_schedule_requires_known_boolean(self):
        self.assertEqual(intent('Schedule','closed',0,scheduled=True),'open')
        self.assertEqual(intent('Schedule','open',0,scheduled=False),'close')
        self.assertIsNone(intent('Schedule','open',0,scheduled='unavailable'))

    def test_mode_manual_no_automatic_command(self):
        p=self.make('Manual');self.step(p,0);self.assertIsNone(self.step(p,120))

    def test_mode_change_requires_fresh_auto_enable(self):
        p=self.make();self.step(p,0);p.mode='Free cooling'
        self.assertFalse(p.automatic)
        self.assertIsNone(self.step(p,200,outdoor=Sample(60,200)))

    def test_wall_clock_going_back_does_not_finish_dwell(self):
        p=self.make();self.step(p,1000);self.assertIsNone(self.step(p,1))


if __name__=='__main__':
    unittest.main()
