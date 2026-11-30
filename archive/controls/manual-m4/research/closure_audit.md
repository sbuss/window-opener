# M4.1 integration closure

The M4.0 tests used ideal analog inputs and loose rectangular board envelopes. Two manufacturer-data regressions were reproduced before changing the design: missing ADC isolation and a55×44mm board assumption instead of the actual quarter-board outline. The expanded audit replaces that board with stock1609 (81.28×50.8mm) and adds MCP6002 dual followers at3.3V, protecting the high-impedance CS and NTC nodes from ADC loading. Both buffer outputs use220Ω isolation; decoupling is at the IC. No motor/head geometry changes.

RP2040 Table627 lists100kΩ minimum ADC input impedance; digital-pin leakage specification is1µA. Directly loading a500kΩ divider Thevenin source cannot support the M4.0 ideal gain claim. The buffer prevents that direct load. MCP6002 input bias is specified typically, not a guaranteed worst-case; commissioning gain verification remains required for sensor/calibration tolerances.

Sources: Raspberry Pi RP2040 datasheet Table627; Microchip DS20001733L sections1,3,4.3/4.4; Adafruit1609 manufacturer Eagle layout; QT Py RP2040 manufacturer Eagle layout; Pololu4035 dimensional drawing. Original manufacturer layouts and their license are retained under vendor/.
