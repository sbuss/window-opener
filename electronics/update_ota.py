#!/usr/bin/env python3
"""Upload the signed application using the pinned Espressif OTA client."""
import argparse,importlib.util,json,socket
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--host',required=True,help='Opener IP address or its discovered Matter hostname');p.add_argument('--image',type=Path);p.add_argument('--credentials',type=Path,default=Path.home()/'.config/window-opener/ota/credentials.json');a=p.parse_args()
root=Path(__file__).resolve().parents[1];image=a.image or root/'electronics/firmware/release/M6.ino.signed.bin'
from stock.ota_image import verify_image
verify_image(image,root/'electronics/firmware/M6/ota_public_key.h')
auth=json.loads(a.credentials.read_text())['ota_password']
script=root/'.toolchains/arduino/data/packages/esp32/hardware/esp32/3.3.12/tools/espota.py'
spec=importlib.util.spec_from_file_location('pinned_espota',script);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
# Keep the password out of shell arguments and normal logs. The application
# additionally verifies its embedded RSA public key before accepting the image.
raise SystemExit(module.main(['-i',socket.gethostbyname(a.host),'-f',str(image),'-a',auth]))
