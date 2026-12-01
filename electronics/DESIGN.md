# Stock-module controller

Four purchased boards replace the custom carrier: an Adafruit 5885 ESP32-S3 Feather, Adafruit 2926 assembled terminal carrier, Pololu 1364 SMC G2 24v12 and Pololu 2858 fixed 5V regulator. Only ordinary header and pigtail soldering is needed.

The SMC handles independent normally closed directional limits, hardware current limiting, temperature protection, current reporting and a 250ms communication timeout. The Feather handles Matter over Wi-Fi, eight-pulse-per-revolution pulley monitoring, motion/fault logic and signed OTA updates. The regulator supplies the Feather; the SMC’s 150mA auxiliary output is unused.

One rear flexible loom carries local power and sensor wires. The factory 12V adapter stays outside the housing. The Google TV Streamer commissions the Matter device over the home network; Pico integration can later use Lutron and Home Assistant.

Firmware starts stopped, discards movement commands during its 60s boot inhibit and latches faults until corrected and power-cycled. Endpoint switches act independently of the Feather. Unplugging the accessible wall adapter removes motor power. The Hall pickup’s position estimate remains diagnostic because it infers direction from commands.

[Wiring](WIRING_OPTIONS.md) · [Installation](INSTALL.md) · [OTA](OTA.md) · [Temperature guidance](THERMAL_GUIDANCE.md) · [Commissioning](COMMISSIONING.md)
