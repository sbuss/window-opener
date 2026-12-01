#!/usr/bin/env python3
"""Rebuild the pinned S3/Wi-Fi firmware and record exactly what was compiled."""
import argparse,pathlib,subprocess,json,hashlib,shutil,re,struct
P=pathlib.Path(__file__).resolve().parent
cache=P.parent/'.toolchains/arduino'
lock=json.loads((P/'toolchain.lock.json').read_text())
p=argparse.ArgumentParser();p.add_argument('--cli',default=str(cache/'bin/arduino-cli'));p.add_argument('--config',default=str(cache/'arduino-cli.yaml'));a=p.parse_args()
if not pathlib.Path(a.cli).is_file()or not pathlib.Path(a.config).is_file():raise SystemExit('Run python3 electronics/setup_toolchain.py first')
out=P/'firmware/build/M6';release=P/'firmware/release';release.mkdir(exist_ok=True)
fqbn=lock['fqbn']
cmd=[a.cli,'--config-file',a.config,'compile','--fqbn',fqbn,'--build-path',str(cache/'build-m6'),'--output-dir',str(out),'--build-property','upload.maximum_size=3866624',str(P/'firmware/M6')]
r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(P/'firmware/build.log').write_text(r.stdout);print(r.stdout[-1600:]);assert r.returncode==0
for f in out.glob('*.bin'):shutil.copy2(f,release/f.name)
# Arduino's stock merge/upload recipe hardcodes the application at0x10000.
# Our enlarged NVS and dual-OTA table place app0 at0x30000 and otadata at0x20000.
# Merge with the actual compiled table,including the matching OTA initializer.
table=(release/'M6.ino.partitions.bin').read_bytes();parts=[]
for at in range(0,len(table),32):
 magic,kind,sub,offset,size,label,flags=struct.unpack_from('<HBBII16sI',table,at)
 if magic!=0x50AA:break
 parts.append((kind,sub,offset,size))
app0=next(p for p in parts if p[:2]==(0,0x10))
otadata=next(p for p in parts if p[:2]==(1,0))
subprocess.run([cache/'data/packages/esp32/tools/esptool_py/5.3.1/esptool',
 '--chip','esp32s3','merge-bin','-o',release/'M6.ino.merged.bin',
 '--pad-to-size','8MB','--flash-mode','keep','--flash-freq','keep','--flash-size','keep',
 '0x0',release/'M6.ino.bootloader.bin','0x8000',release/'M6.ino.partitions.bin',
 hex(otadata[2]),cache/'data/packages/esp32/hardware/esp32/3.3.12/tools/partitions/boot_app0.bin',
 hex(app0[2]),release/'M6.ino.bin'],check=True)
# Signed OTA release;the private key is persistent local state outside Git.
key=pathlib.Path.home()/'.config/window-opener/ota/signing-private.pem'
if not key.is_file():raise SystemExit('Missing local OTA key;see electronics/OTA.md before creating a replacement')
subprocess.run([__import__('sys').executable,P.parent/'.toolchains/arduino/data/packages/esp32/hardware/esp32/3.3.12/tools/bin_signing.py','--bin',release/'M6.ino.bin','--key',key,'--out',release/'M6.ino.signed.bin'],check=True)
core=subprocess.check_output([a.cli,'--config-file',a.config,'core','list'],text=True);assert '3.3.12' in core
manifest={'revision':'M6.0','fqbn':fqbn,'core':'esp32:esp32 3.3.12','toolchain_lock_sha256':hashlib.sha256((P/'toolchain.lock.json').read_bytes()).hexdigest(),'transport':'Matter.selectNetwork(MATTER_NETWORK_WIFI); BLE supplies Wi-Fi credentials; Thread not selected','factory_flash_offset':'0x0','flash_size_bytes':8388608,'ota':{'slots':2,'slot_bytes':3866624,'RSA2048_SHA256_signed':True,'password_required':True,'rollback_enabled':True,'physical_update_test':'not performed'},'encoder_enabled_by_default':True,'pulley_pulses_per_revolution':8,'external_NTC_temperature_trip_C':None,'external_NTC_temperature_reset_C':None,'thermal_protection':'SMC G2 factory temperature protection retained; no added numeric temperature trip','temperature_measurement':'SMC on-board sensor, reported by its digital protocol','physical_execution':'not performed','wall_controls':'Wireless;unplug AC for physical disconnect','fault_recovery':'Power-cycle;60s boot inhibit;fresh command required;never automatic restart','build_summary':r.stdout.strip().splitlines()[-2:]}
manifest['binaries']={f.name:{'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted(release.glob('M6*.bin'))}
manifest['sources']={str(f.relative_to(P)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted((P/'firmware/M6').glob('*')) if f.is_file()}
(P/'firmware/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
