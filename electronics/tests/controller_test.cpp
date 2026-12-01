#include "../firmware/M6/controller.h"
#include <cassert>
#include <cmath>
#include <iostream>
struct Rig {
 Controller c; Input i; uint64_t t=0;
 void step(int ms=20,Cmd cmd=Cmd::None,bool local=false){t+=ms;i.amps=c.run?1.2f:0;c.step(t,i,cmd,local);}
 void wait(int ms){for(int n=0;n<ms/20;n++)step();}
 void ready(){step();wait(60100);step(20,Cmd::Open,true);wait(520);assert(c.run);}
};
int main(){
 // Power-only wireless installation: explicit fresh commands after boot,
 // no automatic restart, and recovered faults remain latched until power cycle.
 {Controller c(false);Input i;c.step(0,i,Cmd::Open);for(int t=20;t<=61000;t+=20)c.step(t,i);assert(!c.run&&!c.waiting);
  c.step(61020,i,Cmd::Open);for(int t=61040;t<=61600;t+=20){i.amps=c.run?1.2f:0;c.step(t,i);}assert(c.run);
  i.driver_ok=false;c.step(61620,i);assert(!c.run&&c.fault==Fault::Driver);i.driver_ok=true;
  for(int t=61640;t<=123000;t+=20)c.step(t,i,Cmd::Open);assert(!c.run&&c.fault==Fault::Driver);
  Controller rebooted(false);i.amps=0;rebooted.step(0,i);for(int t=20;t<=61000;t+=20)rebooted.step(t,i);assert(!rebooted.run);
  rebooted.step(61020,i,Cmd::Open);for(int t=61040;t<=61600;t+=20){i.amps=rebooted.run?1.2f:0;rebooted.step(t,i);}assert(rebooted.run);
  rebooted.step(61620,i,Cmd::Stop);assert(!rebooted.run);}
 // ExternalNTC is telemetry only:there is no undocumented case cutoff/reset.
 {Rig r;r.i.temp=60;r.ready();for(float t:{65.f,75.f,80.f}){r.i.temp=t;r.step();assert(r.c.run&&r.c.fault==Fault::None);}}
 // Hardware driver fault still latches even after nFAULT recovers.
 {Rig r;r.ready();r.i.driver_ok=false;r.step();assert(!r.c.run&&r.c.fault==Fault::Driver);
  r.i.driver_ok=true;r.i.temp=70;r.step(20,Cmd::Open,false);assert(r.c.fault==Fault::Driver);
  r.i.stop_ok=false;r.wait(1100);r.i.stop_ok=true;r.wait(61000);
  r.step(20,Cmd::Open,false);assert(r.c.fault==Fault::Driver);
  r.step(20,Cmd::Open,true);assert(r.c.fault==Fault::None&&!r.c.run&&!r.c.waiting);
  r.wait(600);assert(!r.c.run);r.step(20,Cmd::Open,true);r.wait(520);assert(r.c.run);
 }
 {Rig r;r.i.temp=NAN;r.step();assert(r.c.fault==Fault::Sensor&&!r.c.run);}

 {Rig r;r.step(20,Cmd::Open,true);r.wait(61000);assert(!r.c.run);}
 {Rig r;r.step();r.wait(60100);r.step(20,Cmd::Open);r.wait(600);assert(!r.c.run);}
 {Rig r;r.ready();r.step(20,Cmd::Close,true);assert(!r.c.run);r.wait(1000);assert(!r.c.run);}
 {Rig r;r.ready();r.i.open_ok=false;r.step();r.i.open_ok=true;r.wait(1000);assert(!r.c.run);}
 {Rig r;r.ready();r.i.open_edge=true;r.step();r.i.open_edge=false;r.wait(1000);assert(!r.c.run);}
 {Rig r;r.ready();r.i.stop_ok=false;r.step();assert(!r.c.run);r.i.stop_ok=true;r.step(20,Cmd::Open);r.wait(600);assert(!r.c.run);}
 {Rig r;r.ready();r.step(120);assert(!r.c.run&&r.c.fault==Fault::Scheduler);}
 {Rig r;r.ready();r.wait(41000);assert(!r.c.run&&r.c.fault==Fault::Timeout);}
 {Rig r;r.ready();r.i.sensor_ok=false;r.step();assert(r.c.fault==Fault::Sensor&&!r.c.run);}
 {Rig r;r.ready();r.i.driver_ok=false;r.step();assert(r.c.fault==Fault::Driver&&!r.c.run);}
 {Rig r;r.ready();r.i.bus_ok=false;r.step();assert(r.c.fault==Fault::Bus&&!r.c.run);}
 {Rig r;r.ready();r.i.en=false;r.wait(140);assert(!r.c.run&&r.c.fault==Fault::Enable);}
 {Rig r;r.ready();r.i.en=true;r.wait(16000);r.step(20,Cmd::Stop);r.step(20,Cmd::Open,true);r.wait(600);assert(!r.c.run);r.wait(61000);assert(!r.c.run);r.step(20,Cmd::Close,true);r.wait(520);assert(r.c.run);}
 {Rig r;r.ready();r.step(20,Cmd::Stop);r.wait(300);assert(!r.c.run);}
 {Controller c;Input i;c.step(0,i);c.step(60001,i,Cmd::Open,true);assert(!c.run);c.step(60081,i);assert(!c.run);c.step(60161,i);c.step(60241,i);c.step(60321,i);c.step(60401,i);c.step(60481,i);assert(!c.run);c.step(60501,i);assert(c.run);}
 // Direct-current fault injection, preserving the 20ms scheduler cadence.
 for(auto kind:{Fault::HardCurrent,Fault::Jam,Fault::NoCurrent}) {
  Rig r;r.ready();r.wait(600);
  for(int n=0;n<25;n++){r.t+=20;r.i.amps=kind==Fault::HardCurrent?4.2f:kind==Fault::Jam?2.f:0.f;r.c.step(r.t,r.i);}
  assert(!r.c.run&&r.c.fault==kind);
 }
 {Rig r;r.ready();r.i.both_buttons=true;r.step();assert(r.c.fault==Fault::Commands&&!r.c.run);}
 {EncoderPosition e;e.edge(123);assert(!e.known());e.closed();e.edge(100);e.opened();assert(e.known()&&e.span()==100);e.edge(-25);assert(e.percentClosed()==25);e.reset();assert(!e.known());}
 {assert(!fresh(1000,499));assert(fresh(1000,750));assert(!fresh(1000,1001));}
 // Review: an allowed 0.102A positive zero reading must still detect a disconnected motor.
 {Rig r;r.ready();r.wait(600);for(int n=0;n<25;n++){r.t+=20;r.i.amps=.102f;r.c.step(r.t,r.i);}assert(!r.c.run&&r.c.fault==Fault::NoCurrent);}
 // Review: transient STOP/driver edge persists even when the sampled pin recovered.
 {Rig r;r.ready();r.i.driver_edge=true;r.step();r.i.driver_edge=false;r.wait(200);assert(!r.c.run&&r.c.fault==Fault::Driver);}
 {Rig r;r.ready();r.i.stop_ok=false;r.i.driver_ok=false;r.i.driver_edge=true;r.step();assert(!r.c.run&&r.c.fault==Fault::None);r.i.stop_ok=true;r.i.driver_ok=true;r.i.driver_edge=false;r.step(20,Cmd::Open);r.wait(600);assert(!r.c.run);r.step(20,Cmd::Open,true);r.wait(520);assert(r.c.run);}
 // M5.1 real-pulley pulses: signed only while RUN, no false position from idle events.
 {EncoderPosition e;e.closed();e.observePulses(49,true,false);e.opened();assert(e.valid&&e.travel==49);e.observePulses(4,true,true);assert(e.count==45);e.observePulses(1,false,false);assert(!e.zero&&!e.valid);}
 {PulseWatch w;assert(w.healthy(100,false,0));assert(w.healthy(5000,true,0));assert(w.healthy(6999,true,0));assert(!w.healthy(7000,true,0));}
 {PulseWatch w;assert(w.healthy(100,true,0));assert(w.healthy(1800,true,1));assert(w.healthy(3799,true,0));assert(!w.healthy(3800,true,0));assert(w.healthy(4000,false,0));assert(w.healthy(9000,true,0));}
 {Rig r;r.ready();r.i.encoder_ok=false;r.step();assert(!r.c.run&&r.c.fault==Fault::Encoder);}
 {EncoderPosition e;e.closed();e.observePulses(20,true,false);e.finishSample(true,false,false,false,false,true);assert(!e.zero&&!e.valid);}
 {EncoderPosition e;e.closed();e.observePulses(49,true,false);e.finishSample(true,false,false,false,true,true);assert(e.valid&&e.span()==49);e.finishSample(true,true,false,true,false,true);assert(e.zero&&e.count==0);}
 {EncoderPosition e;e.closed();e.observePulses(49,true,false);e.finishSample(true,false,false,false,true,false);assert(!e.zero&&!e.valid);}
 {PulseWatch w;assert(!w.healthy(0,false,0,false));assert(!w.healthy(10,true,-1));}
 {EncoderPosition e;e.closed();e.observePulses(392,true,false);e.opened();assert(e.known()&&e.span()==392);assert(e.revolutions()==49);e.observePulses(8,true,true);assert(e.revolutions()==48);}
 std::cout<<"38 controller/queue/encoder scenarios passed\n";
}
