#pragma once
#include <cstdint>
#include <cmath>

// Hardware-independent control core, not a flashed device driver.
// Caller supplies monotonic milliseconds, coherent/debounced endpoint samples,
// hardware PERMIT feedback and a fresh current reading. No GPIO/network code here.
namespace transom {
enum class Direction { none, open, close };
enum class State { disarmed, idle, waiting, running, settling, fault };
enum class Position { unknown, open, closed };
enum class Fault { none, invalid_config, sensor, limits, overload, timeout, scheduler, permit, early_limit, thermal_sensor, motor_hot, board_hot };
struct Config {
  bool commissioned=false;
  uint64_t open_timeout_ms=0, close_timeout_ms=0;
  uint64_t minimum_full_trip_ms=0;
  float trip_a=0; // measured operating envelope must justify this setting
  uint64_t overload_ms=250, startup_ms=300, sensor_max_age_ms=150;
  bool thermal_qualified=false;
  float motor_trip_c=0,board_trip_c=0,motor_reset_c=0,board_reset_c=0;
  uint64_t thermal_max_age_ms=1000;
  bool valid() const {
    return commissioned && open_timeout_ms>1000 && close_timeout_ms>1000 &&
      minimum_full_trip_ms>0 && minimum_full_trip_ms<open_timeout_ms && minimum_full_trip_ms<close_timeout_ms &&
      std::isfinite(trip_a) && trip_a>0 && trip_a<=1.0f && startup_ms<=300 &&
      overload_ms>0 && overload_ms<=250 && sensor_max_age_ms>0 && sensor_max_age_ms<=150 &&
      thermal_qualified && std::isfinite(motor_trip_c) && std::isfinite(board_trip_c) &&
      std::isfinite(motor_reset_c) && std::isfinite(board_reset_c) &&
      motor_trip_c>25 && motor_trip_c<=85 && board_trip_c>25 && board_trip_c<=85 &&
      motor_reset_c>=0 && motor_reset_c<=motor_trip_c-5 &&
      board_reset_c>=0 && board_reset_c<=board_trip_c-5 &&
      thermal_max_age_ms>0 && thermal_max_age_ms<=1000;
  }
};
struct Inputs {
  bool open_nc=true,open_no=false,close_nc=true,close_no=false;
  bool sensor_ok=false,permit=false,buttons_released=true,stop=false;
  float amps=0;
  uint64_t sample_ms=0;
  bool motor_temp_ok=false,board_temp_ok=false;
  float motor_c=0,board_c=0;
  uint64_t motor_temp_ms=0,board_temp_ms=0;
};
class Controller {
 public:
  const Config cfg;
  State state=State::disarmed;
  Position position=Position::unknown;
  Fault fault=Fault::none;
  bool auto_enabled=false, persist_fault_requested=false;
  explicit Controller(Config c):cfg(c){}
  // Only a local, explicit acknowledgement after inspection may call arm.
  // Adapter must clear/store persistent fault state successfully before calling.
  bool arm(uint64_t now,const Inputs& i,bool local_ack,bool storage_ok) {
    if(!local_ack || !storage_ok || !i.buttons_released || i.stop || !cfg.valid() || !healthy(now,i) || thermal_fault(now,i)!=Fault::none || i.motor_c>cfg.motor_reset_c || i.board_c>cfg.board_reset_c || !valid_limits(i))return false;
    stop(); armed=true; fault=Fault::none; persist_fault_requested=false; state=State::idle;
    position=i.open_no?Position::open:(i.close_no?Position::closed:Position::unknown);
    last_tick=now; tick_seen=true; return true;
  }
  void stop() { state=(fault!=Fault::none?State::fault:(armed?State::idle:State::disarmed)); dir=Direction::none; auto_enabled=false; over_since=0; }
  void trip(Fault f){armed=false;fault=f;stop();state=State::fault;position=Position::unknown;persist_fault_requested=true;}
  bool enable_auto(){if(state!=State::idle || position==Position::unknown || fault!=Fault::none)return false;auto_enabled=true;return true;}
  bool request(Direction d,uint64_t now,const Inputs& i,bool manual) {
    if(d==Direction::none){stop();return true;}
    if(!armed || state==State::disarmed || state==State::fault || fault!=Fault::none || !cfg.valid())return false;
    if(!manual && (!auto_enabled || position==Position::unknown))return false;
    const auto tf=thermal_fault(now,i);
    if(tf!=Fault::none){trip(tf);return false;}
    if(!healthy(now,i)){trip(Fault::sensor);return false;}
    if(!valid_limits(i)){trip(Fault::limits);return false;}
    if(!i.permit){trip(Fault::permit);return false;}
    if(i.stop){stop();return false;}
    if((state==State::running || state==State::waiting) && dir==d)return true; // never renew timeout
    if(target_hit(d,i)){stop();return false;}
    if(manual)auto_enabled=false;
    from_opposite=(d==Direction::open && position==Position::closed)||(d==Direction::close && position==Position::open);
    dir=d;state=State::waiting;deadline=now+500;over_since=0;position=Position::unknown;
    return true;
  }
  void tick(uint64_t now,const Inputs& i) {
    if(state!=State::disarmed && state!=State::fault){const auto tf=thermal_fault(now,i);if(tf!=Fault::none){trip(tf);return;}}
    if(i.stop){stop();last_tick=now;tick_seen=true;return;}
    if((state==State::running || state==State::waiting || state==State::settling) && tick_seen && (now<last_tick || now-last_tick>100)){trip(Fault::scheduler);return;}
    last_tick=now;tick_seen=true;
    if(state==State::disarmed || state==State::fault)return;
    if(!healthy(now,i)){trip(Fault::sensor);return;}
    if(!i.permit){trip(Fault::permit);return;}
    if(state==State::settling){
      if(now-settle_start<30)return;
      if(!valid_limits(i) || !target_hit(dir,i)){trip(Fault::limits);return;}
      if(from_opposite && settle_start-start<cfg.minimum_full_trip_ms){trip(Fault::early_limit);return;}
      position=dir==Direction::open?Position::open:Position::closed;state=State::idle;dir=Direction::none;return;
    }
    // The hardware NC gate removes power before software sees this transition.
    if(state==State::running && !target_nc(dir,i)){state=State::settling;settle_start=now;return;}
    if(!valid_limits(i)){trip(Fault::limits);return;}
    if(state==State::waiting && now>=deadline){
      if(target_hit(dir,i)){stop();return;}
      state=State::running;start=now;over_since=0;
    }
    if(state!=State::running)return;
    uint64_t limit=dir==Direction::open?cfg.open_timeout_ms:cfg.close_timeout_ms;
    if(now-start>=limit){trip(Fault::timeout);return;}
    if(now-start>=cfg.startup_ms && i.amps>=cfg.trip_a){
      if(!over_since)over_since=now;
      if(now-over_since>=cfg.overload_ms){trip(Fault::overload);return;}
    }else over_since=0;
  }
  Direction output()const{return state==State::running?dir:Direction::none;}
 private:
  Direction dir=Direction::none;
  uint64_t deadline=0,start=0,settle_start=0,over_since=0,last_tick=0;
  bool armed=false,from_opposite=false,tick_seen=false;
  bool healthy(uint64_t n,const Inputs&i)const{return i.sensor_ok && std::isfinite(i.amps) && i.amps>=-0.05f && i.amps<=3.2f && i.sample_ms<=n && n-i.sample_ms<=cfg.sensor_max_age_ms;}
  Fault thermal_fault(uint64_t n,const Inputs&i)const{
    if(!i.motor_temp_ok || !i.board_temp_ok || !std::isfinite(i.motor_c) || !std::isfinite(i.board_c) ||
       i.motor_c < -40 || i.motor_c > 150 || i.board_c < -40 || i.board_c > 150 ||
       i.motor_temp_ms>n || i.board_temp_ms>n || n-i.motor_temp_ms>cfg.thermal_max_age_ms || n-i.board_temp_ms>cfg.thermal_max_age_ms)return Fault::thermal_sensor;
    if(i.motor_c>=cfg.motor_trip_c)return Fault::motor_hot;
    if(i.board_c>=cfg.board_trip_c)return Fault::board_hot;
    return Fault::none;
  }
  bool valid_limits(const Inputs&i)const{return i.open_nc!=i.open_no && i.close_nc!=i.close_no && !(i.open_no&&i.close_no);}
  bool target_hit(Direction d,const Inputs&i)const{return d==Direction::open?i.open_no:i.close_no;}
  bool target_nc(Direction d,const Inputs&i)const{return d==Direction::open?i.open_nc:i.close_nc;}
};
// Truth table for the proposed independent hardware gates.
inline Direction hardware(Direction request,bool contradictory_commands,bool open_nc,bool close_nc,bool permit){
 if(!permit || contradictory_commands)return Direction::none;
 if(request==Direction::open && open_nc)return request;
 if(request==Direction::close && close_nc)return request;
 return Direction::none;
}
}
