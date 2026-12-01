// M6 stock modules. Commission hardware before enabling motion.
#include <Arduino.h>
#include <atomic>
#include <Matter.h>
#include <MatterEndPoint.h>
#include <app/CommandHandlerInterface.h>
#include <app/CommandHandlerInterfaceRegistry.h>
#include <ArduinoOTA.h>
#include <WiFi.h>
#include <Preferences.h>
#include <mdns.h>
#include <esp_ota_ops.h>
#include <esp_task_wdt.h>
#include <esp_timer.h>
#include <driver/pulse_cnt.h>
#include "controller.h"
#include "smc_protocol.h"
#include "ota_public_key.h"
#include "freertos/queue.h"
#if !ARDUINO_USB_CDC_ON_BOOT
#error USB CDC must be enabled for local provisioning and recovery.
#endif
using namespace esp_matter;
constexpr int HALL_PIN=9,SMC_RX=38,SMC_TX=39;
struct Request {Cmd cmd;uint64_t at;};
QueueHandle_t requests;
std::atomic<bool> remoteStop{false},otaBusy{false},otaStopped{false};
Controller controller{false};
EncoderPosition position;
PulseWatch pulseWatch;
pcnt_unit_handle_t counter=nullptr;
int previousCount=0;
Preferences preferences;
String otaAuth;
bool commissioned=false,matterReady=false;
uint16_t expectedLimit=0;
uint64_t nowMs(){return uint64_t(esp_timer_get_time())/1000;}
void post(Cmd c){
 if(c==Cmd::Stop){remoteStop=true;return;}
 Request r{c,nowMs()};
 if(!requests||xQueueSend(requests,&r,0)!=pdTRUE)remoteStop=true;
}
class StockMotor {
public:
 smc::Sample sample;
 bool good=false;
 bool command(const uint8_t *bytes,size_t n){
  uint8_t packet[8];if(n>7)return false;
  memcpy(packet,bytes,n);packet[n]=smc::crc(bytes,n);
  return Serial1.write(packet,n+1)==n+1;
 }
 bool one(uint8_t c){return command(&c,1);}
 void stop(){one(0xE0);} // Stored zero deceleration makes this immediate + safe-start latch.
 bool variable(uint8_t id,uint16_t &out){
  while(Serial1.available())Serial1.read();
  uint8_t cmd[]={0xA1,id};if(!command(cmd,2))return false;
  uint8_t bytes[3];size_t n=0;uint64_t until=esp_timer_get_time()+5000;
  while(n<3&&uint64_t(esp_timer_get_time())<until){
   if(Serial1.available())bytes[n++]=Serial1.read();else delayMicroseconds(50);
  }
  return smc::decode(bytes,n,out);
 }
 bool read(){
  smc::Sample next;uint16_t speed=0;
  good=variable(0,next.errors)&&variable(1,next.occurred)&&variable(3,next.limits)&&
   variable(13,next.openRaw)&&variable(17,next.closeRaw)&&variable(44,next.current)&&
   variable(24,next.temperature)&&variable(23,next.vin)&&variable(42,next.limitCode)&&
   variable(28,next.uptime)&&variable(21,speed);
  next.speed=int16_t(speed);if(good)sample=next;return good;
 }
 void drive(bool closing,bool starting){
  if(starting)one(0x83); // Only for a fresh, accepted command; never periodic fault clearing.
  auto frame=smc::speed(closing?-3200:3200);Serial1.write(frame.data(),frame.size());
 }
} motor;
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
void initEncoder(){
 pcnt_unit_config_t u{};u.high_limit=30000;u.low_limit=-30000;u.flags.accum_count=true;
 ESP_ERROR_CHECK(pcnt_new_unit(&u,&counter));
 pcnt_glitch_filter_config_t filt{};filt.max_glitch_ns=1000;
 ESP_ERROR_CHECK(pcnt_unit_set_glitch_filter(counter,&filt));
 pcnt_chan_config_t a{};a.edge_gpio_num=9;a.level_gpio_num=-1;
 pcnt_channel_handle_t ca;
 ESP_ERROR_CHECK(pcnt_new_channel(counter,&a,&ca));
 ESP_ERROR_CHECK(pcnt_channel_set_edge_action(ca,PCNT_CHANNEL_EDGE_ACTION_HOLD,PCNT_CHANNEL_EDGE_ACTION_INCREASE));
 ESP_ERROR_CHECK(pcnt_unit_add_watch_point(counter,30000));ESP_ERROR_CHECK(pcnt_unit_add_watch_point(counter,-30000));
 ESP_ERROR_CHECK(pcnt_unit_enable(counter));ESP_ERROR_CHECK(pcnt_unit_clear_count(counter));ESP_ERROR_CHECK(pcnt_unit_start(counter));
}

