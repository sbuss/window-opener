#!/usr/bin/env python3
"""Provision the Feather over physical USB;secrets remain outside Git."""
import argparse,json,time
from pathlib import Path
import serial
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--arm',action='store_true',help='Use only after the commissioning checklist');p.add_argument('--credentials',type=Path,default=Path.home()/'.config/window-opener/ota/credentials.json');p.add_argument('--smc-receipt',type=Path,default=Path.home()/'.config/window-opener/smc-receipt.json');a=p.parse_args()
credentials=json.loads(a.credentials.read_text());receipt=json.loads(a.smc_receipt.read_text())
assert receipt['readback_verified']and receipt['model']=='1364'
secret=credentials['ota_password'];assert 32<=len(secret)<=112 and '\n'not in secret and '\r'not in secret
with serial.Serial(a.port,115200,timeout=.2)as s:
 time.sleep(2);s.reset_input_buffer()
 def send(command,expected):
  s.write((command+'\n').encode());s.flush();until=time.monotonic()+10
  while time.monotonic()<until:
   line=s.readline().decode(errors='replace').strip()
   if line==expected:return
  raise SystemExit('No provisioning acknowledgement;leave motor disabled and check USB/SMC configuration')
 s.write(b'STOP\n')
 send('SET_OTA '+secret,'OTA_PROVISIONED_REBOOT_REQUIRED')
 send('SMC_LIMIT '+str(receipt['current_limit_code']),'SMC_LIMIT_VERIFIED')
 if a.arm:send('ARM','ARMED_FRESH_COMMAND_REQUIRED')
 s.write(b'REBOOT\n');s.flush()
print('Provisioned without printing credentials. Reboot starts stopped;motion requires commissioning and a fresh command.')
