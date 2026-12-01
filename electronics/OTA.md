# Wi-Fi firmware updates

M6 uses an8MB Adafruit ESP32-S3 Feather with two3.87MB application slots. The first installation is by USB;after commissioning,updates go over the local Wi-Fi network. No JTAG cable is needed.

The OTA listener requires a unique password provisioned over physicalUSB. It also verifies anRSA-2048/SHA256 signature against the public key compiled into the app. The private signing key and password are stored at`~/.config/window-opener/ota/`,outside Git. Back up that directory securely. Losing the key requires USB service to install a new verification key.

After editing firmware:

```sh
python3 electronics/build_firmware.py
.toolchains/controller-python/bin/python electronics/verify.py
.toolchains/controller-python/bin/python electronics/update_ota.py --host OPENER_IP_ADDRESS
```

Use the IP printed by the USB console or shown in the router;reserve it in DHCP for convenience. The opener also advertises a`Transom OTA`Arduino network service without replacing Matter's mDNS responder. The upload tool uses the pinned Espressif client and reads the password from the local credentials file,not a shell argument. It validates the signed image before sending. Use the signed application image,not the8MB merged USB image.

At update start,the control loop stops the motor and confirms zero commanded speed. If that confirmation fails,the device resets without starting the flash operation;the separate SMC command timeout also stops drive. Motion stays inhibited after any failed update until reboot. Successful updates reboot stopped and require a fresh command after boot inhibit. The app cannot be updated as a filesystem image through this endpoint.

The inactive slot is written first. The vendor bootloader supports rollback:the new app marks itself valid only after the stock controller,configuration,Wi-Fi and Matter initialization pass its startup checks. A failed pending boot rolls back. This is compiled and host-checked behavior;test a real successful update,a rejected image,interrupted transfer and rollback on the bench before mounting overhead.

OTA authentication/signatures protect access and authenticity;they do not make the transfer an encrypted transport. Keep the listener on the home network. USB BOOT/RESET recovery remains available if both applications or provisioning need repair. For USB service,follow the5V-disconnect procedure in[installation](INSTALL.md).
