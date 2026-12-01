#pragma once
#include <cstddef>
#include <cstdint>
#include <array>

namespace smc {
inline uint8_t crc(const uint8_t *bytes, size_t n) {
  uint8_t value=0;
  while(n--) {
    value^=*bytes++;
    for(int i=0;i<8;i++) {if(value&1)value^=0x91;value>>=1;}
  }
  return value;
}
inline std::array<uint8_t,4> speed(int value) {
  int magnitude=value<0?-value:value;
  if(magnitude>3200)magnitude=3200;
  std::array<uint8_t,4> bytes{uint8_t(value<0?0x86:0x85),
    uint8_t(magnitude&31),uint8_t(magnitude>>5),0};
  bytes[3]=crc(bytes.data(),3);return bytes;
}
inline bool decode(const uint8_t *bytes,size_t n,uint16_t &value) {
  if(n!=3||bytes[2]!=crc(bytes,2))return false;
  value=uint16_t(bytes[0])|(uint16_t(bytes[1])<<8);return true;
}
struct Sample {
  uint16_t errors=0,occurred=0,limits=0,openRaw=0,closeRaw=0,
    current=0,temperature=0,vin=0,limitCode=0,uptime=0;
  int16_t speed=0;
  bool openOK()const{return openRaw<3000;}
  bool closeOK()const{return closeRaw<3000;}
  bool valid()const{return openRaw<=4095&&closeRaw<=4095&&temperature<=2000;}
  // Safe-start, selected limit and initial timeout are expected while stopped.
  bool fatal(bool running)const {
    constexpr uint16_t mask=0x03E6; // invalid channel,serial,VIN,temp,driver,ERR.
    return bool((errors|occurred)&mask)||bool(running&&((errors|occurred)&8));
  }
};
} // namespace smc
