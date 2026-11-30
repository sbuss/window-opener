# Current manual implementation

Use [Manual M2](manual-m2/README.md) with T8 and437RPM motor. Earlier motor-power DPDT wiring is superseded. M2 uses a stock current-limitedH-bridge,low-current hold-to-run toggle and two direction limits. Future automation remains unimplemented.

---

# Controller and wiring contract - Rev A (historical)

**Current attended manual build:** [Manual M1 hold-to-run wiring and buying list](manual-m1/README.md).
The user selected manual operation first, releasing to stop. M1 uses a DPDT
power switch and directional power limits, with no logic board or firmware.
It replaces the historical manual circuit below for this phase.

**Future smart system architecture:** [Rev C unified wall controls and one-conduit design](rev-c/SYSTEM_DESIGN.md).

**Superseded design direction:** [Rev B board architecture and tested control core](rev-b/BOARD_DESIGN.md). Rev A below is retained for history, not a protected build instruction. Rev B is not yet a fabricated or flashed controller.

This is a circuit and implementation specification. Device firmware has not been implemented, compiled or flashed. The Home Assistant YAML is an automation template and cannot directly operate a bare motor.

## Motor-protection gap found in supplier audit — 2026-10-14

This specification is not a complete protected controller. The selected motor drawing gives1.6A stall current; the stock Adafruit3190 DRV8871 limit is approximately2A. That setting does not stop a stalled motor. The2A fuse protects wiring, and driver thermal shutdown protects the driver, not the motor winding. Reducing the driver current setting alone would still not provide a latched stop or detect roller slip. A current/time cutoff must be implemented and tested, including startup allowance, reversal, sensor fault and reset behavior. Until then the manual circuit below does not meet the original motor-protection requirement.

Adafruit2137 terminal blocks accept26–20AWG. The FHAC fuse holder has16AWG leads; provide properly sized insulated junctions to the22AWG wiring instead of forcing those leads into the blocks.

