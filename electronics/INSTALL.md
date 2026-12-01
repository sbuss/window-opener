# First setup

Do this on the bench before installing the opener overhead. The factory-enclosed12V adapter remains external. All motor wiring is low voltage.

1. Install the persistent tools:

   ```sh
   python3 electronics/setup_toolchain.py
   python3 electronics/setup_stock_tools.py
   ```

2. With motor12V disconnected, connect the Pololu1364 by its Micro-USB socket. Run the preview, then apply/read back the configuration:

   ```sh
   .toolchains/controller-python/bin/python electronics/stock/smc_config.py
   .toolchains/controller-python/bin/python electronics/stock/smc_config.py --apply
   ```

   Its settings backup and receipt stay in `~/.config/window-opener/`. Factory temperature settings are retained and recorded;the4A hardware limit is calculated from that particular board's calibration. The tool uses the manufacturer's published USB protocol and works on macOS with libusb;Homebrew supplies libusb if it is absent. No Windows GUI is required for configuration.

3. **Before any computer USB connection, disconnect the regulator’s 5V lead from the FeatherWing USB terminal and insulate it.** Leave 12V unplugged for this flash. Flash the Feather over USB using the8MB factory image in [the release folder](firmware/release/). Use the pinned esptool supplied by the build toolchain;the merged image starts at address`0x0`. Hold BOOT, press/release RESET, then release BOOT if the USB bootloader port is needed. See [the build instructions](BUILDING.md).

4. **Disconnect the regulator's5V lead from the FeatherWingUSB terminal before connecting computer USB.** Insulate that loose lead. For motor-disabled provisioning, power both boards with their own USB cables and leave12V unplugged. For powered bench commissioning, the Feather uses computerUSB and the SMC uses12V;the regulator5V lead stays disconnected. The isolation diode prevents computer power feeding the regulator,but it does not isolate a computer from external power applied to the Feather'sUSB pin.

5. Provision the local OTA password and verified SMC current-limit code:

   ```sh
   .toolchains/controller-python/bin/python electronics/provision.py --port /dev/cu.YOUR_FEATHER
   ```

   This prints no secret. It does not arm motion. Reboot/power-cycle after provisioning. Keep the local signing key/password backed up securely outside Git;see[OTA](OTA.md).

6. Complete[commissioning](COMMISSIONING.md). To arm after the motor-disabled electrical checks,rerun the provisioning command with`--arm`,with12V on the SMC and the regulator5V lead still disconnected from the USB-powered Feather. This saves readiness but does not command movement. Power-cycle to clear any earlier disconnected-board fault. After bench tests,unplug computerUSB and12V,reconnect the regulator5V terminal,and use normal wall power.

7. The USB console prints a private Matter pairing code. In Google Home,add a Matter device and enter that code;the Google TV Streamer household can commission this Wi-Fi device. BLE provides Wi-Fi credentials;no Wi-Fi password is compiled into firmware. Use a2.4GHz network with good signal. TestOPEN,CLOSE andSTOP while watching the mechanism.

Every reboot starts stopped and observes the existing60s boot inhibit. Reconnection,network restoration and fault recovery do not replay a movement command. The[existing Pico](PICO_CONTROL.md)can later be mapped through the Lutron hub and Home Assistant.

## Google Home development setup

This is an uncertified private development device. The pinned firmware uses Espressif’s test identity **VID 0xFFF1 / PID 0x8000**, verified in the S3 SDK configuration. Before pairing, create a project and Matter integration in the [Google Home Developer Console](https://console.home.google.com/) with those exact IDs and the Window Covering device type. The commissioning Google account must be a project member or an authorized field-trial user. Follow Google’s current [pairing restrictions](https://developers.home.google.com/matter/integration/pair#pairing_restrictions); these account actions have not been performed by this release.

Keep the Google TV Streamer in the same Google Home household. The phone needs Google Home and Bluetooth for setup. The opener uses the 2.4GHz Wi-Fi access point, not a direct Thread radio link to the Streamer. Hub and opener must communicate over the LAN, including IPv6/multicast; an isolated guest network can prevent pairing or control.

Use the actual manual pairing code printed on the USB console. Name the device **Transom** and test “Open the transom,” CLOSE and STOP. It exposes lift commands and operational status, not an unverified percentage position. Test the real household before installing overhead.

For a Matter factory reset, leave motor power disconnected, follow the USB 5V-disconnect procedure, and send `RESET_MATTER` in the physical USB console while stopped. This disarms the opener. Recommission and deliberately re-arm only after the bench checks; reset never bypasses the boot inhibit.
