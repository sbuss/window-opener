#!/usr/bin/env python3
"""Rebuild the pinned C6/Wi-Fi firmware and record exactly what was compiled."""
import argparse,pathlib,subprocess,json,hashlib,shutil,re
P=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--cli',default='/tmp/arduino-cli');p.add_argument('--config',default='/tmp/transom-arduino-data/arduino-cli.yaml');a=p.parse_args()
out=P/'firmware/build';release=P/'firmware/release';release.mkdir(exist_ok=True)
fqbn='esp32:esp32:XIAO_ESP32C6:CDCOnBoot=cdc,PartitionScheme=huge_app'
cmd=[a.cli,'--config-file',a.config,'compile','--fqbn',fqbn,'--build-path','/tmp/m5-build','--output-dir',str(out),str(P/'firmware/M5')]
r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(P/'firmware/build.log').write_text(r.stdout);print(r.stdout[-1600:]);assert r.returncode==0
for f in out.glob('*.bin'):shutil.copy2(f,release/f.name)
core=subprocess.check_output([a.cli,'--config-file',a.config,'core','list'],text=True);assert '3.3.12' in core
manifest={'revision':'M5.2','fqbn':fqbn,'core':'esp32:esp32 3.3.12','transport':'Matter.selectNetwork(MATTER_NETWORK_WIFI); BLE supplies Wi-Fi credentials; Thread not selected','factory_flash_offset':'0x0','encoder_enabled_by_default':True,'pulley_pulses_per_revolution':8,'physical_execution':'not performed','build_summary':r.stdout.strip().splitlines()[-2:]}
manifest['binaries']={f.name:{'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted(release.glob('*.bin'))}
manifest['sources']={str(f.relative_to(P)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted((P/'firmware/M5').glob('*')) if f.is_file()}
(P/'firmware/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
