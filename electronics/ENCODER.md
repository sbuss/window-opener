# Pulley movement pickup

The screw-mounted Waveshare9522 Hall board reads eight bare4x2mm magnets on the existing pulley. Eight pulses represent one revolution;49 revolutions produce392 pulses. It measures the existing pulley, so tire slip cannot masquerade as window movement.

Power it from the Feather's3.3V and ground;connect DOUT toD9(GPIO9), leaving AOUT unused. This is the manufacturer's documented Pico supply arrangement. No5V signal buffer or custom carrier circuit is needed. Adjust the threshold and magnet pole for eight distinct pulses and a stable inactive level between them.

The hardware pulse counter runs independently of loop timing. Two seconds without pulses during commanded movement latches a fault. Direction is inferred from the motor command;manual movement, non-endpoint stops, faults and resets invalidate the position estimate. Limit switches define the endpoints independently.

Test at hand-rotation speed and full motor speed, with motor noise and the hot enclosure. Check the nearby steel spring's magnetic effect on the actual installed pickup. [Mount details](../mechanical/SENSOR_BOARD.md).
