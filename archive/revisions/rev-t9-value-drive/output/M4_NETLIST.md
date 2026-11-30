# M4.1 pin-by-pin wiring

Names below are separate electrical nets. A Perma-Proto contains connected copper strips: check/cut strips so differently named nets remain isolated. All grounds are common. Insulate unused terminals. Use the wiring diagram as an overview; this list defines connections.

## Power

|From|To|
|---|---|
|721A center terminal|5 A fuse holder input|
|Fuse output VIN_FUSED|DRV8874 VIN; L7805CV pin1 IN; bulk capacitor positive; one TVS end|
|721A sleeve GND|DRV GND; L7805CV pin2 GND/tab; QT Py GND; HCT pin7; capacitor negatives; other TVS end|
|L7805CV pin3 OUT = +5V|DRV SLEEP; switch COM; HCT pin14; D3 anode|
|D3 1N5817 banded cathode|QT Py 5V only|
|QT Py 3V pin|R14 FAULT pullup; R15 NTC divider top|
|DRV OUT1 / OUT2|Two 16 AWG motor conductors A/B; motor 100 nF across its terminals|

330 nF between U1 IN and GND, 100 nF between U1 OUT and GND. Another 100 nF directly between HCT pins14/7. Bulk 470 µF/35 V and bidirectional 1.5KE18CA across VIN_FUSED/GND within 20 mm of DRV. Do not join VIN and VM; unused VM is insulated.

## Driver mode, physical enable and direction

|Terminal|Connection|
|---|---|
|DRV PMODE|Hard GND|
|DRV IMODE|Hard GND; fixed-off-time mode, overrides factory 20 kΩ|
|DRV SLEEP|+5V|
|DRV VREF|Factory network only; no added resistor|
|DRV CS|R12 top of buffered 1 MΩ sense divider; never hard ground|
|DRV FAULT|QT Py SCK; R14 10 kΩ to QT Py 3V|
|Switch COM|+5V|
|Switch OPEN throw = OPEN_CMD|OPEN loop outgoing wire; R4 top divider|
|Switch CLOSE throw = CLOSE_CMD|CLOSE loop outgoing wire; R5 top divider|
|OPEN loop return = OPEN_NC|D1 unbanded anode; R6 top divider|
|CLOSE loop return = CLOSE_NC|D2 unbanded anode; R7 top divider|
|D1 and D2 banded cathodes|HARD_PERMIT → HCT pin1; R1 3.9 kΩ to GND|
|QT Py TX = RUN|HCT pin2; R2 3.9 kΩ to GND|
|HCT pin3|DRV EN/IN1|
|QT Py RX = PH|DRV PH/IN2; R3 3.9 kΩ to GND|
|Unused HCT input pins4,5,9,10,12,13|GND|
|Unused HCT output pins6,8,11|Unconnected, insulated|

Each loop is its outgoing wire → remote switch COM → switch NC → return wire. Switch NO is unused. Do not join the two direction loops at the opener. Use four 22 AWG wires with distinct labels at both ends. R1/R2/R3 are the three existing 3.9 kΩ resistors reassigned from M3.

## 5 V input dividers

Each top resistor is 1.5 kΩ, each bottom resistor is 2.2 kΩ. Four independent divider midpoints go to four MCU pins. Never connect a 5 V node directly to an MCU input.

|5 V node|Top|Midpoint to MCU|Bottom to GND|
|---|---|---|---|
|OPEN_CMD|R4|A1 / GP28|R8|
|CLOSE_CMD|R5|A2 / GP27|R9|
|OPEN_NC|R6|SDA / GP24|R10|
|CLOSE_NC|R7|SCL / GP25|R11|

## Analog sensing

CS → R12 1 MΩ → CS_FILTER. R13 1 MΩ and C_CS100nF from CS_FILTER to GND. CS_FILTER → MCP6002 pin3. Join pins1/2; pin1 → R18 220Ω → A0/GP29. Keep this node, its ground and leads short at the controller. The 2 MΩ path loads the carrier's 2.49 kΩ setting by about 0.125%; the approximate current gain becomes 0.5493 V/A at A0. Do not use low-value CS divider resistors: they would raise the driver's current limit.

QT Py3V → R15 10kΩ → NTC_FILTER → TEMP1 bead → GND. C_NTC100nF from NTC_FILTER to GND. NTC_FILTER → MCP6002 pin5. Join pins6/7; pin7 → R19 220Ω → A3/GP26. MCP6002 pin8 = QT Py3V, pin4 = GND; add100nF supply bypass directly at pins8/4, supply-side body within2mm of pin8. The nearby QT Py3.3V bulk capacitor is shared. Both amplifiers are unity-gain followers. Keep the two high-impedance input nodes off the ADC pins. Output resistors isolate capacitive loading. The1M/1M divider gain is unchanged; physical CS calibration includes amplifier/carrier/ADC errors. Insulate and secure the bead at the driver PCB. Firmware detects the open/short rails and trips at 65°C; reset requires below 50°C.

FAULT has a 10 kΩ pullup to 3.3 V, not 5 V. Exposed pin aliases are TX/GP20, RX/GP5 and SCK/GP6 on this QT Py; do not use RP2040 GP0/GP1 UART assumptions. MISO/GP4 and MOSI/GP3 are unused. STEMMA QT is unused; no I2C device is required.

## Capacitor count and assembly

Six C315C104K5R5TA100nF parts: motor, U1 output, HCT supply, CS input filter, NTC input filter and buffer supply. One separate 330 nF part goes at U1 input. The retained 470 µF bulk capacitor is additional. Motor power does not flow through any logic-board trace.

## Regulator minimum load

R16 1.5 kΩ and R17 2.2 kΩ are connected in parallel from regulated +5V to GND. They provide more than 5 mA minimum load even with the QT Py unplugged, meeting L7805C regulation conditions. These are the fifth purchased resistor of each value; they are separate from the four input dividers. Do not omit them.

Use [exact board assembly](ASSEMBLY.md), including its13 trace cuts and complete jumper list. The stock1609 board replaces the quarter board.