Sources: [motor and manufacturer drawing](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm), [driver guide](https://learn.adafruit.com/adafruit-drv8871-brushed-dc-motor-driver-breakout/overview), [TI datasheet](https://www.ti.com/lit/ds/symlink/drv8871.pdf).

## Manual version (logical direction/endpoint circuit only)

Use one DRV8871 breakout. Its OUT1 and OUT2 go to the two motor leads. Swap the motor leads once during commissioning if the Open button drives closed.

12 V adapter positive -> 2 A fuse -> reachable master disconnect -> DRV8871 VM.
12 V return -> driver GND. Buck IN connects to fused, switched 12 V after that same master disconnect and to GND; its OUT is +5 V.

+5 V -> Open momentary NO button -> OPEN limit COM -> OPEN limit NC -> IN1.
+5 V -> Close momentary NO button -> CLOSE limit COM -> CLOSE limit NC -> IN2.
IN1 -> 1 kilohm resistor -> GND. IN2 -> separate 1 kilohm resistor -> GND.
All grounds common. Limit NO terminals unused and insulated.

The limit switches must be SS-01GL2 (gold, low-level contacts), not the superficially similar SS-5GL2 silver power-contact version. A broken limit wire inhibits its direction when the pull-down is installed at the driver. It is not single-fault tolerant to a shorted wire, welded switch, failed H-bridge, or mechanical flag failure.

| IN1 | IN2 | Result |
|---|---|---|
| 0 | 0 | Coast / sleep after driver delay |
| 1 | 0 | Direction A, commission as OPEN |
| 0 | 1 | Direction B, commission as CLOSE |
| 1 | 1 | Brake |

In the manual version, holding both buttons brakes away from a limit. At a limit the blocked command drops low, so the other button can drive away. Prefer one button at a time. Pause before reversing. Loss of button contact disables motion. Hold-to-run only; this circuit does not time out or detect a mid-travel jam.

Add a 100 nF ceramic across motor terminals and a 470 microfarad / 25 V electrolytic across driver VM-GND with correct polarity. Keep the driver close to the motor or shorten/twist motor leads. Verify additional bulk/suppression needs if the power cable is long. Use insulated soldered/crimped connections and terminal blocks for final wiring, not a solderless breadboard.

## Smart version (same hard limits; source changes)

Use Seeed XIAO ESP32-C3, powered from the buck's 5 V output through a 1N5819 Schottky diode (anode to buck, striped cathode to XIAO 5V) and common GND. Seeed calls for this external-input diode. Never connect 12 V to the controller. Disconnect external 5 V when using USB unless the board's current power-path documentation explicitly permits both.

Suggested assignment, to verify against the board and current ESPHome pin definitions:

| Function | XIAO marking / ESP32-C3 GPIO | Connection |
|---|---|---|
| Open command | D1 / GPIO3 | OPEN COM -> NC -> driver IN1 |
| Close command | D2 / GPIO4 | CLOSE COM -> NC -> driver IN2 |
| Open delivered signal | D3 / GPIO5 | Read IN1 after OPEN switch; no pull-up |
| Close delivered signal | D10 / GPIO10 | Read IN2 after CLOSE switch; no pull-up |
| I2C SDA | D4 / GPIO6 | INA219 and room sensor |
| I2C SCL | D5 / GPIO7 | INA219 and room sensor |
| Open button | D6 / GPIO21 | NO to GND, input pull-up |
| Close button | D7 / GPIO20 | NO to GND, input pull-up |
| Physical STOP | Master 12 V disconnect | Cuts power to both driver and buck/controller |

This assignment avoids the ESP32-C3 GPIO2/8/9 boot-strapping pins. Verify the XIAO pin labels before wiring. Pressing both control buttons together must command STOP in firmware; a Google/Home Assistant STOP command does the same. The physical master disconnect interrupts ALL 12 V power, including the controller buck, so reconnecting it causes a safe reboot with outputs low and Auto disabled. No third GPIO button is needed.

Retain the 1 kilohm pull-downs at driver inputs. Add 10 kilohm pull-downs on both command outputs before the switches so reset defaults are low. Hardware-limit functionality is independent of Wi-Fi and main control code.

INA219 VCC connects to 3.3 V logic, GND common, SDA/SCL to 3.3 V I2C. Its **current path** is fused/disconnected 12 V -> INA219 VIN+ -> VIN- -> driver VM. The buck/controller branch is before this shunt, so it does not contaminate the motor current measurement. Do not put the shunt in ground. The Adafruit board's 0.1 ohm shunt and ±3.2 A range cover the selected 1.6 A stall motor; a larger replacement motor requires a new sensor/driver/supply review. At full-speed DC control, supply current approximates motor current; this threshold design must be revised if PWM chopping is introduced.

Pin and power reference: [Seeed XIAO ESP32-C3 documentation](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/). Disable the UART logger on GPIO20/21 when using those pins as button inputs; use USB logging instead.

## State machine required in local firmware

1. Boot outputs low, Auto disabled, position unknown; clear neither a saved fault nor safety lockout automatically. Require an observed/manual homing move after power-up before Auto. A limit loop open at command start could mean an endpoint OR a broken wire; do not declare a successful homing operation without checking it.
2. Commands: OPEN, CLOSE, STOP. STOP cancels every pending start, reversal delay and queued automation. Outputs must remain zero until a new command is received.
3. Before either start, turn both outputs off and enforce 500 ms reversal dead time. Check fault, current-sensor health, and manual/Auto permission again after the delay. Do not extend an existing move's timeout when duplicate commands arrive.
4. During movement, monitor the delivered signal after the corresponding physical switch. If the command is high but delivered signal low for 30 ms, stop both outputs. Hardware already removes that direction immediately. Mark 'limit reached or loop open'; treat an implausibly early event as a fault, not a valid endpoint. The opposite switch's signal is not readable as position when its command output is low.
5. Read INA219 at least every 50 ms. Establish a normal-current envelope in both directions. A provisional bench threshold for this motor is 0.70 A sustained for 250 ms, after a startup blanking interval of at most 300 ms. This value is not field calibrated. If normal movement approaches it, re-size the motor or reduce friction instead of allowing a near-stall load. Stop and latch a fault for overload or stale/missing current samples for more than 300 ms while moving. Limit checks and STOP remain active during startup blanking.
6. Maximum trip time = 1.3 x the longest measured normal trip plus about 2 s, measured separately per direction. A placeholder such as 120 s must not be accepted as calibration. On timeout: outputs off, position unknown, persistent fault; no automatic restart. A slipping roller can draw low current, so current alone cannot detect it.
7. Faults require human inspection and an explicit reset with outputs off. Resetting a fault must not start movement, re-enable Auto or resume an old command. Hardware watchdog or an independent enable timeout is recommended for unattended service; firmware overload monitoring cannot protect against a stuck CPU or failed output transistor by itself.
8. Expose `cover.sunroom_transom`, `sensor.sunroom_temperature` in Fahrenheit, `input_boolean.transom_auto` (or device switch), and `binary_sensor.transom_fault`. Expose limits/diagnostics accurately; never claim position from elapsed time after a timeout. Google needs only the cover and room temperature.

Implement and commission the above before installing `home_assistant_automation.yaml`. ESPHome supports custom/template covers, GPIOs and INA219, but the stock time-based cover is not sufficient protection on its own. Separate DPDT limit contacts or additional independent position sensors would give unambiguous idle endpoint sensing if desired.
