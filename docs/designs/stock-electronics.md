# Stock-module electronics

Replace the M5 custom PCB with an Adafruit ESP32-S3 Feather 8MB/w.FL (5885), Pololu SMC G2 24v12 with connectors (1364), and Pololu D24V22F5 regulator (2858). No PCB fabrication or surface-mount assembly is required. The Feather mounts directly to the housing with twoM2 screws at its USB end and two support pads at the RF end. Six soldered leads have separate floor-loom restraint. A small locking5V service plug permits USB recovery without desoldering. See[direct wiring](direct-feather-wiring.md).

The motor controller independently enforces normally closed OPEN/CLOSE limits, hardware current chopping at approximately 4A, command timeout and its manufacturer's temperature protection. The Feather supplies Matter over Wi-Fi, signed/authenticated OTA, pulley pulse monitoring and latched faults. The existing motor, one compression spring, eight magnets, Hall board, two limit switches, external 12V supply and single cable entry remain. Feed the Hall board from 3.3V, per Waveshare's documented Pico connection.

Keep the current 98 x 158 x 75.85mm shell envelope if digital fit allows. Replace the custom-PCB bosses with mounts matched to published stock-board drawings. No printed lid loads, new external cable entries or abandoned wall-control circuits. Keep the previous KiCad design as superseded reference; do not order its Gerbers.

Two OTA app slots in 8MB; USB recovery remains available. Generate signing keys locally outside Git and provision an OTA password over USB. Motor remains inhibited through update, errors and reboot until a fresh command. Preserve documented component protection; invent no temperature threshold. Physical hot, RF, endpoint and loaded tests remain commissioning work.

Sources: [Pololu controller](https://www.pololu.com/product/1364), [protocol](https://www.pololu.com/docs/0J77), [Feather](https://www.adafruit.com/product/5885), [terminal carrier](https://www.adafruit.com/product/2926), [regulator](https://www.pololu.com/product/2858), [Hall wiring](https://www.waveshare.com/wiki/Hall_Sensor).
