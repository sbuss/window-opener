#include "../firmware/M6/smc_protocol.h"
#include <cassert>
int main(){
  const uint8_t example[]={0x83,0x01};assert(smc::crc(example,2)==0x17);
  auto forward=smc::speed(3200),reverse=smc::speed(-3200);
  assert(forward[0]==0x85&&forward[1]==0&&forward[2]==100);
  assert(reverse[0]==0x86&&reverse[1]==0&&reverse[2]==100);
  assert(smc::speed(32767)==forward);
  uint8_t response[]={0x34,0x12,0};response[2]=smc::crc(response,2);
  uint16_t value=0;assert(smc::decode(response,3,value)&&value==0x1234);
  for(int i=0;i<3;i++){response[i]^=1;assert(!smc::decode(response,3,value));response[i]^=1;}
  assert(!smc::decode(response,2,value));
  smc::Sample s;assert(s.valid()&&s.openOK()&&s.closeOK());
  s.openRaw=4095;assert(!s.openOK()&&s.closeOK());
  s.closeRaw=4095;assert(!s.closeOK());
  s.openRaw=65535;assert(!s.valid());s.openRaw=0;
  s.temperature=3000;assert(!s.valid());s.temperature=250;
  for(uint16_t e:{uint16_t(2),uint16_t(4),uint16_t(32),uint16_t(64),uint16_t(128),uint16_t(256),uint16_t(512)}){
    s.errors=e;assert(s.fatal(false)&&s.fatal(true));s.errors=0;s.occurred=e;assert(s.fatal(false));s.occurred=0;
  }
  s.errors=1;assert(!s.fatal(false));s.errors=8;assert(!s.fatal(false)&&s.fatal(true));
}
