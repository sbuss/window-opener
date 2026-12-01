# Hall pickup installation

The requested change is a stock Hall board screwed directly to the steel plate with insulating clearance. Glue mounting and a separate sensor arm are removed. A simple single-screw friction joint is sufficient for the approximately5g board only;the cable must have separate strain relief. The fastener carries no spring/bearing load.

## Selection

Waveshare9522,Hall Sensor,$2.99 product price before shipping:
https://www.waveshare.com/product/hall-sensor.htm
https://www.waveshare.com/wiki/Hall_Sensor

Manufacturer specifies49E continuous linear Hall sensor plusLM393 comparator,2.3–5.3V supply,adjustable sensitivity,digital DOUT and2mm mounting holes. Use3.3V from the Feather’s3V output,GND andDOUT only. DOUT connects directly toFeatherD9(GPIO9);AOUT is unused. The M6 controller counts falling edges at3.3V logic levels,without the superseded5V buffer circuit. Comparator setting/polarity must produce a clean inactive HIGH and active LOW. Eight magnets/eight counts per turn remain;independent limit switches/STOP remain authoritative.

The DFRobotSEN0185 was rejected:itsOH9249 datasheet specifies90–120ms sleeps,which can miss the few-millisecond magnet crossings. The continuous Waveshare circuit avoids that sampling limitation. Maximum no-load pulley speed from330RPM motor,50.8mm tire and126mm pulley is2.218rev/s or17.74pulses/s;the specified continuous sensor/comparator architecture is appropriate for that rate. It still needs a physical full-speed pulse test.

## Mount and envelope

Use oneM2x14 screw,oneM2 large washer6ODx0.8,a2mm nylon Pololu1980 spacer5OD/3.3ID,andM2 locknut. Insert screw upward from below steel;large washer under steel and locknut above PCB keep the projecting thread away from the bearing. Upper steel surfaceY=-61.55;board undersideY=-59.55;nominal PCB1.6mm. The screw passes through an unused4mm factory holeX=-8,Z=-24.31 in both stock steel plies. No additional holes or weakening of the spring bracket. A single fastener avoids depending on an undocumented second-hole pitch. Tighten snugly without crushing PCB;check rotational retention with cable strain-relieved.

The sensor TO92 is normally laid flat at the PCB tip. Form its leads once away from package so its flat sensitive face points toward the pulley(+Z). Support leads with pliers;do not flex the epoxy package or repeatedly bend pins. No glued sensor seat. Set faceZ=-18.31 for nominal4.3mm magnet clearance. Rotate the board12 degrees about its existing mounting screw in the modeled direction. Form the sensing element toX=-6mm,beside the spring axisX=0,with its sensitive face still toward+Z. The modeled lead path from the rotated PCB pads is about4mm long; confirm the received uncut leads permit this one-time form. Never pull or repeatedly bend the sensor legs. Magnet radius follows the nominal sensor center and is recorded in parameters.json. There is no plastic wheel-end rail.

Waveshare product/wiki gives27x15.5mm board;its downloadable manual instead gives29.2x11.2mm. Neither supplies a dimensioned hole-to-Hall drawing. CAD therefore reserves29.2x15.5mm and a4.5mm top component keepout. Hole-to-edge and component positions are layout estimates from the manufacturer photo,not supplier-certified geometry. Unused second hole is illustrative. Align the real used hole to the existing steel hole and adjust before tightening;the CAD is not a board drilling template. Confirm received PCB thickness/connector height,nylon spacer dimensions and solder clearance. Required hardware specifications are in hardware_bom.csv;generic hardware category links are not exact verified SKUs.

## Commissioning

Power from the Feather’s3.3V supply and check voltage at the board over its short local harness. Confirm total head current stays within25mA budget and inactive DOUT level is compatible with controller. Verify zero pulses when stationary,eight per hand-turned revolution,392 over49turns,and no missing/extra pulses at full speed with motor running. Set trimmer away from chatter. Test both magnetic polarity options if required;do not assume the omnipolar behavior of the oldDRV5033. Check gap across release motion with actual steel nearby,then confirm motion-loss detection,independent limits and STOP. No hot/humidity/noise bench proof has been performed.

Model/exports may verify the conservative illustrated envelope but do not resolve the manufacturer's missing layout drawing or prove magnetic performance. Existing load-capacity qualifications remain unchanged.

## Heat qualification

The manufacturer does not publish an assembled-module operating-temperature grade for this exact board. The project may reach60°C(140°F). Do not infer a guaranteed module rating from the generic49E/LM393 part names. Verify the received component markings/grades and perform a hot full-speed pulse test. A successful CAD fit does not clear this thermal qualification.

## Nominal CAD results

Native verification measures2.00mm PCB-to-steel clearance,3.695mm mounting-screw-to-bearing clearance,4.30mm aligned sensor/magnet gap,and1.77mm component-to-lid clearance. The complete sensing-face corridor,with0.5mm side allowance,contains no spring steel. These are illustrated-envelope results,not received-board metrology.

## Spring-pin clearance correction

The former sensor center atX=-2.25mm left part of the complete package face behind the spring pin. Mechanical collision checks alone missed that magnetic-path concern. The current center isX=-6mm,with the same4.3mm axial gap. Magnet radius/phase follow the new sensing center. A new test sweeps the complete sensor face toward the magnet plane with0.5mm lateral allowance and rejects spring steel inside that space,nominally and at all six rocking samples. Nearby steel can still perturb a magnetic field; the geometric exclusion does not replace the installed full-speed pulse test. The board keeps the same stock mounting hole,spacer and fastener. No plastic part or load-bearing bracket is changed.
