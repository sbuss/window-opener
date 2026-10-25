# Current working model —T9 mechanics / M5.2 Wi-Fi controller

[Current review](controls/thread-m5/review.html) · [Complete build package](controls/thread-m5/release/M5.2-build-package.zip) · [Parts/prices](procurement/2026-10-25/BUYING_LIST.md) · [Instructions](controls/thread-m5/README.md) · [Current interactive assembly](controls/thread-m5/encoder/viewer.html).

Custom100×55mmPCB with stockXIAOC6/Pololu4035. Matter over Wi-Fi explicitly selected;BLEcommissioning supplies network credentials. GoogleTVStreamer is the existing hub;controller reaches the home's Wi-Fi access point. Electronics live at the shaded wall box,not the hot opener cover. TapOPEN/CLOSE to endpoint,tapwhilemovingstops,separateNCSTOPdirectlygatesenable.

Actual-pulleyHallpickup is now included:stockDRV5033,eightN802capturedmagnets,onecarrierprint/eightcapsules,one longerM4stockbolt,one secondarynut/washer and3extra22AWGwires. No custom shaft or encoder coupling. [Pickup CAD/instructions](controls/thread-m5/ENCODER.md). Sensor foot is above the primary metal clampnut;motor preload stays metal. Eightpulses/turn(~392/stroke);counter is diagnostic,no Matter percentage. Independent NC limits remain.

[T9 SendCutSend ZIP](revisions/rev-t9-value-drive/output/sendcutsend_rev_t9.zip),base/plates,existingASAguards and preservedT9native remain unchanged. Newpickupnative and matchingSTEP/STLare undercontrols/thread-m5/encoder/. [Installed scene](controls/thread-m5/encoder/cad/installed_pickup.FCStd). M5.0Threadrelease preserved in Git1a46a51.

**$418.08stock** + **estimated$53–93PCB lot** = **$471.08–511.08**,before freight,tax,custommetal/printing. Estimate explicitly chosen;not an exact delivered quote or factoryassemblyapproval. No order.

Desktop validation covers nativePCB/ERC/DRC,exports,firmwarebuild/controltests,andpickupnominal/fullwheelrotation/slot/releaseclearance. Real current calibration,railramps,magnetfield/bond/runout,traction,physicalendpointplacement,heat,RFandGooglepairing require assembledhardware. [Commissioning](controls/thread-m5/COMMISSIONING.md). No140°Fqualification or physicallyprovenmechanismclaim. No offdevicepush/backup.

## Before ordering metal: disposable fit copy

[Print the base STL](prototypes/t9-fit-print/print/FIT_01_base.stl) · [Small print ZIP](prototypes/t9-fit-print/T9-metal-fit-print.zip) · [Instructions](prototypes/t9-fit-print/README.md) · [Base preview](prototypes/t9-fit-print/preview.html). T9-F1 matches the finished metal base,with optional attachment-piece prints. Outer covers excluded. Fits200×200mm bed at100%scale. Unpowered room-temperature fit only;omit real spring preload. Production files remain unchanged.
