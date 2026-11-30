// M5.2 private-build controller. See COMMISSIONING.md before connecting motor.
#include <Arduino.h>
#include <atomic>
#include <Wire.h>
#include <Matter.h>
#include <MatterEndPoint.h>
#include <app/CommandHandlerInterface.h>
#include <app/CommandHandlerInterfaceRegistry.h>
#if !ARDUINO_USB_CDC_ON_BOOT
#error M5 requires USB CDC enabled; GPIO16/17 are motor control pins, never UART Serial.
#endif
#include <esp_task_wdt.h>
#include <esp_timer.h>
#include <driver/pulse_cnt.h>
#include "controller.h"
#include "freertos/queue.h"
using namespace esp_matter;
constexpr int RUN_PIN=2,PH_PIN=16,FAULT_PIN=17,OPEN_PIN=20,CLOSE_PIN=21;
constexpr bool ENCODER_INSTALLED=true; // Included single-channel Hall pulley pickup; disable only for motor-disabled bench work.
// Hall pulse direction is inferred from actual RUN/direction, never advertised as absolute position.
constexpr float CS_ADC_VOLTS_PER_AMP=0.000450f/(1.f/2490.f+1.f/10000.f+1.f/2000000.f)/2.f;
float currentZeroMv=0; // Measured only with RUN held low at startup.
constexpr float ADC_CURRENT_SCALE=1.0f; // Commission against known current before motor operation.
constexpr float NTC_SUPPLY_MV=3300.f; // Replace with measured 3V3 if calibration calls for it.
struct Request {Cmd cmd;uint64_t at;};
QueueHandle_t requests;
std::atomic<bool> remoteStop{false};
portMUX_TYPE edgeMux=portMUX_INITIALIZER_UNLOCKED;
volatile bool openEdge=false,closeEdge=false,driverEdge=false;
// Power-only installation: a fresh network command may start after boot cooling.
// Faults remain latched; recovering without local controls requires a power cycle.
Controller controller{false};
EncoderPosition position;
PulseWatch pulseWatch;
pcnt_unit_handle_t counter=nullptr;
int previousCount=0;
uint64_t nowMs(){return uint64_t(esp_timer_get_time())/1000;}
void IRAM_ATTR onOpenEdge(){portENTER_CRITICAL_ISR(&edgeMux);openEdge=true;portEXIT_CRITICAL_ISR(&edgeMux);}
void IRAM_ATTR onCloseEdge(){portENTER_CRITICAL_ISR(&edgeMux);closeEdge=true;portEXIT_CRITICAL_ISR(&edgeMux);}
void IRAM_ATTR onDriverEdge(){portENTER_CRITICAL_ISR(&edgeMux);driverEdge=true;portEXIT_CRITICAL_ISR(&edgeMux);}
void post(Cmd c){
 if(c==Cmd::Stop){remoteStop=true;return;}
 Request r{c,nowMs()};
 if(!requests||xQueueSend(requests,&r,0)!=pdTRUE)remoteStop=true;
}
class TransomCommands:public chip::app::CommandHandlerInterface {
public:
 explicit TransomCommands(uint16_t ep):CommandHandlerInterface(chip::MakeOptional<chip::EndpointId>(ep),0x0102){}
 void InvokeCommand(HandlerContext &ctx)override {
  using namespace chip::app::Clusters::WindowCovering::Commands;
  HandleCommand<UpOrOpen::DecodableType>(ctx,[](HandlerContext &c,const auto&){post(Cmd::Open);c.mCommandHandler.AddStatus(c.mRequestPath,chip::Protocols::InteractionModel::Status::Success);});
  HandleCommand<DownOrClose::DecodableType>(ctx,[](HandlerContext &c,const auto&){post(Cmd::Close);c.mCommandHandler.AddStatus(c.mRequestPath,chip::Protocols::InteractionModel::Status::Success);});
  HandleCommand<StopMotion::DecodableType>(ctx,[](HandlerContext &c,const auto&){post(Cmd::Stop);c.mCommandHandler.AddStatus(c.mRequestPath,chip::Protocols::InteractionModel::Status::Success);});
 }
};
class MatterInitAccess:public ArduinoMatter {public:static void init(){_init();}};
class TransomEndpoint:public MatterEndPoint {
public:
 bool attributeChangeCB(uint16_t,uint32_t,uint32_t,esp_matter_attr_val_t*)override{return true;}
 bool begin(){
  MatterInitAccess::init();
  esp_matter::endpoint::window_covering::config_t cfg(0);
  cfg.window_covering.type=0; // Roller-shade mechanism, lift only; percentage intentionally absent.
  cfg.window_covering.config_status=1;
  cfg.window_covering.operational_status=0;
  cfg.window_covering.feature_flags=esp_matter::cluster::window_covering::feature::lift::get_id();
  auto ep=esp_matter::endpoint::window_covering::create(esp_matter::node::get(),&cfg,ENDPOINT_FLAG_NONE,this);
  if(!ep)return false;
  setEndPointId(esp_matter::endpoint::get_id(ep));
  auto handler=new TransomCommands(getEndPointId());
  if(chip::app::CommandHandlerInterfaceRegistry::Instance().RegisterCommandHandler(handler)!=CHIP_NO_ERROR){delete handler;return false;}
  return true;
 }
 void report(bool run,bool close){
  static int previous=-1;int status=run?(close?10:5):0;
  if(status==previous)return;
  if(!chip::DeviceLayer::PlatformMgr().TryLockChipStack())return;
  auto val=esp_matter_bitmap8(status);
  if(updateAttributeVal(0x0102,0x000A,&val))previous=status;
  chip::DeviceLayer::PlatformMgr().UnlockChipStack();
 }
} transom;
struct Buttons {
 uint8_t raw=0,stable=0;uint64_t changed=0,neutral=0;bool armed=false;
 Cmd update(uint8_t value,uint64_t now){
  if(value!=raw){raw=value;changed=now;}
  if(now-changed<40)return Cmd::None;
  if(value==0){if(!neutral)neutral=now;if(now-neutral>=100)armed=true;}else neutral=0;
  if(value==stable)return Cmd::None;
  stable=value;
  if(value==3)return Cmd::Stop;
  if(!armed)return Cmd::None;
  if(value){armed=false;return value==1?Cmd::Open:Cmd::Close;}
  return Cmd::None;
 }
} buttons;
bool readExpander(uint8_t &value){
 Wire.beginTransmission(0x20);Wire.write(uint8_t(0));
 if(Wire.endTransmission(false))return false;
 if(Wire.requestFrom(uint8_t(0x20),uint8_t(1))!=1)return false;
 value=Wire.read();return true;
}
bool writeExpander(uint8_t reg,uint8_t value){Wire.beginTransmission(0x20);Wire.write(reg);Wire.write(value);return Wire.endTransmission()==0;}
void initEncoder(){
 pcnt_unit_config_t u{};u.high_limit=30000;u.low_limit=-30000;u.flags.accum_count=true;
 ESP_ERROR_CHECK(pcnt_new_unit(&u,&counter));
 pcnt_glitch_filter_config_t filt{};filt.max_glitch_ns=1000;
 ESP_ERROR_CHECK(pcnt_unit_set_glitch_filter(counter,&filt));
 pcnt_chan_config_t a{};a.edge_gpio_num=18;a.level_gpio_num=-1;
 pcnt_channel_handle_t ca;
 ESP_ERROR_CHECK(pcnt_new_channel(counter,&a,&ca));
 ESP_ERROR_CHECK(pcnt_channel_set_edge_action(ca,PCNT_CHANNEL_EDGE_ACTION_HOLD,PCNT_CHANNEL_EDGE_ACTION_INCREASE));
 ESP_ERROR_CHECK(pcnt_unit_add_watch_point(counter,30000));ESP_ERROR_CHECK(pcnt_unit_add_watch_point(counter,-30000));
 ESP_ERROR_CHECK(pcnt_unit_enable(counter));ESP_ERROR_CHECK(pcnt_unit_clear_count(counter));ESP_ERROR_CHECK(pcnt_unit_start(counter));
}
bool matterReady=false;
void setup(){
 digitalWrite(RUN_PIN,LOW);pinMode(RUN_PIN,OUTPUT);digitalWrite(PH_PIN,LOW);pinMode(PH_PIN,OUTPUT);
 Serial.begin(115200);
 pinMode(3,OUTPUT);digitalWrite(3,LOW);pinMode(14,OUTPUT);digitalWrite(14,HIGH); // Seeed external RF antenna.
 for(int pin:{FAULT_PIN,OPEN_PIN,CLOSE_PIN})pinMode(pin,INPUT);
 attachInterrupt(FAULT_PIN,onDriverEdge,FALLING);
 attachInterrupt(OPEN_PIN,onOpenEdge,FALLING);attachInterrupt(CLOSE_PIN,onCloseEdge,FALLING);
 analogReadResolution(12);analogSetPinAttenuation(0,ADC_11db);analogSetPinAttenuation(1,ADC_11db);
 Wire.begin(22,23,100000);Wire.setTimeOut(10);
 writeExpander(2,0);writeExpander(3,255);
 requests=xQueueCreate(4,sizeof(Request));
 delay(20); // RUN is still low; capture ADC/sense zero before any motor command.
 for(int n=0;n<64;n++){currentZeroMv+=analogReadMilliVolts(0);delay(1);}
 currentZeroMv/=64.f;
 if(ENCODER_INSTALLED)initEncoder();
 if(Matter.selectNetwork(MATTER_NETWORK_WIFI)&&transom.begin()){
  Matter.setVendorName("Private build");Matter.setProductName("Transom M5");
  Matter.begin();matterReady=true;
  Serial.println(Matter.getManualPairingCode());
 }
 // No wait-for-pairing loop: manual control operates independently of commissioning.
 esp_task_wdt_config_t watchdog{};watchdog.timeout_ms=1000;watchdog.idle_core_mask=0;watchdog.trigger_panic=true;
 if(esp_task_wdt_status(nullptr)==ESP_ERR_INVALID_STATE)esp_task_wdt_init(&watchdog);
 else esp_task_wdt_reconfigure(&watchdog);
 esp_task_wdt_add(nullptr);
}
void loop(){
 static uint64_t lastSample=0,lastReport=0,lastPrint=0;
 uint64_t now=nowMs();esp_task_wdt_reset();
 if(now-lastSample<20){delay(1);return;}lastSample=now;
 Input in;uint8_t exp=0;in.bus_ok=readExpander(exp);
 in.stop_ok=exp&4;in.en=exp&8;in.both_buttons=(exp&3)==3;
 in.open_ok=digitalRead(OPEN_PIN);in.close_ok=digitalRead(CLOSE_PIN);in.driver_ok=digitalRead(FAULT_PIN);
 portENTER_CRITICAL(&edgeMux);in.open_edge=openEdge;in.close_edge=closeEdge;in.driver_edge=driverEdge;openEdge=closeEdge=driverEdge=false;portEXIT_CRITICAL(&edgeMux);
 uint32_t cs=0,ntc=0;
 for(int n=0;n<8;n++){cs+=analogReadMilliVolts(0);ntc+=analogReadMilliVolts(1);}
 float cv=cs/8000.f,nv=ntc/8.f,ratio=nv/NTC_SUPPLY_MV;
 in.amps=fmaxf(0.f,cv-currentZeroMv/1000.f)/CS_ADC_VOLTS_PER_AMP*ADC_CURRENT_SCALE;
 in.sensor_ok=ratio>.01&&ratio<.99&&cv<3.0f&&currentZeroMv<200.f;
 in.temp=in.sensor_ok?1.f/(1.f/298.15f+logf(ratio/(1-ratio))/3977.f)-273.15f:NAN;
 Cmd cmd=buttons.update(exp&3,now);bool local=cmd!=Cmd::None;
 // Local inputs and STOP have priority. Discard all accumulated remote requests, never replay.
 if(remoteStop.exchange(false)){cmd=Cmd::Stop;local=false;xQueueReset(requests);}
 else if(local)xQueueReset(requests);
 else {Request r{},latest{};bool found=false;while(xQueueReceive(requests,&r,0)==pdTRUE){if(fresh(now,r.at)){latest=r;found=true;}}if(found)cmd=latest.cmd;}
 // Sample accumulated actual-pulley pulses before changing the output state.
 if(ENCODER_INSTALLED){
  int count=0;bool ok=pcnt_unit_get_count(counter,&count)==ESP_OK;
  int delta=ok?count-previousCount:0;
  if(ok)previousCount=count;
  in.encoder_ok=pulseWatch.healthy(now,controller.run,delta,ok);
  if(ok)position.observePulses(delta,controller.run,controller.closing);else position.reset();
 }
 bool wasRunning=controller.run,wasClosing=controller.closing;
 controller.step(now,in,cmd,local);
 // Disable before touching direction; direction changes happen only during the 500ms dwell.
 if(!controller.run)digitalWrite(RUN_PIN,LOW);
 if(digitalRead(PH_PIN)!=(controller.closing?HIGH:LOW)){digitalWrite(RUN_PIN,LOW);digitalWrite(PH_PIN,controller.closing?HIGH:LOW);}
 if(controller.run)digitalWrite(RUN_PIN,HIGH);
 if(ENCODER_INSTALLED){
  position.finishSample(wasRunning,wasClosing,controller.run,in.close_edge,in.open_edge,
   in.encoder_ok&&in.stop_ok&&cmd!=Cmd::Stop&&controller.fault==Fault::None);
 }
 if(now-lastReport>=100){lastReport=now;if(matterReady)transom.report(controller.run,controller.closing);}
 if(now-lastPrint>=1000){lastPrint=now;Serial.printf("run=%d dir=%s fault=%u current=%.3f temp=%.1f pulley_pulses=%lld pulley_turns=%.3f diagnostic_position=%d reason=%s\n",controller.run,controller.closing?"close":"open",unsigned(controller.fault),in.amps,in.temp,(long long)position.count,position.revolutions(),position.percentClosed(),controller.reason);}
 // Factory-reset command is accepted only with physical STOP pressed and motor disabled.
 if(Serial.available()&&Serial.read()=='R'&&!in.stop_ok&&!controller.run){digitalWrite(RUN_PIN,LOW);Matter.decommission();}
}
