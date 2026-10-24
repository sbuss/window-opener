# T8 drive,traction and heat audit

The selected ServoCity638282 is a437RPM12V planetary motor. The former14RPM motor is superseded. It shares a32mm gearbox and38mm motor can with the faster612RPM638284;437RPM provides more torque at the same price and envelope. Published rated point is0.314Nm,389RPM,2A;minimum stall torque2.157Nm,maximum stall current20A. Gearbox rated torque0.981Nm;do not confuse stall and continuous ratings. Independent purchased wheel bearings remain because the motor's published radial limit is only3.5kgf.

[Reproducible calculations](calculate_drive.py) · [Results](output/drive_checks.json) · [Manufacturer motor drawing](../../research/fast-drive-2026-10-23/sources/638282_437rpm.pdf) · [Manual circuit](../../controls/manual-m2/README.md)

## Load and timing

The1L baseline in each bucket contributes rope grip and cancels in differential pull.3L added for opening breakaway is29.42N and0.747Nm at the50.8mm tire.2.7L added for clear closing breakaway is26.48N and0.673Nm. Just over1L added for running is above9.81N/0.249Nm;it is not a measured whole-stroke maximum.4L to escape metal-on-metal contact is an abnormal endpoint case;stop before contact.

49pulley revolutions require121.54 tire revolutions. At the1L reference,local interpolation of the motor's no-load/rated points plus hot20ft16AWG pair drop predicts about18.8seconds. Low supply/speed tolerance gives roughly23seconds. These are estimates,not a guaranteed travel time or complete force curve.15seconds is a goal;the chosen437RPM motor favors reserve over the612RPM option,whose0.226Nm rated torque is below the running reference. Local current estimate is1.7A running and4A starting;cross-combining minimum stall torque and maximum stall current gives a conservative startup sensitivity about7.45A. Those disparate catalog endpoints do not form a validated torque-current curve.8.5A supply and roughly8A current chopping provide brief startup reserve;verify actual starting behavior before full stroke.

## Traction and load path

Nominal spring compression is12mm:154.8N spring force at21mm installed length. The rear hinge,gravity and mounting lever arms mean tire normal force is lower. The static sweep with assumed1.2-1.6kg mass/CG and measured±29.42N start pull gives minimum73.05N normal. Required friction coefficient for that worst sampled pose is about0.403 **with no reserve**. Atmu0.5,capacity is36.52N,about24percent above measured start. Mu0.4 is slightly insufficient in that worst sample. Rubber/paint friction is not published for this aged rim;digital checks cannot prove slip margin. Clean rim/tire and commission spring preload only high enough for reliable clear-travel starting. Do not select normal preload to power through metal contact. Tire bridges both lips;it cannot fit inside9.93mm groove.

Load path remains tire -> stockNub -> stock6mmD axle -> purchased dual-bearing cartridge -> stock32mm floor clamp -> formed metal base -> stock rear hinge and front compression spring -> approved jaw plates/rearU-bolt -> existing gear tube/yoke. PrintedASA only guards/retains itself. Detailed static report includes53N tangent contingency,max120.5N radial demand,front-jaw peak127.6MPa with assumedK2,base-rear-bend122.5MPa and0.187degree twist screen. Comparisons are analytical screens,not supplier hot-yield certification or FEA. Old housing condition,actual clamp grip,mass/CG and flexible-conduit reaction remain installed checks.

## Heat and temperature limits

Published motor operating ambient is-10..60C/140F. That is not its storage limit and not a device rating.60C room air leaves zero allowance for sun-heated internal air. Short strokes reduce average motor heat,but cannot fix an already-too-hot ambient.

At the running reference,the20ft16AWG pair is about0.186ohm at60C,losing0.32V and0.54W near1.7A. Driver and power supply stay in the shaded wall station. The selected supply is fully rated through40C at100VAC,then derates;its printed70C maximum does not mean full102W at70C. Its8.5A capacity is for startup;normal running is much lower. Keep the supply ventilated outside its wall box.

A deliberately conservative30second stroke at2.83A plus0.5second at7.45A and0.6ohm estimated winding resistance produces about161J of winding heat. Using211g assumed participating mass (conservative versus323g catalog assembly weight) and450J/kgK heat capacity,the uniform bulk rise is about1.7C;using20percent participating mass gives about8.5C. This is a sensitivity,not a winding-hotspot upper bound:thermal resistances,time constants,brush/gear loss and real waveform are unpublished. Do not sign off peak winding temperature from this calculation.

Solar sensitivity is more consequential:600W/m2 transmitted irradiance on0.017m2 with white absorptivity0.3 gives3.06W;h5W/m2K over0.05m2 gives roughly12C solar-only rise. A dark shell at0.9 gives roughly37C. These are explicit assumed bounds for comparison,not a prediction of this room. Use lightASA,keep electronics and brick shaded,and measure internal air and motor case during a hot soak and representative stroke/rest cycles. Initial commissioning envelope:both below55C,at least60seconds rest after a full stroke. If exceeded,add external shade/cooling or choose a higher-temperature motor before hot operation. There is no automatic thermal shutdown in this manual kit and no140F whole-device qualification.

Dimensional heat screens for metal/ASA expansion,stock shaft clearance,spring working length and cover hard-stops are inload_checks.json. They establish geometric allowance only;ASA formulation,print adhesion,creep,paint/tire grip and purchased-bearing lubrication still need the installed hot trial. OrdinaryPLA is not an ASA substitute.
