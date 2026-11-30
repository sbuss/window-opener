# T9 metal-base fit print

For your printer-owning friend, start with **[START_HERE.txt](START_HERE.txt)**. It lists quantities, orientation and slicer settings.

Print **[print/FIT_01_base.stl](print/FIT_01_base.stl)**. This is a disposable plastic copy of the final formed metal base, ready to print in its bent shape. No manual bending. Outer covers are excluded, as requested.

The base's print footprint is **77.5 × 162.5 mm**, height **64.67 mm**. It fits the selected **200 × 200 mm bed**, including a 5 mm brim on every side. Units are millimetres; print at **100% scale**. The supplied orientation has the large base floor down.

The geometry matches the finished T9 metal part:4.7498 mm thickness, five bends, motor/bearing mounting holes, countersinks, hinge slots, conduit opening, spring shelf and rounded motor-clearance corner. **No holes or wall dimensions were enlarged for printing.** This is a fit check of nominal geometry; it does not reproduce the metal supplier's bend tolerances or metal stiffness.

## Printing

For a short, unpowered room-temperature fit check, ordinary PLA is suitable;PETG or ASA are also options. This is separate from the heat-resistant material requirements for the permanent outer guards. Keep the fit copy cool and out of hot sunshine.

Start with a 0.4 mm nozzle,0.2 mm layers,four perimeters,five top/bottom layers and roughly25–35% infill. These are starting settings,not slicer-tested profiles. Enable supports under the upper return shelves;check their placement and removal path in the slicer. Support may need to start on the printed floor,not only the build plate. Remove support and deburr carefully without sanding away fitting surfaces.

Print the optional100mm calibration coupon first if the printer's dimensional accuracy is unknown. Measure its100mm length and test the labeled hole sizes listed below. Correct printer calibration rather than globally scaling this base. Check actual metal hardware against printed holes:small FDM holes can print undersize. Lightly cleaning a hole may be necessary;record any drilling,filing or forcing so it is not mistaken for a successful nominal fit.

The two3.41mm bores on the upper returns are the production M4 tapping-preparation holes. They are deliberately not printed threads. Leave them unused for this base-only fit test;do not force M4 screws into them.

## Optional parts

Print **one of each** optional part you select. All optional files also fit a200mm bed in the supplied orientations:

| File | Purpose |
|---|---|
| `optional/FIT_02_rear_hanger.stl` | Copy of the formed rear metal hanger |
| `optional/FIT_03_front_plate.stl` | Copy of the flat front attachment plate |
| `optional/FIT_04_keeper.stl` | Copy of the front keeper |
| `optional/FIT_05_spring_placeholder.stl` | Rigid21mm-long dummy occupying the installed spring envelope |
| `optional/OPTIONAL_100mm_calibration_coupon.stl` | 100×14×4.7498mm strip;hole diameters left-to-right3.2,4.2,4.5,5.3,6.2mm |

The small attachment copies preserve their exact metal thickness and geometry. The printed keeper/hanger are not structural clamps. Seat them gently and support the assembly during checking. The spring placeholder slips over the stock20mm stop sleeve;bring the adjuster only to light contact.

## Fit-check sequence

1. Compare the base's overall length and width with the dimension table. Confirm the conduit opening is on the rear side.
2. If checking the window mounts,place the optional keeper/front plate at the actual C-yoke and the rear hanger at the tube clamp. Check access and clearances with the surrounding fixed structure. Do not tighten a structural clamp onto plastic.
3. Set the hinge and mounting hardware into the printed holes/slots loosely. Check real motor clamp and bearing cartridge patterns if those parts are on hand. The bearing and motor axes must align without bending the base.
4. **Omit the real compression spring.** Use the optional rigid placeholder to establish the nominal21mm spring space without spring load. Do not install the approximately155N spring preload on a printed base.
5. With power disconnected,support the mockup by hand while checking wheel,axle/coupling,motor,bolt-head,conduit and tool access. Carefully move the existing window mechanism manually through its intended travel and check surroundings throughout. Do not hang the heavy hardware from the plastic mount or use the motor to move the window.
6. Record every interference,offset and hole alteration in [FIT_CHECKLIST.md](FIT_CHECKLIST.md). Incorporate findings into the production CAD before ordering metal.

**Fit-only: no powered motor operation,no spring preload,no heat/strength qualification.** A successful print fit does not prove future bend accuracy,traction,load capacity or operating temperature.

The handoff ZIP contains the STL files, these instructions, the fit checklist, editable [FreeCAD fit parts](cad/fit_mockup.FCStd), individual STEP files, parameters and [verification](export_verification.json). The STLs are all your friend needs for slicing. The repository additionally contains the source generator, an installed hardware reference scene and an interactive preview; those extras are not needed to print and are not in the ZIP.

All original T9 production CAD,SendCutSend files and M5.2 controller/pickup files remain unchanged. This is a separate prototype,not a replacement manufacturing release.
