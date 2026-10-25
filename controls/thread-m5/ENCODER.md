# Pulley encoder provision

The controller has a real four-wire quadrature input (J6:5V/GND/A/B), two5V-tolerant Schmitt buffers and ESP32-C6 hardware pulse counting. Firmware defaults ENCODER_INSTALLED=false. This port is fully specified electrically; an encoder mounting assembly is **not** released with the unchanged T9 metalwork.

Measure the existing pulley, not the motor shaft: the friction tire can slip. Neither motor revolutions nor an encoder on the translating screw alone establishes actual pulley rotation. Endpoint switches still mount on the window structure and independently stop before metal-on-metal contact.

A small stock hollow-bore AMT102-V has2–8mm sleeves and cannot be assumed to fit this pulley's existing hub. A larger AMT132S-V still needs the actual rotating-hub geometry and a bracket; its price is not the whole installation cost. Do not order either on the basis of the electrical connector alone. Allow **$30–60 plus mounting and extra cable** for later selection. This allowance is an estimate, excluded from the current buying list.

For a selected encoder require5V operation, quadratureA/B outputs compatible with3.3V LVC inputs, supply≤25mA, output levels under5.5V, temperature suitable for measured mounting location, and independent attachment to the actual pulley. Four additional conductors are needed over the20ft route; the current two motor plus four endpoint wires are all occupied.

When mechanically resolved, hand-turn with the motor disconnected; set ENCODER_SIGN so opening increases count. A close endpoint establishes zero and a subsequent full-open endpoint establishes span. Power loss invalidates calibration. Serial diagnostics can report calibrated travel; the current Matter endpoint advertises open/close/stop without percentage control. Encoder counts do not replace endpoint or obstruction/current protection.
