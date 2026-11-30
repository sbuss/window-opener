# Wiring: wireless control, one housing entry

The controller and motor driver are inside the opener. Google Home/phone commands use Matter over Wi-Fi. There are no wall-control conductors, wall switch box or separate STOP button. Unplug the accessible wall adapter to remove motor power. Independent wired endpoint switches, current monitoring, pulley sensing and latched driver faults remain.

![Installation wiring](drawings/installation-wiring.svg)

## Power

Use the factory Mean Well GST160A12-R7B adapter with the grounded Eaton P006-025 AC cord. The 25 ft AC cord covers the approximately 20 ft route; the motor is not supplied through 20 ft of thin DC wire. Put the adapter horizontally on fixed, ventilated support near the opener. Keep the wall plug reachable. The brick and cord weight must not hang from the housing.

The adapter's unmodified output plug mates with a **Kycon KPJX-CM-4S inline cable socket**, replacing the panel-mounted KPJX-PM-4S. No mounting screws or second housing hole are needed. Assemble the inline socket on **1 m of Tensility 30-03393** cable: four 16 AWG conductors, 6.0 ±0.25 mm outer jacket, rated −40..105°C. The socket's 6.3 mm cable opening accepts that jacket. Follow the connector drawing: assemble the boot/shell before soldering, insulate each cup and make its clamp grip the intact jacket. Pull-test the cable grip before connection. Mount the mated connector on fixed structure so it does not dangle from the moving housing. Do not cut or modify mains wiring or the factory adapter lead.

Wire the numbered contacts, confirming by continuity rather than connector orientation or presumed cable color:

| Inline socket contact | Connect to |
|---|---|
| 1 and 4 | Separate 16 AWG leads joined to the 5 A fuse input |
| 2 and 3 | Separate 16 AWG leads joined to driver GND-power |

Use insulated soldered splices or rated multiwire crimp splices sized for the actual combined copper area; a terminal sized for one 16 AWG wire is not automatically suitable for two. After the main fuse, split positive to driver VIN and the low-current PCB J1 pin 1. Split ground to driver GND-power and J1 pin 2. **Motor current bypasses J1 and the PCB headers.** Keep the fuse before any lower-rated branch. The 11.5 A adapter provides hot-operation margin; the fuse stays 5 A and driver chopping stays about 3.87 A nominal.

Solder OUT1/OUT2 to the short local motor pigtails. Connect the retained 470 µF/35 V capacitor and 1.5KE18CA TVS directly across driver VIN/GND; capacitor stripe goes to GND. Keep that loop within 20 mm of the power pads. Tie the fuse-holder body and capacitor down using the floor slots; their leads carry no mechanical load.

## One shared rear loom

Use the existing M16 flexible-conduit fitting as the **only housing cable entry**. The local four-conductor power lead, three Hall wires and four endpoint wires join one short flexible loom outside the housing. These are local branches; no sensor or control wire runs back to the wall. Strip only the power cable's outer jacket where it enters the protective conduit, leaving each conductor's insulation intact. Four 1.9 mm power cores plus seven 1.524 mm signal wires occupy about 31.3% of the retained 9.906 mm conduit bore by area. Do not try to push the full 6 mm power jacket plus all seven wires into that same section.

Fix the jacketed cable and sensor branches to stationary structure before the breakout. Leave a broad movement loop in the final flexible conduit. The conduit fitting retains the conduit; separate internal ties through the floor slots restrain the insulated conductors before their terminals. Use edge protection and sleeving at breakout points. Rigid conduit must not bridge stationary structure and the rocking housing. Keep wires clear of the hinge, spring, pulley, motor and lid seat. Keep motor/power leads away from the Hall signal and RF coax. Coax gets a loose restraint and gentle loop, never a tight tie or sideways load on U.FL.

## Controller terminals

Prewire the board on the bench, then mount it. J1 is the fused low-current 12 V/GND tap. J2 pins 1/2 are OPEN COM/NC excitation/return, pins 3/4 CLOSE COM/NC. Each endpoint must open before mechanical contact. J5 is the insulated driver-area NTC. J6 pins 1/2/3 are Hall 5 V/GND/DOUT; pin 4 is unused. J3 is unused. Fit an insulated short service jumper between **J4 pins 1 and 2** because no wired STOP is installed. This intentionally replaces the previous STOP loop; the wall power plug is the physical disconnect.

The wireless firmware accepts a fresh command after the existing 60 s boot inhibit. It never starts automatically after power returns. Faults stay latched despite later wireless commands. With no local buttons, recovery requires unplugging power, correcting the cause and plugging back in; after the boot inhibit, send a new command. A network STOP is an operational command, not a hardware power disconnect.

## Service and strain-relief check

Unplug AC before opening the lid; unplug 12 V before USB programming. Move the unpowered housing through its range and lift the lid fully out. No terminal, solder joint or sensor board may move when the external cord is lightly pulled beyond its fixed support. No bend may start sharply at a connector boot. Repeat after the first hot test. Manufacturer cable bend limits and actual printed fit still need checking on the received assembly. Complete [commissioning](COMMISSIONING.md) before normal operation.
