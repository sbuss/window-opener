#pragma once
#include <cstdint>
#include <cmath>
#include <algorithm>
inline constexpr int PULSES_PER_REVOLUTION=8;
// ExternalNTC is diagnostic telemetry. No manufacturer-documented case-to-junction
// cutoff/reset mapping exists for this assembly;do not invent software thresholds.
enum class Cmd:uint8_t {None,Open,Close,Stop};
enum class Fault:uint8_t {None,Scheduler,Timeout,Temperature,Sensor,Driver,Bus,Enable,HardCurrent,Jam,NoCurrent,Commands,Budget,Encoder};
struct Input {bool open_ok=true,close_ok=true,stop_ok=true,open_edge=false,close_edge=false,encoder_ok=true,driver_ok=true,driver_edge=false,sensor_ok=true,bus_ok=true,en=true,both_buttons=false;float amps=0,temp=25;};
inline bool fresh(uint64_t now,uint64_t stamp){return now>=stamp&&now-stamp<=500;}
struct EncoderPosition {
 int64_t count=0,travel=0;bool zero=false,valid=false;
 void edge(int32_t delta){count+=delta;}
 void observePulses(int delta,bool running,bool closing){if(delta<0||(!running&&delta)){reset();return;}count+=closing?-delta:delta;}
 void finishSample(bool wasRunning,bool wasClosing,bool nowRunning,bool closeEdge,bool openEdge,bool healthy){
  if(!healthy){reset();return;}
  if(wasRunning&&!nowRunning){if(wasClosing&&closeEdge)closed();else if(!wasClosing&&openEdge)opened();else reset();}
 }
 void closed(){count=0;zero=true;}
 void opened(){if(zero&&count>0){travel=count;valid=true;}else valid=false;}
 double revolutions() const{return double(count)/PULSES_PER_REVOLUTION;}
 bool known() const{return valid;}int64_t span() const{return travel;}
 int percentClosed() const {return valid?int(std::clamp<int64_t>(100-100*count/travel,0,100)):-1;}
 void reset(){count=travel=0;zero=valid=false;}
};
struct PulseWatch {
 bool active=false;uint64_t lastPulse=0;
 bool healthy(uint64_t now,bool running,int pulses,bool counterOk=true){
  if(!counterOk||pulses<0)return false;
  if(!running){active=false;return true;}
  if(!active){active=true;lastPulse=now;}
  if(pulses)lastPulse=now;
  return now-lastPulse<2000;
 }
};
class Controller {
 uint64_t boot=0,last=0,started=0,waitUntil=0,lastStop=0,used=0,coolUntil=0,hard=0,jam=0,low=0,enableBad=0,stopSince=0;
 bool initialized=false,needsLocal=true,sawStop=false;
 static bool sustained(uint64_t now,bool condition,uint64_t &since,uint64_t duration){if(!condition){since=0;return false;}if(!since)since=now;return now-since>=duration;}
 void stop(uint64_t now){if(run||waiting)lastStop=now;run=waiting=false;hard=jam=low=enableBad=0;}
 void trip(uint64_t now,Fault f){stop(now);fault=f;needsLocal=true;coolUntil=std::max(coolUntil,now+60000);}
public:
 explicit Controller(bool requireLocalArming=true):needsLocal(requireLocalArming){}
 bool run=false,waiting=false,closing=false;Fault fault=Fault::None;
 const char *reason="boot cooling";
 void step(uint64_t now,const Input&i,Cmd cmd=Cmd::None,bool local=false){
  if(!initialized){initialized=true;boot=last=now;coolUntil=now+60000;}
  uint64_t dt=now>=last?now-last:UINT64_MAX;
  if(run&&dt<100000)used+=dt;
  if((run||waiting)&&dt>100){last=now;trip(now,Fault::Scheduler);reason="scheduler gap";return;}last=now;
  if(!run&&!waiting&&lastStop&&now-lastStop>=60000)used=0;
  bool sensor=i.sensor_ok&&std::isfinite(i.amps)&&i.amps>=0&&i.amps<=5.8&&std::isfinite(i.temp);
  Fault problem=!i.bus_ok?Fault::Bus:!i.encoder_ok?Fault::Encoder:!sensor?Fault::Sensor:(i.stop_ok&&(!i.driver_ok||i.driver_edge))?Fault::Driver:i.both_buttons?Fault::Commands:Fault::None;
  if(problem!=Fault::None&&fault==Fault::None)trip(now,problem);
  if(!i.stop_ok){
   stop(now);needsLocal=true;reason="physical STOP";
   if(!stopSince)stopSince=now;
   if(now-stopSince>=1000)sawStop=true;
   return;
  }stopSince=0;
  if(fault!=Fault::None){
   if(local&&cmd!=Cmd::None&&cmd!=Cmd::Stop&&sawStop&&problem==Fault::None&&i.amps<.25&&now>=coolUntil){fault=Fault::None;sawStop=false;needsLocal=false;reason="fault acknowledged; fresh tap required";}
   return;
  }
  if(cmd==Cmd::Stop){stop(now);reason="stop command";return;}
  if((run||waiting)&&(!(closing?i.close_ok:i.open_ok)||(closing?i.close_edge:i.open_edge))){stop(now);reason="endpoint";return;}
  if(cmd!=Cmd::None){
   if(run||waiting){if(local||((cmd==Cmd::Close)!=closing)){stop(now);reason="tap stops motion";return;}}
   else {
    if(now<coolUntil||used>=15000){reason="cooling; command discarded";return;}
    if(needsLocal&&!local){reason="local acknowledgement required";return;}
    if(local)needsLocal=false;
    bool desired=cmd==Cmd::Close;
    if(!(desired?i.close_ok:i.open_ok)){reason="already at endpoint";return;}
    closing=desired;waiting=true;waitUntil=now+500;reason="disabled direction dwell";
   }
  }
  if(waiting&&now>=waitUntil){waiting=false;run=true;started=now;reason="moving";}
  if(!run)return;
  uint64_t elapsed=now-started;
  if(elapsed>=40000){trip(now,Fault::Timeout);reason="40s timeout";return;}
  if(used>=40000){trip(now,Fault::Budget);reason="accumulated motor budget";return;}
  if(sustained(now,elapsed>50&&!i.en,enableBad,40)){trip(now,Fault::Enable);reason="hardware enable disagreement";return;}
  if(sustained(now,i.amps>=4,hard,80)){trip(now,Fault::HardCurrent);reason="hard current";return;}
  if(sustained(now,elapsed>=500&&i.amps>=1.6,jam,150)){trip(now,Fault::Jam);reason="running jam";return;}
  if(sustained(now,elapsed>=150&&i.amps<.25,low,150)){trip(now,Fault::NoCurrent);reason="no motor current";return;}
 }
};
