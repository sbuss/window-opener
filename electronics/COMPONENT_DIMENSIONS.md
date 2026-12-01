# Stock electronics dimensions

Checked against manufacturer drawings and Eagle/STEP files on30November2026. Packaging and actual native-hole/service checks are in[controller_fit_checks.json](../mechanical/output/controller_fit_checks.json).

| Part | Manufacturer geometry used |
|---|---|
|Adafruit5885Feather|50.8x22.86mm PCB;direct-soldered pads, no headers;w.FL/MHF3 external antenna connector.|
|Pololu1364SMC|53.34x27.94x1.5748mm PCB;54.2x29.3mm assembled plan allowance,12.5mm populated-height reserve. Original manufacturer STEP retained in the model. Three published mounting holes;two diagonal holes are used.|
|Pololu2858regulator|17.78x17.78x1.02mm PCB;two holes at(2.286,15.494),(15.494,2.286)mm;1.1mm underside components.8mm upper envelope retained as a conservative allowance.|
|KYOCERAFPC|31x30.5x0.16mm body;100+/-3mm cable withMHF3/w.FL.|
|Fuse holder|51x21.5x20.5mm conservative closed-holder allowance from the retained drawing.|

All three boards use two M2x12 screws and captured nylocs. The Feather uses USB-end holes at (2.54,2.54)mm and (2.54,20.32)mm in the manufacturer’s native board frame. Both used drills are 2.5mm. The two2.2mm holes at the RF end are support-only,keeping screw heads away from the radio-module envelope. The other two mounting holes sit on support pads. One fixed and one floating mount accommodate differential expansion. No terminal carrier or custom PCB is fitted.

The digital audit checks actual board bores,screw tails,solder reserves,USB plug envelopes,module clearances and representative wire/coax routes. Other module components use conservative envelopes;received-part variation,solder protrusions,connector boots,printed warp and hot RF behavior require the physical trial fit.

[Source dimensions and purchase links](stock/modules.json) · [manufacturer regulator drawing](https://www.pololu.com/file/0J1031/d24v22fx-step-down-voltage-regulator-dimension-diagram.pdf).
