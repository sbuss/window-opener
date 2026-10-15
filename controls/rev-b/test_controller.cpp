#include "controller.hpp"
#include <cassert>
#include <iostream>
using namespace transom;
Config cfg(){Config c;c.commissioned=true;c.open_timeout_ms=3000;c.close_timeout_ms=4000;c.minimum_full_trip_ms=800;c.trip_a=.7f;c.thermal_qualified=true;c.motor_trip_c=65;c.board_trip_c=70;c.motor_reset_c=55;c.board_reset_c=60;return c;}
Inputs good(uint64_t t){Inputs i;i.sensor_ok=true;i.permit=true;i.sample_ms=t;i.amps=.25;i.motor_temp_ok=i.board_temp_ok=true;i.motor_c=i.board_c=30;i.motor_temp_ms=i.board_temp_ms=t;return i;}
void steps(Controller&c,uint64_t a,uint64_t b,Inputs i,float amps=.25){for(auto t=a;t<=b;t+=50){i.sample_ms=t;i.motor_temp_ms=i.board_temp_ms=t;i.amps=amps;c.tick(t,i);}}
int main(){int n=0;
 {Controller c(cfg());auto i=good(0);c.stop();assert(!c.request(Direction::open,0,i,true));assert(c.output()==Direction::none);++n;}
 {Controller c(Config{});assert(!c.arm(0,good(0),true,true));++n;}
 {Controller c(cfg());assert(!c.arm(0,good(0),false,true));assert(!c.arm(0,good(0),true,false));++n;}
 {Controller c(cfg());auto i=good(0);assert(c.arm(0,i,true,true));assert(c.request(Direction::open,0,i,true));steps(c,0,450,i);assert(c.output()==Direction::none);steps(c,500,500,i);assert(c.output()==Direction::open);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,200,i);c.stop();steps(c,250,700,i);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,600,i);i.sample_ms=600;c.request(Direction::close,600,i,true);assert(c.output()==Direction::none);steps(c,650,1050,i);assert(c.output()==Direction::none);steps(c,1100,1100,i);assert(c.output()==Direction::close);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,700,i);for(uint64_t t=750;t<=3500;t+=50){i.sample_ms=t;i.motor_temp_ms=i.board_temp_ms=t;c.request(Direction::open,t,i,true);c.tick(t,i);}assert(c.fault==Fault::timeout);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);steps(c,550,1050,i,1.6);assert(c.fault==Fault::overload);assert(c.persist_fault_requested);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);for(uint64_t t=550;t<=700;t+=50){i.sample_ms=500;c.tick(t,i);}assert(c.fault==Fault::sensor);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.sample_ms=700;c.tick(700,i);assert(c.fault==Fault::scheduler);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,900,i);i.open_nc=false;i.sample_ms=950;i.motor_temp_ms=i.board_temp_ms=950;c.tick(950,i);assert(c.output()==Direction::none);i.sample_ms=1000;i.motor_temp_ms=i.board_temp_ms=1000;c.tick(1000,i);assert(c.fault==Fault::limits);++n;}
 {Controller c(cfg());auto i=good(0);i.close_nc=false;i.close_no=true;c.arm(0,i,true,true);assert(c.enable_auto());c.request(Direction::open,0,i,false);steps(c,0,500,i);i.close_nc=true;i.close_no=false;steps(c,550,1400,i);i.open_nc=false;i.open_no=true;steps(c,1450,1500,i);assert(c.position==Position::open && c.state==State::idle);++n;}
 {Controller c(cfg());auto i=good(0);i.close_nc=false;i.close_no=true;c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.close_nc=true;i.close_no=false;i.open_nc=false;i.open_no=true;steps(c,550,600,i);assert(c.fault==Fault::early_limit);++n;}
 {Controller c(cfg());auto i=good(0);i.open_no=true;assert(!c.arm(0,i,true,true));++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.trip(Fault::overload);c.stop();assert(!c.request(Direction::open,0,i,true));assert(c.arm(0,i,true,true));assert(c.output()==Direction::none&&!c.auto_enabled);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.permit=false;i.sample_ms=550;c.tick(550,i);assert(c.fault==Fault::permit);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);assert(!c.enable_auto());assert(!c.request(Direction::open,0,i,false));++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.stop=true;i.sample_ms=550;c.tick(550,i);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);i.amps=NAN;assert(!c.arm(0,i,true,true));++n;}

 // Thermal limits here are test fixtures, not approved physical settings.
 {auto c0=cfg();c0.thermal_qualified=false;Controller c(c0);assert(!c.arm(0,good(0),true,true));++n;}
 {auto c0=cfg();c0.motor_reset_c=c0.motor_trip_c;assert(!c0.valid());++n;}
 {for(int which=0;which<2;++which){Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i=good(550);if(which==0)i.motor_c=c.cfg.motor_trip_c;else i.board_c=c.cfg.board_trip_c;c.tick(550,i);assert(c.output()==Direction::none);assert(c.fault==(which==0?Fault::motor_hot:Fault::board_hot));assert(c.persist_fault_requested);i=good(600);c.tick(600,i);assert(c.state==State::fault);assert(!c.request(Direction::open,600,i,true));assert(!c.arm(600,i,false,true));assert(c.arm(600,i,true,true));assert(c.output()==Direction::none&&!c.auto_enabled);}++n;}
 {Controller c(cfg());auto i=good(0);assert(c.arm(0,i,true,true));i.motor_c=c.cfg.motor_trip_c-.01f;c.tick(0,i);assert(c.fault==Fault::none);i.motor_c=c.cfg.motor_trip_c;i.stop=true;c.tick(0,i);assert(c.fault==Fault::motor_hot);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.trip(Fault::motor_hot);i.motor_c=c.cfg.motor_reset_c+.01f;assert(!c.arm(0,i,true,true));i.motor_c=c.cfg.motor_reset_c;assert(c.arm(0,i,true,true));++n;}
 {for(int which=0;which<6;++which){Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);i=good(50);if(which==0)i.motor_temp_ok=false;if(which==1)i.board_temp_ok=false;if(which==2)i.motor_c=NAN;if(which==3)i.board_c=INFINITY;if(which==4)i.motor_temp_ms=51;if(which==5)i.board_c=-41;c.tick(50,i);assert(c.fault==Fault::thermal_sensor);assert(c.output()==Direction::none);}++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);for(uint64_t t=50;t<=1050;t+=50){i=good(t);i.motor_temp_ms=0;c.tick(t,i);}assert(c.fault==Fault::thermal_sensor);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);i.motor_c=c.cfg.motor_trip_c;assert(!c.request(Direction::open,0,i,true));assert(c.fault==Fault::motor_hot);++n;}
 int truth=0;for(int d=0;d<3;++d)for(int conflict=0;conflict<2;++conflict)for(int op=0;op<2;++op)for(int cl=0;cl<2;++cl)for(int permit=0;permit<2;++permit){auto out=hardware(Direction(d),conflict,op,cl,permit);if(!permit||conflict||(d==1&&!op)||(d==2&&!cl))assert(out==Direction::none);else assert(out==Direction(d));++truth;}
 std::cout<<n<<" control scenarios and "<<truth<<" hardware-gate truth cases passed\n";
}
