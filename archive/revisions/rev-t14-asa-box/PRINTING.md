# T14 ASA printer handoff

This is the **working-prototype ASA variant**, not the T9 disposable metal-fit
copy. The custom chassis, roof, front jaw, rear hanger and sensing brackets
are printed. The motor, axle, purchased bearing/motor clamps, stock hinge,
U-bolt, spring, conduit fitting and all fasteners remain bought metal components.
No SendCutSend cutting or custom machining is needed for T14.

Use the supplied STL orientations, millimetres,100% scale. Do not print the
installed assembly STEP as one object. Every STL fits a200x200mm bed with a5mm
brim. The structural parts were sized as solid ASA, not sparse infill.

| STL | Qty | Starting print settings | Support/placement |
|---|---:|---|---|
| 01_chassis.stl | 1 | ASA,0.20mm layers,6walls,100%infill | Floor down as supplied; small internal captive-nut ceilings need bridging or removable supports. Keep screw holes/pockets clear. |
| 02_roof.stl | 1 | ASA,0.20mm,6walls,100%infill | Flat outer top down; spring bridge grows upward. Shallow nut-clearance recesses on bed side may need supports;the front underside rib has a spring-washer relief. |
| 04_front_jaw.stl | 1 | ASA,0.20mm,6walls,100%infill | Large lower face down as supplied. Clean stem/neck holes,shallow underside washer recesses and Hall side nut pocket. No printed pin bores. |
| 05_rear_hanger.stl | 1 | ASA,0.20mm,6walls,100%infill | Supplied side orientation puts bending in the layer plane. Support the projecting hinge pad/gussets; outside support is accessible for removal. |
| 06_pickup_bracket.stl | 1 | ASA,0.20mm,5walls,60–100%infill | Supplied side down; support mounting foot/sensor pocket as needed. Do not remove the Hall pocket faces. |
| 07_collar_A.stl /07_collar_B.stl | 1 each | ASA,0.20mm,5walls,60–100%infill | T13 supplied orientations; support switch arms/seats. |
| 08_magnet_capsule.stl | 8 | ASA,0.15–0.20mm,4walls,100%infill | Supplied bond face down; retained M5.2 pickup design. |

A0.4mm nozzle is assumed. Use the printer/filament maker's ASA temperatures,
enclosed printing and ventilation instructions. These settings are a design
starting point,not machine-specific G-code or a validated slicer profile. Inspect
actual layer previews and support removal paths before printing. Print structural
parts together from the same ASA formulation where practical. Light colors
reduce solar heating; the actual motor temperature still needs checking.

At modeled solid volume the five new custom parts use roughly0.67kg ASA before
supports/brims. The wheel guard is removed;do not print the obsolete03_nose file.
Use the slicer's estimate to ensure sufficient filament. No exact print-time or
filament-cost claim is made.

## Calibration and cleanup

Check a100mm calibration length and bolt-hole fit first. M4 clearance holes are
4.6mm; hinge holes4.8mm; captive M4 nut pockets7.4mm across flats. Remove elephant
foot,strings and support debris. A screw must pass freely without wedging.
Do not globally scale the files or hammer nuts into undersized pockets. Record
any hole cleanup. Check roof/tray flatness: the roof should seat on the walls
without forcing it down with screws.

The roof spring slot is11.5mm wide with6mm longitudinal adjustment; it clears the
8mm stock sleeve and the shifted drawbolt hardware. Use the specified18mm stock top spring washer;the roof seat is raised0.4mm to retain21mm spring length. The roof pad is part of the
structural roof. Do not replace it with a thin cosmetic lid.

## Hardware differences from T9/T13

Use `hardware_bom.csv` and `ASSEMBLY.md`. Notable changes are M4x25 motor screws
with one1mm flat washer each; M4x20 bearing screws with **three1mm flat washers
each**; six M4x25 roof screws with captive nuts and load-spreading washers; four
M4x25 countersunk screws for the retained stock hinge;
two WDS611-2005 steel swing bolts with M5plain nuts/15ODwashers,one stock5mm x35mm shoulder cross-pin with an M4 plain retaining nut,and one
M4x30 Hall-bracket screw. The older short floor screws and
top-cover tapping instructions do not apply. Four additional12OD×1mm steel washers sit flush in the floor under the stock spacers. No structural printed threads.

The earlier nested washer stack and printed pin cheeks are removed. Reprint
02_roof and04_front_jaw;the other six STL files are unchanged from`c51a6d4`.
The pin runs through bought steel eyes,not the print. The new roof contains nut
clearance pockets and a broad front rib,with explicit relief for the18OD spring
washer. The roof and jaw work together;do not mix them with the prior release.
See CROSSPIN_CLAMP.md and ASSEMBLY.md for stock-part and retention details.

## First use

1. Dry-assemble and manually sweep through actual travel, with power disconnected.
2. Set real limit-switch positions before existing metal contact. The T13 inherited
   roof clearance and endpoint angles remain site assumptions; check them in place.
3. Test under the real spring preload on the bench; check the roof/jaw/saddle and
   motor-to-bearing alignment. Mark clamp positions so movement is visible.
4. Operate initially attended with STOP available. Check the same fits after a
   warm soak at the actual installation temperature, then after repeated cycles.
   Stop if clamp marks move,roof shape changes,threads crush or clearances close.

T14 is intended for a working prototype,not fit-only. The completed digital
checks do not establish long-term ASA creep life,printer layer quality,actual
window endpoint geometry or a140°F motor rating. The existing controller and
motor protection/temperature commissioning requirements still apply.
