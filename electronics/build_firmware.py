#!/usr/bin/env python3
"""Rebuild the pinned C6/Wi-Fi firmware and record exactly what was compiled."""
import argparse,pathlib,subprocess,json,hashlib,shutil,re
P=pathlib.Path(__file__).resolve().parent
cache=P.parent/'.toolchains/arduino'
lock=json.loads((P/'toolchain.lock.json').read_text())
p=argparse.ArgumentParser();p.add_argument('--cli',default=str(cache/'bin/arduino-cli'));p.add_argument('--config',default=str(cache/'arduino-cli.yaml'));a=p.parse_args()
if not pathlib.Path(a.cli).is_file()or not pathlib.Path(a.config).is_file():raise SystemExit('Run python3 electronics/setup_toolchain.py first')
out=P/'firmware/build';release=P/'firmware/release';release.mkdir(exist_ok=True)
fqbn=lock['fqbn']
cmd=[a.cli,'--config-file',a.config,'compile','--fqbn',fqbn,'--build-path',str(cache/'build-m5'),'--output-dir',str(out),str(P/'firmware/M5')]
r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(P/'firmware/build.log').write_text(r.stdout);print(r.stdout[-1600:]);assert r.returncode==0
for f in out.glob('*.bin'):shutil.copy2(f,release/f.name)
core=subprocess.check_output([a.cli,'--config-file',a.config,'core','list'],text=True);assert '3.3.12' in core
manifest={'revision':'M5.4','fqbn':fqbn,'core':'esp32:esp32 3.3.12','toolchain_lock_sha256':hashlib.sha256((P/'toolchain.lock.json').read_bytes()).hexdigest(),'transport':'Matter.selectNetwork(MATTER_NETWORK_WIFI); BLE supplies Wi-Fi credentials; Thread not selected','factory_flash_offset':'0x0','encoder_enabled_by_default':True,'pulley_pulses_per_revolution':8,'external_NTC_temperature_trip_C':None,'external_NTC_temperature_reset_C':None,'thermal_protection':'DRV8874 manufacturer hardwareTSD/nFAULT;externalNTC telemetry only','temperature_measurement':'ExternalNTC at driver package;not ambient temperature','physical_execution':'not performed','wall_controls':'Wireless;J4 service jumper;unplug AC for physical disconnect','fault_recovery':'Power-cycle;60s boot inhibit;fresh command required;never automatic restart','build_summary':r.stdout.strip().splitlines()[-2:]}
manifest['binaries']={f.name:{'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted(release.glob('*.bin'))}
manifest['sources']={str(f.relative_to(P)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted((P/'firmware/M5').glob('*')) if f.is_file()}
(P/'firmware/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
