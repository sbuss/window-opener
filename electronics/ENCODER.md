# Pulley movement sensor

A Waveshare Hall sensor board reads eight 4 × 2 mm magnets attached to the existing pulley. It measures pulley movement directly,so the controller can detect a turning motor with a slipping friction wheel.

The board screws onto the steel spring bracket over an insulating spacer. Mounting dimensions and the effect of the nearby spring shaft's magnetic field still need physical verification. See the[current sensor mount](../mechanical/SENSOR_BOARD.md)and[interactive model](../mechanical/index.html).

## Wiring

| Controller J6 pin | Connection |
|---|---|
|1|5 V|
|2|Ground|
|3|Hall digital output|
|4|Unused|

Leave the sensor board's analog output disconnected.Strain-relieve the cable independently of the sensor leads.Adjust the sensor threshold and magnet polarity for eight distinct pulses per pulley revolution,with a stable inactive signal between magnets.

## Firmware behavior

Eight pulses represent one pulley revolution;49 revolutions give392 pulses.A2s absence of pulses during commanded motion latches an encoder fault.Direction is inferred from the commanded motor direction;the single sensor does not independently measure direction during manual movement.Limit switches remain independent of the pulse count.

Test slow hand rotation,motor operation,electrical noise,full travel and the actual hot enclosure before relying on the sensor.Rehome after manually operating the pulley.
