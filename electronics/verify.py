#!/usr/bin/env python3
"""Active M6 stock-module release checks;no physical execution is claimed."""
from pathlib import Path
import sys,subprocess,json,hashlib,struct,tempfile
R=Path(__file__).resolve().parent;ROOT=R.parent
sys.path.insert(0,str(R));from stock.ota_image import verify_image
checks={}
def check(n,v):
 checks[n]=bool(v)
 if not v:raise AssertionError(n)
for name in('controller','smc'):
 target=Path(tempfile.gettempdir())/('transom-'+name+'-tests')
 subprocess.run(['c++','-std=c++17',str(R/'tests'/f'{name}_test.cpp'),'-o',str(target)],check=True)
 subprocess.run([str(target)],check=True)
subprocess.run([sys.executable,'-m','unittest','discover','-s',str(R/'stock'),'-p','test_*.py'],check=True)
m=json.loads((R/'firmware/manifest.json').read_text())
check('M6_active',m['revision']=='M6.0' and 'feather_esp32s3_nopsram' in m['fqbn'])
for name,details in m['binaries'].items():
 p=R/'firmware/release'/name
 check('binary_'+name,p.stat().st_size==details['bytes']and hashlib.sha256(p.read_bytes()).hexdigest()==details['sha256'])
for name,digest in m['sources'].items():check('source_'+name,hashlib.sha256((R/name).read_bytes()).hexdigest()==digest)
check('locked_toolchain',hashlib.sha256((R/'toolchain.lock.json').read_bytes()).hexdigest()==m['toolchain_lock_sha256'])
raw=verify_image(R/'firmware/release/M6.ino.signed.bin',R/'firmware/M6/ota_public_key.h')
check('RSA_signature_matches_embedded_key',raw==(R/'firmware/release/M6.ino.bin').read_bytes())
# Reject changed firmware,changed signature and missing/truncated files.
with tempfile.TemporaryDirectory()as tmp:
 for label,index in [('firmware',256),('signature',len(raw)+10),('padding',-1)]:
  data=bytearray((R/'firmware/release/M6.ino.signed.bin').read_bytes());data[index]^=1
  p=Path(tmp)/(label+'.bin');p.write_bytes(data)
  try:verify_image(p,R/'firmware/M6/ota_public_key.h')
  except Exception:check('reject_corrupt_'+label,True)
  else:check('reject_corrupt_'+label,False)
part=(R/'firmware/release/M6.ino.partitions.bin').read_bytes();entries=[]
for at in range(0,len(part),32):
 magic,kind,sub,offset,size,label,flags=struct.unpack_from('<HBBII16sI',part,at)
 if magic!=0x50AA:break
 entries.append(dict(kind=kind,subtype=sub,offset=offset,size=size,label=label.split(b'\0')[0].decode()))
apps=[q for q in entries if q['kind']==0]
check('two_OTA_slots',len(apps)==2 and [q['subtype']for q in apps]==[0x10,0x11])
check('each_slot_has_growth_room',all(q['size']==3866624 and q['size']-len(raw)>1800000 for q in apps))
check('8MB_partition_bounds',max(q['offset']+q['size']for q in entries)==8388608)
check('nonoverlapping_partitions',all(a['offset']+a['size']<=b['offset']for a,b in zip(entries,entries[1:])))
merged=(R/'firmware/release/M6.ino.merged.bin').read_bytes()
check('factory_image8MB',len(merged)==8388608)
check('factory_image_app_offset',merged[apps[0]['offset']:apps[0]['offset']+len(raw)]==raw)
ota=next(q for q in entries if q['kind']==1 and q['subtype']==0)
initializer=(ROOT/'.toolchains/arduino/data/packages/esp32/hardware/esp32/3.3.12/tools/partitions/boot_app0.bin').read_bytes()
check('factory_image_OTA_initializer_offset',merged[ota['offset']:ota['offset']+len(initializer)]==initializer)
check('factory_image_bootloader',merged[:(R/'firmware/release/M6.ino.bootloader.bin').stat().st_size]==(R/'firmware/release/M6.ino.bootloader.bin').read_bytes())
check('factory_image_partition_table',merged[0x8000:0x8000+len(part)]==part)
sdk=ROOT/'.toolchains/arduino/data/packages/esp32/tools/esp32s3-libs/3.3.12/qio_qspi/include/sdkconfig.h'
check('vendor_bootloader_rollback_enabled','#define CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 1' in sdk.read_text())
check('documented_Google_development_identity','#define CONFIG_DEVICE_VENDOR_ID 0xFFF1' in sdk.read_text() and '#define CONFIG_DEVICE_PRODUCT_ID 0x8000' in sdk.read_text())
text=(R/'firmware/M6/M6.ino').read_text()
for key,fragment in {
 'WiFi_Matter':'Matter.selectNetwork(MATTER_NETWORK_WIFI)',
 'USB_CDC_guard':'#if !ARDUINO_USB_CDC_ON_BOOT',
 'signature_enforced':'ArduinoOTA.setSignature(&signature)',
 'no_OTA_without_provisioned_password':'if(auth.length()<32)',
 'update_requires_motor_stop_ack':'if(!otaStopped)ESP.restart()',
 'updates_only_application':'ArduinoOTA.getCommand()!=U_FLASH',
 'no_Matter_mDNS_reset':'ArduinoOTA.setMdnsEnabled(false)',
 'failed_update_remains_inhibited':'OTA failed; motion remains inhibited until reboot',
 'rollback_health_check':'esp_ota_mark_app_valid_cancel_rollback()',
 'rollback_failed_boot':'esp_ota_mark_app_invalid_rollback_and_reboot()',
 'fresh_command_stop_priority':'remoteStop.exchange(false)',
 'not_commissioned_stays_stopped':'if(!commissioned||!expectedLimit||s.limitCode!=expectedLimit||otaBusy)',
 'only_fresh_start_clears_SMC_safe_start':'if(starting)one(0x83)',
 'hardware_pulse_counter':'pcnt_new_unit',
}.items():check(key,fragment in text)
check('signing_compiled','-DUPDATE_SIGN' in(R/'firmware/M6/build_opt.h').read_text())
check('no_old_reference_or_NTC_path','analogReadMilliVolts'not in text and 'readExpander'not in text)
check('matching_board_GPIOs','HALL_PIN=9,SMC_RX=38,SMC_TX=39' in text)
check('no_embedded_network_passwords','const char *ssid'not in text and 'WiFi.begin('not in text)
report=dict(revision='M6.0',passed=all(checks.values()),checks=checks,partitions=entries,app_bytes=len(raw),OTA_growth_bytes=apps[0]['size']-len(raw),physical_validation=False,hardware_execution='Not performed',scope='Host controller/protocol/configuration tests,actual compiled partitions/image/source hashes and RSA signature rejection checks;physical UART/USB/hot/Matter/OTA/rollback remain commissioning tests.')
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print('M6_RELEASE',len(checks),'checks passed')
