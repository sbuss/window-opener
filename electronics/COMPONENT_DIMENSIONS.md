# Stock electronics dimensions

Checked against manufacturer drawings and Eagle/STEP files on30November2026. Packaging and actual native-hole/service checks are in[controller_fit_checks.json](../mechanical/output/controller_fit_checks.json).

| Part | Manufacturer geometry used |
|---|---|
|Adafruit5885Feather|50.8x22.86mm PCB;standardFeather headers;w.FL/MHF3 external antenna connector.|
|Adafruit2926terminal carrier|63.5x50.8x1.6mm nativePCB;64x51x12mm catalog assembled allowance before the Feather. Hole centres in its centred native frame:(+/-29.21,+/-10.16)mm.|
|Pololu1364SMC|53.34x27.94x1.5748mm PCB;54.2x29.3mm assembled plan allowance,12.5mm populated-height reserve. Original manufacturer STEP retained in the model. Three published mounting holes;two diagonal holes are used.|
|Pololu2858regulator|17.78x17.78x1.02mm PCB;two holes at(2.286,15.494),(15.494,2.286)mm;1.1mm underside components.8mm upper envelope retained as a conservative allowance.|
|KYOCERAFPC|31x30.5x0.16mm body;100+/-3mm cable withMHF3/w.FL.|
|Fuse holder|51x21.5x20.5mm conservative closed-holder allowance from the retained drawing.|

The carrier uses twoM3x16 screws,insulators/washers and two opposite support pads. Each Pololu module uses twoM2x12 screws directly in its mounting holes. Captured nylocs retain the screws;second mounts allow thermal sliding. There is no100x55mm custom PCB and no external bulk-capacitor mount.

The digital audit checks actual board bores,screw tails,solder reserves,USB plug envelopes,module clearances and representative wire/coax routes. Other module components use conservative envelopes;received-part variation,solder protrusions,connector boots,printed warp and hot RF behavior require the physical trial fit.

[Source dimensions and purchase links](stock/modules.json) · [manufacturer regulator drawing](https://www.pololu.com/file/0J1031/d24v22fx-step-down-voltage-regulator-dimension-diagram.pdf).
