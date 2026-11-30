"""M4 deterministic maintained-switch controller. No hardware or network imports."""
import math

class Controller:
    TIMEOUT=40000
    def __init__(self):
        self.run=False;self.direction=None;self.state='blocked';self.fault=None;self.reason='boot_off_required'
        self.last=None;self.off_since=None;self.raw=None;self.raw_since=0
        self.start_ms=0;self.wait_until=0;self.hard_since=None;self.jam_since=None;self.low_since=None
        self.used_ms=0;self.last_stop=None;self.cool_until=0;self.boot_ms=None;self.cross_since=None
    def output(self):
        return dict(run=self.run,direction=self.direction,state=self.state,fault=self.fault,reason=self.reason)
    def _stop(self,now,reason,fault=None):
        if self.run:
            self.last_stop=now
        self.run=False;self.direction=None;self.state='fault' if fault else 'blocked'
        self.reason=reason;self.fault=fault;self.off_since=None
        self.hard_since=self.jam_since=self.low_since=None
        if fault:self.cool_until=max(self.cool_until,now+60000)
    def _trip(self,now,reason):self._stop(now,reason,reason)
    def step(self,now,i):
        if self.boot_ms is None:
            self.boot_ms=now;self.cool_until=now+60000
        delta=0 if self.last is None else now-self.last
        if self.run and delta>0:self.used_ms+=delta
        if self.state in ('running','waiting') and self.last is not None and (delta<0 or delta>100):
            self.last=now;self._trip(now,'scheduler');return self.output()
        self.last=now
        if not self.run and self.last_stop is not None and now-self.last_stop>=60000:self.used_ms=0
        o=bool(i['open_cmd']);c=bool(i['close_cmd']);req='open' if o and not c else 'close' if c and not o else None
        if (o,c)!=self.raw:self.raw=(o,c);self.raw_since=now
        amps=i['amps'];temp=i['board_c']
        healthy=i['sensor_ok'] and math.isfinite(amps) and 0<=amps<=5.8 and math.isfinite(temp) and -40<=temp<=125
        crossed=(not o and i['open_nc']) or (not c and i['close_nc'])
        if crossed:
            if self.cross_since is None:self.cross_since=now
        else:self.cross_since=None
        problem='commands' if o and c else 'sensor' if not healthy else 'temperature' if temp>=65 else 'driver' if not i['driver_ok'] else 'crosswire' if crossed and now-self.cross_since>=40 else None
        if problem and self.fault is None:self._trip(now,problem)
        if not o and not c:
            if self.run or self.state=='waiting':self._stop(now,'off')
            if self.off_since is None:self.off_since=now
            if self.fault:
                can_clear=problem is None and temp<50 and amps<.08
                if can_clear and now-self.off_since>=1000:
                    self.fault=None;self.state='ready';self.reason='off_acknowledged'
            elif problem is None and now-self.off_since>=200:
                self.state='ready';self.reason='off_ready'
            return self.output()
        self.off_since=None
        if self.fault:return self.output()
        if crossed:
            if self.run or self.state=='waiting':self._stop(now,'incoherent_inputs')
            return self.output()
        if self.state in ('running','waiting'):
            if req!=self.direction:self._trip(now,'return_to_off');return self.output()
            target=i[self.direction+'_nc']
            event=i.get(self.direction+'_edge',False)
            if not target or event:self._stop(now,'endpoint');return self.output()
        if self.state=='ready' and now-self.raw_since>=30:
            if self.used_ms>=15000 or now<self.cool_until:self._stop(now,'cooling');return self.output()
            if not i[req+'_nc']:self._stop(now,'endpoint');return self.output()
            self.direction=req;self.state='waiting';self.reason='brake_dwell';self.wait_until=now+500
        if self.state=='waiting' and now>=self.wait_until:
            self.run=True;self.state='running';self.reason='moving';self.start_ms=now
        if not self.run:return self.output()
        elapsed=now-self.start_ms
        if elapsed>=self.TIMEOUT:self._trip(now,'timeout');return self.output()
        if self.used_ms>=self.TIMEOUT:self._trip(now,'thermal_budget');return self.output()
        if amps>=4.0:
            if self.hard_since is None:self.hard_since=now
            if now-self.hard_since>=80:self._trip(now,'hard_current');return self.output()
        else:self.hard_since=None
        if elapsed>=500 and amps>=1.6:
            if self.jam_since is None:self.jam_since=now
            if now-self.jam_since>=150:self._trip(now,'jam');return self.output()
        else:self.jam_since=None
        if elapsed>=150 and amps<.08:
            if self.low_since is None:self.low_since=now
            if now-self.low_since>=150:self._trip(now,'no_current');return self.output()
        else:self.low_since=None
        return self.output()
