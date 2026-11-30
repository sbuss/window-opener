import contextlib, importlib.util, io, math, sys, types, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).parent/'firmware'))
from io_adapter import BoardIO,ntc_c,CS_VOLTS_PER_AMP

class FakePin:
 trace=[]
 def __init__(self,name):self.name=name;self._value=False
 def switch_to_output(self,value=False):self.value=value
 def switch_to_input(self):self._value=True
 @property
 def value(self):return self._value
 @value.setter
 def value(self,value):self._value=bool(value);self.trace.append((self.name,self._value))
class FakeADC:
 def __init__(self,name):self.name=name;self.value=32768 if name=='A3' else 0;self.reference_voltage=3.3
class Events:
 def __init__(self):self.q=[];self.overflowed=False
 def get(self):return self.q.pop(0) if self.q else None
 def add(self,n,v):self.q.append(types.SimpleNamespace(key_number=n,pressed=v,released=not v))
class Keys:
 def __init__(self,pins,**kw):self.pins=pins;self.kw=kw;self.events=Events()
 def reset(self):pass
class Clock:
 def __init__(self):self.ns=0
 def monotonic_ns(self):return self.ns
 def sleep(self,v):self.ns+=int(v*1e9)

class Tests(unittest.TestCase):
 def modules(self):
  board=types.SimpleNamespace(**{n:n for n in ['TX','RX','SCK','A0','A3','A1','A2','SDA','SCL']})
  return dict(board=board,digitalio=types.SimpleNamespace(DigitalInOut=FakePin),analogio=types.SimpleNamespace(AnalogIn=FakeADC),keypad=types.SimpleNamespace(Keys=Keys))
 def make(self):
  with patch.dict(sys.modules,self.modules()):return BoardIO()
 def test_initial_outputs_low(self):
  FakePin.trace=[];b=self.make();self.assertEqual(FakePin.trace[:2],[('TX',False),('RX',False)])
 def test_pin_names_and_scan_rate(self):
  b=self.make();self.assertEqual(b.keys.pins,('A1','A2','SDA','SCL'));self.assertEqual(b.keys.kw['interval'],.001)
 def test_limit_pulse_between_ticks_captured(self):
  b=self.make();b.keys.events.add(0,True);b.keys.events.add(2,True);b.sample();b.keys.events.add(2,False);b.keys.events.add(2,True);x=b.sample();self.assertTrue(x['open_nc']);self.assertTrue(x['open_edge']);self.assertFalse(b.sample()['open_edge'])
 def test_overflow_invalidates(self):
  b=self.make();b.keys.events.overflowed=True;self.assertFalse(b.sample()['sensor_ok'])
 def test_cs_conversion(self):
  b=self.make();b.cs.value=round(1.2*CS_VOLTS_PER_AMP/3.3*65535);self.assertAlmostEqual(b.sample()['amps'],1.2,places=3)
 def test_adc_high_invalidates(self):
  b=self.make();b.cs.value=65535;self.assertFalse(b.sample()['sensor_ok'])
 def test_ntc_temperature_and_rails(self):
  self.assertAlmostEqual(ntc_c(32768),25,places=2)
  for raw in (0,65535):
   with self.assertRaises(ValueError):ntc_c(raw)
 def test_ntc_open_invalidates(self):
  b=self.make();b.temp.value=65535;self.assertFalse(b.sample()['sensor_ok'])
 def test_direction_change_first_disables(self):
  b=self.make();b.run_pin.value=True;FakePin.trace=[];b.apply(dict(run=True,direction='open'));self.assertEqual(FakePin.trace,[('TX',False),('RX',True),('TX',True)])
 def test_stop_first_disables(self):
  b=self.make();b.run_pin.value=True;FakePin.trace=[];b.stop();self.assertEqual(FakePin.trace[0],('TX',False))
 def load_main(self):
  spec=importlib.util.spec_from_file_location('m4_deployed_code',Path(__file__).parent/'firmware/code.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
 def test_real_main_arms_watchdog_and_exits_stopped(self):
  b=self.make();w=types.SimpleNamespace(timeout=None,mode=None,feeds=0)
  def feed():w.feeds+=1
  w.feed=feed
  with patch.dict(sys.modules,dict(microcontroller=types.SimpleNamespace(watchdog=w),watchdog=types.SimpleNamespace(WatchDogMode=types.SimpleNamespace(RESET='reset')))),contextlib.redirect_stdout(io.StringIO()):
   c=self.load_main().main(io=b,clock=Clock(),max_steps=20)
  self.assertEqual(w.timeout,1.);self.assertEqual(w.mode,'reset');self.assertEqual(w.feeds,20);self.assertFalse(b.run_pin.value)
 def test_exception_stops(self):
  b=self.make();b.run_pin.value=True
  def broken():raise RuntimeError('ADC lost')
  b.sample=broken;w=types.SimpleNamespace(timeout=None,mode=None,feed=lambda:None)
  with patch.dict(sys.modules,dict(microcontroller=types.SimpleNamespace(watchdog=w),watchdog=types.SimpleNamespace(WatchDogMode=types.SimpleNamespace(RESET='reset')))):
   with self.assertRaises(RuntimeError):self.load_main().main(io=b,clock=Clock(),max_steps=1)
  self.assertFalse(b.run_pin.value)
 def test_slow_sample_cannot_enable_waiting_motor(self):
  clock=Clock();clock.ns=61000000000;b=self.make();outputs=[]
  inputs=dict(open_cmd=True,close_cmd=False,open_nc=True,close_nc=False,amps=1.2,board_c=25.,driver_ok=True,sensor_ok=True)
  def slow():clock.sleep(.5);return inputs.copy()
  b.sample=slow;b.apply=lambda output:outputs.append(output)
  from controller import Controller
  c=Controller();c.boot_ms=0;c.cool_until=60000;c.last=60980;c.state='waiting';c.direction='open';c.wait_until=61100
  w=types.SimpleNamespace(timeout=None,mode=None,feed=lambda:None)
  with patch.dict(sys.modules,dict(microcontroller=types.SimpleNamespace(watchdog=w),watchdog=types.SimpleNamespace(WatchDogMode=types.SimpleNamespace(RESET='reset')))),contextlib.redirect_stdout(io.StringIO()):
   m=self.load_main();m.Controller=lambda:c;m.main(io=b,clock=clock,max_steps=1)
  self.assertFalse(outputs[0]['run']);self.assertEqual(outputs[0]['fault'],'scheduler')
 def test_diagnostic_cannot_enable_motor(self):
  b=self.make();FakePin.trace=[]
  spec=importlib.util.spec_from_file_location('m4_diagnostic',Path(__file__).parent/'firmware/diagnostic.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  with contextlib.redirect_stdout(io.StringIO()):m.main(io=b,clock=Clock(),max_steps=4)
  self.assertFalse(any(value for pin,value in FakePin.trace if pin=='TX'));self.assertFalse(b.run_pin.value)
if __name__=='__main__':unittest.main()
