# T15 printer instructions

Use only `print/window_opener_ASA_for_printer.zip`: four STLs and one short
README. ASA, mm,100% scale,200x200 mm bed with5 mm brim. One of each file.
0.4 mm nozzle,0.20 mm layers,6 walls and100% infill for chassis/roof;5 walls
and100% infill for the small collars. Use the printer's ASA profile.

| File | Placement and support |
|---|---|
|01_chassis|Floor down as supplied. Disable support in captive nut/washer channels and4.8 mm hinge holes; bridge their ceilings. Channels open into the tray for nut insertion/cleanup.|
|02_roof|Outer top down as supplied. Paint removable support only in the exterior-facing recesses on the bed side. All screened overhang regions have a removal corridor. The integral sensor pad grows from the bed; no tiny sensor cavity.|
|07_collar_A /07_collar_B|As supplied. Support the projecting arms/seat backs where the slicer calls for it. Keep support out of3.4 mm screw holes; bridge those. Remove exterior supports before fitting switches.|

No04_front_jaw,05_rear_hanger,06_pickup_bracket or08_magnet_capsule is required.
Do not automatically fill every hole with support. The geometric support audit
does not emulate extrusion,ASA warping,printer tuning or breakaway strength;
inspect the actual layer preview before starting. Check bridging on the user's
printer. The sensor pad is exposed and requires no enclosed support removal.

Keep broad structural pieces solid. No printed bearing journals or structural
printed threads. Inspect flatness and bolt fit before assembling; do not force
warped parts together. The previous warm loaded commissioning requirements
remain. A successful print does not establish long-term hot ASA strength.
