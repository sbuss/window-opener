# Current model: T17.2 mechanics / M5.3 controls

[Mechanical CAD review](revisions/rev-t17-bearing-spring/output/motion_review.html) · [Private phone viewer](https://transom-cad-phone.cheerydrift32.chatgpt.site) · [Current FreeCAD](revisions/rev-t17-bearing-spring/cad/transom_t17.FCStd) · [Controller](controls/thread-m5/README.md) · [Firmware build setup](controls/thread-m5/BUILDING.md)

The current mechanical prototype is the ASA chassis with stock bearing-mounted steel spring plates and a screw-mounted Hall board. Prior CAD milestones,source generators,STEP/STL exports and validation reports remain inGit. The four-file minimal print job is [here](revisions/rev-t17-bearing-spring/print/window_opener_ASA_for_printer.zip).

M5.3 uses Matter over Wi-Fi. It removes undocumented externalNTC cutoff/reset temperatures;documentedDRV8874 hardwarethermal fault detection remains latched by firmware. [Thermal guidance](controls/thread-m5/THERMAL_GUIDANCE.md). No complete hot-assembly qualification is claimed. The nearby spring shaft's magnetic influence and received Hall-board layout still require resolution/verification;mechanical clearance is not proof of magnetic operation.

The existing100x55mm controllerPCB is still packaged for the wall box. [Wiring comparison](controls/thread-m5/WIRING_OPTIONS.md) describes moving it to the opener and the wireless/wired wall-control options. Those relocation/radio changes have not been implemented inCAD/PCB/firmware.

[Current mechanical inventory](revisions/rev-t17-bearing-spring/assembly_bom.csv) · [Changed mounting hardware](revisions/rev-t17-bearing-spring/hardware_bom.csv) · [Controller pricing assumptions](controls/thread-m5/PRICING.md). EarlierM5.2/T9 totals are historical,not a new all-inT17 quote.

Repository:https://github.com/sbuss/window-opener.git
