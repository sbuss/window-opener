# M5 firmware and Google Home installation

## Firmware

Release binaries are in firmware/release/; source is firmware/M5/. The build is pinned to **Espressif Arduino 3.3.12**, board **Seeed XIAO ESP32-C6**, 4 MB flash, **Huge APP (3 MB, no OTA)** and **USB CDC On Boot enabled**. GPIO16/17 are PH/FAULT, so UART Serial must not take these pins; the source rejects a build with USB CDC disabled. The delivered program occupies approximately 2.70 MB flash and 139 kB static RAM. Use the exact build manifest for final sizes/hashes.

Disconnect the 12 V input and motor before USB programming. Use Arduino IDE with the above board options, or run `build_firmware.py --cli /path/to/arduino-cli --config /path/to/arduino-cli.yaml`. No Thread network keys are compiled into the program. The standard Espressif package index is https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json.

For an already installed `esptool`, flash the supplied factory merged binary at address **0x0**, chip esp32c6, with a data-capable USB cable. Alternatively upload the sketch from Arduino IDE; it handles bootloader/partition offsets. Initial firmware installation may erase prior device settings; do not erase/reflash casually after commissioning. There is no OTA partition in this low-cost 4 MB configuration. Disconnect USB before reconnecting 12 V. Do not connect motor power until COMMISSIONING.md passes.

## Manual use

After every power-up/reset, wait 60 seconds for the conservative motor cooling inhibit. Release both command buttons. A fresh local OPEN/CLOSE tap then enables local control and starts travel after a 500 ms disabled direction dwell. A tap in either direction while moving stops. A second fresh tap is needed to move again. Holding the toggle cannot repeat commands. STOP immediately opens the hardware enable path; releasing it never resumes motion. After STOP, a fresh local command is needed before network starts are accepted.

A fault requires healthy inputs, current below 0.08 A, driver temperature below 50°C and the 60 s fault cooling interval. Hold physical STOP at least one second and release it; then one local OPEN/CLOSE tap acknowledges the fault, without moving. The following fresh tap starts travel. Remote commands cannot clear faults. After 15 s accumulated running, another start requires 60 s continuous rest; a single permitted stroke may continue up to 40 s. Commands received during an inhibit are discarded, not queued for later motion.

## Matter over Thread with your Google TV Streamer

The Streamer is already a compatible Thread border router/Matter hub; no extra hub is included in the buying list. Keep it set up in the same Google Home household. Commissioning also requires a supported phone with Bluetooth and the Google Home app.

This is a private, uncertified development device. The firmware uses Espressif's test identifiers **VID 0xFFF1 / PID 0x8000**, not a commercial certified product identity. Follow Google's [Matter integration guide](https://developers.home.google.com/matter/integration/pair): create a Google Home Developer Console project, add a Matter integration with those matching test VID/PID values and the Window Covering device type, and make the commissioning Google account a project member/test account as required by the current console. Use your own Google account; these account actions are not performed or purchased by this release. Google's test-device registration can change; its live guide is authoritative.

With motor power disconnected, connect USB and view the serial monitor at 115200. The firmware prints the actual manual commissioning code after starting Matter. Use Google Home → Add device → Matter-enabled device → setup without QR code, and enter that printed code. BLE provisioning delivers the Thread credentials; do not paste Thread keys into the source. USB-only operation intentionally cannot energize the motor. Finish electrical commissioning before enabling motor power.

Name the accessory **Transom**. It exposes Window Covering Lift commands OPEN, CLOSE and STOP, with operating status. It does **not** advertise PositionAwareLift or a fabricated percentage. “Open the transom”/“Close the transom” are the intended Google Home operations. Network callbacks only post requests with a 500 ms freshness limit; the control loop owns the outputs. Offline/manual use does not wait for pairing or connectivity. Google Home pairing, voice naming and automation behavior must be verified on the built unit; compilation alone cannot demonstrate interoperability.

To factory-reset Matter, disconnect motor power, connect USB, hold physical STOP, and send capital `R` in the serial monitor. The command is ignored unless STOP is pressed and motor enable is off. Recommission afterward. Factory reset never bypasses the next 60 s cooling inhibit.

## Optional pulley encoder

The carrier and firmware provide **actual-pulley quadrature counting**, not a wall control knob. J6 supports 5 V A/B push-pull or NPN open-collector outputs, ≤25 mA sensor supply and ≤5,000 A/B cycles/s. Direct C6 hardware pulse counters count both channels; a two-channel Schmitt buffer and RC filters protect GPIO18/19. Set ENCODER_INSTALLED=true only after installing an independent encoder on the existing pulley. Verify ENCODER_SIGN with the motor disconnected: opening must increment.

The released build leaves the optional encoder disabled; it needs no encoder to perform endpoint open/close/stop. Once enabled, the serial diagnostics show count and a calibrated actuator-travel percentage. Closing endpoint zeroes the count; a subsequent complete opening establishes the span. Power loss invalidates count/position; home to the closed endpoint again. This is not guaranteed sash-angle linearity and is not advertised as Google Home percentage control. Endpoint switches remain required. This revision does not claim that a stock hollow-shaft encoder fits the existing pulley hub; that mechanical adapter and the extra four field wires are outside the unchanged T9 mechanical release. See ENCODER.md for the priced electrical candidate and fit constraint before buying one.
