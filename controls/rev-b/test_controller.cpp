#include "controller.hpp"
#include <cassert>
#include <iostream>
using namespace transom;
Config cfg(){Config c;c.commissioned=true;c.open_timeout_ms=3000;c.close_timeout_ms=4000;c.minimum_full_trip_ms=800;c.trip_a=.7f;return c;}
Inputs good(uint64_t t){Inputs i;i.sensor_ok=true;i.permit=true;i.sample_ms=t;i.amps=.25;return i;}
void steps(Controller&c,uint64_t a,uint64_t b,Inputs i,float amps=.25){for(auto t=a;t<=b;t+=50){i.sample_ms=t;i.amps=amps;c.tick(t,i);}}
int main(){int n=0;
 {Controller c(cfg());auto i=good(0);c.stop();assert(!c.request(Direction::open,0,i,true));assert(c.output()==Direction::none);++n;}
 {Controller c(Config{});assert(!c.arm(0,good(0),true,true));++n;}
 {Controller c(cfg());assert(!c.arm(0,good(0),false,true));assert(!c.arm(0,good(0),true,false));++n;}
 {Controller c(cfg());auto i=good(0);assert(c.arm(0,i,true,true));assert(c.request(Direction::open,0,i,true));steps(c,0,450,i);assert(c.output()==Direction::none);steps(c,500,500,i);assert(c.output()==Direction::open);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,200,i);c.stop();steps(c,250,700,i);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,600,i);i.sample_ms=600;c.request(Direction::close,600,i,true);assert(c.output()==Direction::none);steps(c,650,1050,i);assert(c.output()==Direction::none);steps(c,1100,1100,i);assert(c.output()==Direction::close);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,700,i);for(uint64_t t=750;t<=3500;t+=50){i.sample_ms=t;c.request(Direction::open,t,i,true);c.tick(t,i);}assert(c.fault==Fault::timeout);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);steps(c,550,1050,i,1.6);assert(c.fault==Fault::overload);assert(c.persist_fault_requested);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);for(uint64_t t=550;t<=700;t+=50){i.sample_ms=500;c.tick(t,i);}assert(c.fault==Fault::sensor);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.sample_ms=700;c.tick(700,i);assert(c.fault==Fault::scheduler);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,900,i);i.open_nc=false;i.sample_ms=950;c.tick(950,i);assert(c.output()==Direction::none);i.sample_ms=1000;c.tick(1000,i);assert(c.fault==Fault::limits);++n;}
 {Controller c(cfg());auto i=good(0);i.close_nc=false;i.close_no=true;c.arm(0,i,true,true);assert(c.enable_auto());c.request(Direction::open,0,i,false);steps(c,0,500,i);i.close_nc=true;i.close_no=false;steps(c,550,1400,i);i.open_nc=false;i.open_no=true;steps(c,1450,1500,i);assert(c.position==Position::open && c.state==State::idle);++n;}
 {Controller c(cfg());auto i=good(0);i.close_nc=false;i.close_no=true;c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.close_nc=true;i.close_no=false;i.open_nc=false;i.open_no=true;steps(c,550,600,i);assert(c.fault==Fault::early_limit);++n;}
 {Controller c(cfg());auto i=good(0);i.open_no=true;assert(!c.arm(0,i,true,true));++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.trip(Fault::overload);c.stop();assert(!c.request(Direction::open,0,i,true));assert(c.arm(0,i,true,true));assert(c.output()==Direction::none&&!c.auto_enabled);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.permit=false;i.sample_ms=550;c.tick(550,i);assert(c.fault==Fault::permit);++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);assert(!c.enable_auto());assert(!c.request(Direction::open,0,i,false));++n;}
 {Controller c(cfg());auto i=good(0);c.arm(0,i,true,true);c.request(Direction::open,0,i,true);steps(c,0,500,i);i.stop=true;i.sample_ms=550;c.tick(550,i);assert(c.output()==Direction::none);++n;}
 {Controller c(cfg());auto i=good(0);i.amps=NAN;assert(!c.arm(0,i,true,true));++n;}
 int truth=0;for(int d=0;d<3;++d)for(int conflict=0;conflict<2;++conflict)for(int op=0;op<2;++op)for(int cl=0;cl<2;++cl)for(int permit=0;permit<2;++permit){auto out=hardware(Direction(d),conflict,op,cl,permit);if(!permit||conflict||(d==1&&!op)||(d==2&&!cl))assert(out==Direction::none);else assert(out==Direction(d));++truth;}
 std::cout<<n<<" control scenarios and "<<truth<<" hardware-gate truth cases passed\n";
}
