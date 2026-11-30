# Firmware and Google Home installation

## Firmware

The controller now mounts inside the opener. Use [the current wiring guide](WIRING_OPTIONS.md) for the plug-in adapter, local motor/sensor connections and five-wire wall station. USB service requires the lid removed and12V unplugged.

Release binaries are in firmware/release/; source is firmware/M5/. The build is pinned to **Espressif Arduino 3.3.12**, board **Seeed XIAO ESP32-C6**, 4 MB flash, **Huge APP (3 MB, no OTA)** and **USB CDC On Boot enabled**. GPIO16/17 are PH/FAULT, so UART Serial must not take these pins; the source rejects a build with USB CDC disabled. The delivered program occupies approximately 2.70 MB flash and 139 kB static RAM. Use the exact build manifest for final sizes/hashes.

Disconnect the 12 V input and motor before USB programming. Use Arduino IDE with the above board options, or run `build_firmware.py --cli /path/to/arduino-cli --config /path/to/arduino-cli.yaml`. No Wi-Fi credentials are compiled into the program. The standard Espressif package index is https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json.

For an already installed `esptool`, flash the supplied factory merged binary at address **0x0**, chip esp32c6, with a data-capable USB cable. Alternatively upload the sketch from Arduino IDE; it handles bootloader/partition offsets. Initial firmware installation may erase prior device settings; do not erase/reflash casually after commissioning. There is no OTA partition in this low-cost 4 MB configuration. Disconnect USB before reconnecting 12 V. Do not connect motor power until COMMISSIONING.md passes.

## Manual use

After every power-up/reset, wait 60 seconds for the conservative motor cooling inhibit. Release both command buttons. A fresh local OPEN/CLOSE tap then enables local control and starts travel after a 500 ms disabled direction dwell. A tap in either direction while moving stops. A second fresh tap is needed to move again. Holding the toggle cannot repeat commands. STOP immediately opens the hardware enable path; releasing it never resumes motion. After STOP, a fresh local command is needed before network starts are accepted.

A fault requires healthy inputs, current below 0.25 A, driver fault input healthy and the existing60s fault cooldown interval. Hold physical STOP at least one second and release it; then one local OPEN/CLOSE tap acknowledges the fault, without moving. The following fresh tap starts travel. Remote commands cannot clear faults. After 15 s accumulated running, another start requires 60 s continuous rest; a single permitted stroke may continue up to 40 s. Commands received during an inhibit are discarded, not queued for later motion.

## Matter over Wi-Fi with your Google TV Streamer

The Streamer acts as the Google Home Matter hub. This build uses your2.4GHzWi-Fi access point for radio coverage;it does not need to reach the Streamer directly over Thread. Keep the Wi-Fi LAN/IPv6/multicast reachable between hub and controller;an isolated guest network can prevent commissioning/control. No extra hub is included. Keep it set up in the same Google Home household. Commissioning also requires a supported phone with Bluetooth and the Google Home app.

This is a private, uncertified development device. The firmware uses Espressif's test identifiers **VID 0xFFF1 / PID 0x8000**, not a commercial certified product identity. Follow Google's [Matter integration guide](https://developers.home.google.com/matter/integration/pair): create a Google Home Developer Console project, add a Matter integration with those matching test VID/PID values and the Window Covering device type, and make the commissioning Google account a project member/test account as required by the current console. Use your own Google account; these account actions are not performed or purchased by this release. Google's test-device registration can change; its live guide is authoritative.

With motor power disconnected, connect USB and view the serial monitor at 115200. The firmware prints the actual manual commissioning code after starting Matter. Use Google Home → Add device → Matter-enabled device → setup without QR code, and enter that printed code. BLE provisioning from the Google Home phone supplies the Wi-Fi credentials. Matter explicitly selects MATTER_NETWORK_WIFI;there is no hardcoded SSID/password or separate WiFi.begin loop. The Streamer may be far away if both it and this controller can communicate over the home LAN. USB-only operation intentionally cannot energize the motor. Finish electrical commissioning before enabling motor power.

Name the accessory **Transom**. It exposes Window Covering Lift commands OPEN, CLOSE and STOP, with operating status. It does **not** advertise PositionAwareLift or a fabricated percentage. “Open the transom”/“Close the transom” are the intended Google Home operations. Network callbacks only post requests with a 500 ms freshness limit; the control loop owns the outputs. Offline/manual use does not wait for pairing or connectivity. Google Home pairing, voice naming and automation behavior must be verified on the built unit; compilation alone cannot demonstrate interoperability.

To factory-reset Matter, disconnect motor power, connect USB, hold physical STOP, and send capital `R` in the serial monitor. The command is ignored unless STOP is pressed and motor enable is off. Recommission afterward. Factory reset never bypasses the next 60 s cooling inhibit.

## Included pulley pickup

Install the single-channelHall pickup per [ENCODER.md](ENCODER.md). It is enabled in the suppliedbinary. J6pin1=5V,2=GND,3=HallOUT,4unused. It counts eight fallingedges per pulleyrevolution;direction is inferred only during RUN. No pulse for2swhileRUN produces a latched encoderfault. Endpoint,current,STOP and runtimeprotections remain.

Home closed then open completely without an intermediate stop for a coarse diagnostic span. Nonendpointstop,fault,observedidlepulse orresetinvalidates calibration. Rehome after manualropeuse;subrevolutionmanualmotionmay be undetected. No intermediate Matter percentage is advertised. Do not disable this protection for normal use;motor-disabled benchwork may deliberately rebuild with ENCODER_INSTALLED=false.

M5.3:externalNTC is diagnostic only;there is no numeric software temperature cutoff or temperature-based reset condition. Driver hardwareTSD/nFAULT still stops and latches the controller. It never restarts automatically after cooling. PhysicalSTOP/local acknowledgement and a fresh command remain. SeeTHERMAL_GUIDANCE.md.
