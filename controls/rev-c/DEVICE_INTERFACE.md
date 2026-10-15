# Device interface for the ESPHome I/O adapter

The Rev B C++ motor core is the sole authority for motor outputs. The command policy and Home Assistant package do not bypass it. An adapter implementing this contract is required before the YAML can actuate hardware. No embedded adapter or flashed firmware is claimed here.

Expose these exact entities (rename during pairing if ESPHome prefixes the device name):

| Entity | Contract |
|---|---|
| cover.sunroom_transom | Window cover, named Transom. Normal OPEN/CLOSE calls are manual requests to core.request(...,manual=true), disable Auto and notify HA via the Auto switch. STOP calls core.stop(), cancels pending actions and disables Auto. No set_position support. |
| switch.transom_automatic | Device-owned authoritative permission. Starts off at boot/fault/manual command. Turning on calls core.enable_auto() only after commissioning, fresh sensors, permit, local arm and known endpoint; report actual success, never optimistic on. Turning off stops movement. |
| binary_sensor.transom_fault | On for a latched fault or missing commissioned parameters; unknown/unavailable is not off. |
| binary_sensor.transom_ready | True only when local core is armed, healthy, commissioned, no fault, endpoint position known and idle. False during travel. |
| button.transom_auto_open | Calls core.request(open,...,manual=false). Internal HA control only; do not expose to Google. Requires automatic switch and local safeguards. It must NOT call the normal manual cover method. |
| button.transom_auto_close | Same for close. No queued/retained command. |
| sensor.sunroom_temperature | SHT41 room-air Fahrenheit reading, actual completed sensor sample, refresh at least once/minute; not a cached heartbeat. |
| sensor.transom_motor_temperature | Actual motor-case sensor, separate from room. |
| sensor.transom_board_temperature | Actual controller protection sensor. |

The SHT41 uses local I2C at the shaded wall box. The motor DS18B20 uses the existing DS2482 1-Wire bridge; retain fixed ROM-role binding, CRC and <=1000ms protection freshness. Do not report a cached conversion as new.

Poll MCP23008 via bounded I2C reads and pass a coherent set of NC/NO inputs to the motor core. Require fresh successful expander reads; a cached GPIO state is not evidence that the contact is still closed. GPA6 is STOP,GPA7 remains reserved with a defined pull resistor. The hardware NC gate still acts without I2C or firmware. Firmware never generates the watchdog heartbeat independently of a complete healthy iteration.

Any wall or normal cover command clears the device Auto permission and reports off; HA's next periodic evaluation cannot re-enable it. A retained helper does not arm the device. Expose ARM only as a guarded local physical action, never a Google command. A stuck input is not a fresh local acknowledgement. Run the existing core at <=50ms, preserve the 500ms reversal delay and no-timeout-renewal behavior. Commissioned travel/current/thermal limits remain mandatory and default invalid.

ESPHome external components are the supported implementation route for this adapter; the old removed custom_component API is not an implementation plan. Native API cover commands are local; network/API restart must not replay old movement. During OTA, shutdown and reset both motor commands low and clear/disarm permit. Test on the bench with the motor detached from the window before enabling any automation.