void otaTask(void*){
 String auth=otaAuth;
 if(auth.length()<32){vTaskDelete(nullptr);return;}
 static UpdaterRSAVerifier signature(OTA_PUBLIC_KEY,sizeof(OTA_PUBLIC_KEY),HASH_SHA256);
 ArduinoOTA.setHostname("transom-opener");
 ArduinoOTA.setMdnsEnabled(false); // Do not reset Matter's shared mDNS responder.
 ArduinoOTA.setPassword(auth.c_str());ArduinoOTA.setSignature(&signature);
 ArduinoOTA.onStart([](){
  if(ArduinoOTA.getCommand()!=U_FLASH)ESP.restart();
  otaStopped=false;otaBusy=true;remoteStop=true;
  uint64_t until=nowMs()+600;
  while(!otaStopped&&nowMs()<until)vTaskDelay(pdMS_TO_TICKS(5));
  if(!otaStopped)ESP.restart(); // SMC's250ms timeout stops independently; no flashing without stop ack.
 });
 ArduinoOTA.onEnd([](){Serial.println("Signed update accepted; reboot remains stopped");});
 ArduinoOTA.onError([](ota_error_t){otaBusy=true;Serial.println("OTA failed; motion remains inhibited until reboot");});
 bool begun=false;
 for(;;){
  if(WiFi.isConnected()){
   if(!begun){
    ArduinoOTA.begin();
    mdns_txt_item_t txt[]={{"board","esp32s3"},{"auth_upload","yes"},{"tcp_check","no"},{"ssh_upload","no"}};
    mdns_service_add("Transom OTA","_arduino","_tcp",3232,txt,4);
    begun=true;
   }
   ArduinoOTA.handle();
  }
  vTaskDelay(pdMS_TO_TICKS(10));
 }
}
void setup(){
 Serial.begin(115200);
 Serial1.begin(115200,SERIAL_8N1,SMC_RX,SMC_TX);
 motor.stop();
 pinMode(HALL_PIN,INPUT);
 pinMode(NEOPIXEL_POWER,OUTPUT);digitalWrite(NEOPIXEL_POWER,LOW);
 requests=xQueueCreate(4,sizeof(Request));
 preferences.begin("transom",false);
 otaAuth=preferences.getString("ota_auth","");
 expectedLimit=preferences.getUShort("smc_limit",0);
 commissioned=preferences.getBool("armed",false);
 initEncoder();
 if(Matter.selectNetwork(MATTER_NETWORK_WIFI)&&transom.begin()){
  Matter.setVendorName("Private build");Matter.setProductName("Transom M6 stock modules");
  Matter.begin();matterReady=true;Serial.println(Matter.getManualPairingCode());
 }
 esp_task_wdt_config_t wd{};wd.timeout_ms=1000;wd.trigger_panic=true;
 if(esp_task_wdt_status(nullptr)==ESP_ERR_INVALID_STATE)esp_task_wdt_init(&wd);else esp_task_wdt_reconfigure(&wd);
 esp_task_wdt_add(nullptr);
 xTaskCreatePinnedToCore(otaTask,"signed-ota",8192,nullptr,1,nullptr,0);
}
// Commands are accepted only through the physical USB CDC port. Never echo secrets.
void serviceUSB(bool healthy){
 static String line;
 while(Serial.available()){
  char c=Serial.read();
  if(c=='\r')continue;
  if(c!='\n'){if(line.length()<180)line+=c;else line="";continue;}
  if(line=="STOP")post(Cmd::Stop);
  else if(!controller.run&&!controller.waiting&&!otaBusy){
   if(line.startsWith("SET_OTA ")&&line.length()>=40&&line.length()<=120){
    preferences.putString("ota_auth",line.substring(8));Serial.println("OTA_PROVISIONED_REBOOT_REQUIRED");
   }else if(line.startsWith("SMC_LIMIT ")){
    int value=line.substring(10).toInt();
    if(value>0&&value<=3200&&motor.good&&motor.sample.limitCode==value){
     expectedLimit=value;preferences.putUShort("smc_limit",expectedLimit);Serial.println("SMC_LIMIT_VERIFIED");
    }else Serial.println("SMC_LIMIT_REJECTED");
   }else if(line=="ARM"&&healthy&&expectedLimit&&motor.sample.limitCode==expectedLimit){
    commissioned=true;preferences.putBool("armed",true);Serial.println("ARMED_FRESH_COMMAND_REQUIRED");
   }else if(line=="DISARM"){
    commissioned=false;preferences.putBool("armed",false);Serial.println("DISARMED");
   }else if(line=="RESET_MATTER"){
    commissioned=false;preferences.putBool("armed",false);motor.stop();Matter.decommission();
   }else if(line=="REBOOT"){motor.stop();ESP.restart();}
  }
  line="";
 }
}
void loop(){
 static uint64_t last=0,lastReport=0,lastPrint=0,boot=nowMs();
 static bool oldOpen=true,oldClose=true,first=true,wasDriving=false;
 static uint16_t oldUptime=0;
 uint64_t now=nowMs();esp_task_wdt_reset();
 if(now-last<20){delay(1);return;}last=now;
 bool bus=motor.read();auto &s=motor.sample;
 bool endpointOpen=bus&&!s.openOK(),endpointClose=bus&&!s.closeOK();
 bool endpointInDirection=controller.closing?endpointClose:endpointOpen;
 bool resetWhileActive=bus&&!first&&s.uptime<oldUptime&&oldUptime<65000&&(controller.run||controller.waiting);
 if(bus){oldUptime=s.uptime;first=false;}
 Input in;
 in.bus_ok=bus;
 in.open_ok=bus&&s.openOK();in.close_ok=bus&&s.closeOK();
 in.open_edge=oldOpen&&!in.open_ok;in.close_edge=oldClose&&!in.close_ok;
 oldOpen=in.open_ok;oldClose=in.close_ok;
 in.sensor_ok=bus&&s.valid();in.amps=s.current/1000.f;in.temp=s.temperature/10.f;
 in.driver_ok=bus&&!s.fatal(controller.run)&&!resetWhileActive&&
  !(controller.run&&(s.errors&1)&&!endpointInDirection);
 in.en=!controller.run||(s.speed!=0&&((s.speed<0)==controller.closing));
 int count=0;bool countOK=pcnt_unit_get_count(counter,&count)==ESP_OK;
 int pulses=countOK?count-previousCount:0;if(countOK)previousCount=count;
 in.encoder_ok=pulseWatch.healthy(now,controller.run,pulses,countOK);
 if(countOK)position.observePulses(pulses,controller.run,controller.closing);else position.reset();
 bool healthy=bus&&s.valid()&&!s.fatal(false)&&s.vin>=9000&&s.vin<16000&&
  expectedLimit&&s.limitCode==expectedLimit&&!(endpointOpen&&endpointClose);
 serviceUSB(healthy);
 Cmd cmd=Cmd::None;
 if(remoteStop.exchange(false)){cmd=Cmd::Stop;xQueueReset(requests);}
 else {Request r{},latest{};bool found=false;
  while(xQueueReceive(requests,&r,0)==pdTRUE){if(fresh(now,r.at)){latest=r;found=true;}}
  if(found)cmd=latest.cmd;
 }
 if(!commissioned||!expectedLimit||s.limitCode!=expectedLimit||otaBusy){
  cmd=Cmd::Stop;xQueueReset(requests);
 }
 bool wasRunning=controller.run,wasClosing=controller.closing;
 controller.step(now,in,cmd,false);
 if(controller.run)motor.drive(controller.closing,!wasDriving);
 else motor.stop();
 wasDriving=controller.run;
 if(otaBusy&&!controller.run){
  uint16_t speed=1;
  otaStopped=motor.variable(21,speed)&&int16_t(speed)==0;
 }
 position.finishSample(wasRunning,wasClosing,controller.run,in.close_edge,in.open_edge,
   in.encoder_ok&&cmd!=Cmd::Stop&&controller.fault==Fault::None);
 if(now-lastReport>=100){lastReport=now;if(matterReady)transom.report(controller.run,controller.closing);}
 if(now-lastPrint>=1000){lastPrint=now;Serial.printf("run=%d fault=%u current=%.3f SMC_board_C=%.1f pulses=%lld armed=%d ota_inhibit=%d ip=%s free_heap=%u reason=%s\n",
   controller.run,unsigned(controller.fault),in.amps,in.temp,(long long)position.count,commissioned,otaBusy.load(),WiFi.localIP().toString().c_str(),unsigned(ESP.getFreeHeap()),controller.reason);}
 // Validate an OTA boot only after the network and stock controller respond.
 // The motor remains inhibited for the existing60s boot interval.
 esp_ota_img_states_t state;
 if(esp_ota_get_state_partition(esp_ota_get_running_partition(),&state)==ESP_OK&&state==ESP_OTA_IMG_PENDING_VERIFY){
  if(now-boot>5000&&healthy&&WiFi.isConnected()&&matterReady)esp_ota_mark_app_valid_cancel_rollback();
  else if(now-boot>45000)esp_ota_mark_app_invalid_rollback_and_reboot();
 }
}
