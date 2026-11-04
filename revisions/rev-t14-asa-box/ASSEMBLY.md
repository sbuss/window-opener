# T14 assembly

Use the complete stock-parts list for the existing T9/T13 drive, plus
`hardware_bom.csv` for replacement/new hardware. Do not use the T9 short base
screws or its two tapped-cover joints on this variant.

1. Check the ASA tray and roof for warp. Insert one M4 captive locknut and one
   12OD×1mm steel washer above it into each of the six tray posts. The pockets
   open toward the inside of the tray. The washer seats under the post ceiling.
   Test each roof screw by hand before installing the drivetrain.
2. Install the rear conduit fitting in its recessed seat. This local ASA wall
   remains4.7498mm thick so the existing fitting and locknut still fit. Route
   wiring before closing the roof; electronics remain in the shaded wall box.
3. Seat one12OD×1mm steel washer flush in each of the four round floor recesses. The purchased spacers stand on these washers,not directly on ASA. Fit the purchased37mm motor clamp on its two10mm stock spacers. Use two
   M4x25 socket screws,each with one12OD×1mm washer below the10mm ASA floor.
   Fit the purchased bearing clamp on its two3mm spacers with M4x20 screws,
   **each with three12OD×1mm washers** below the floor. Both stacks give4mm
   nominal insertion into the purchased female threads. Verify3.5–4.5mm actual
   insertion after cleanup; do not bottom a screw out and mistake it for clamping.
4. Assemble the existing axle,spacers,coupler and tire. Their axes and shaft
   insertions are unchanged. Align loose mounts so the shaft turns without
   side force,then snug the screws. Retain the existing cold endplay target.
5. Attach the stock GN237 hinge:two M4x25 countersunk screws per leaf,with
   12OD washers and M4 locknuts inside the ASA parts. The moving leaf bolts
   through the tray's rear pad;the other through the printed rear hanger.
   These are ordinary stock hinge components,not printed bearings/pins.
   Countersunk length includes the head. The25mm screws leave4mm nominal
   beyond each locknut;the earlier30mm selection left9mm unnecessarily.
6. Fit the rear hanger's concave27.4mm seat around the measured27mm tube,
   using the existing U-bolt. Place18OD×1.6mm M6 washers under the ASA saddle,
   then the original U-bolt nuts. Snug gradually and check witness marks for
   movement. Do not use a metal-clamp torque specification on ASA.
7. With the spring unloaded and roof removed,pass both WDS611-2005 steel-eye
   stems through the5.6mm holes in the printed lower jaw. Fit a15OD×1.2mm M5
   washer in each underside recess and an M5 plain4mm-thick nut below it. Their
   tip projection is2.02mm nominal. Use the exact10OD×5mm-eye WDS part;the larger
   generic DIN444 eye is not a substitute. The enlarged neck recesses must be
   clear of print support. No printed pin bore remains.
8. Hold this assembly under the existing steel C-yoke leg. Slide the stock
   McMaster92981A9115mm×35mm shoulder pin through both metal eyes and over the
   leg. It has0.34mm nominal gap clearance and2mm total axial freedom. Test
   insertion by hand;do not drive it against the actual casting. Fit one M4
   plain3.2mm nut on its5mm threaded end;1.8mm of thread remains exposed. Seat
   this nut against the metal shoulder without squeezing the eyes together.
   Adjust both M5 eye nuts until the jaw seats squarely beneath the steel leg
   with both eyes aligned and the pin at its loaded contact. Use a little
   medium-strength threadlocker on the three metal retaining nuts,kept off ASA.
   Snug gently:do not crush the15OD washer seats or apply a metal-bolt torque.
   Check free pin movement again. These nuts require roof removal and spring
   unloading for later adjustment. Their blind roof pockets are clearance,
   not bearing surfaces. The spring seats the pin/heel;rear mount locates it.
   Install the revised Hall bracket on its separate left-side boss using an
   M4x30 socket screw,one washer beneath its head,and one captive M4 locknut
   with a12OD washer above it. Its mounting center isX=-30,Z=-32. Sensor position
   is unchanged. Fit this captive nut/washer before closing access to the jaw.
9. Install the retained M5 drawbolt and its finishing washer in the front jaw
   slot. Its underside washer and jamnut sit below the thicker jaw. Keep the
   original bottom spring washer,adjusting nut and20mm stop sleeve. Use the
   **new18OD×1.6mm stock M6 washer above the spring**. The new roof seat is
   raised0.4mm,so this thicker washer preserves21mm nominal spring length. Set/check that length while the tire and spring are loaded;do not infer it solely from the unloaded roof height.
10. Install the structural roof using six M4x25 socket screws and12OD washers.
    This part carries spring load;it is not a cosmetic cover. The spring and
    upper washer sit below its slotted bearing pad. Confirm the washer actually
    bears on the pad,not an edge or a loose print-support remnant.
11. Leave the wheel exposed;the former nose guard and its hardware are removed.
    Do not print or install the obsolete03_nose part.
12. Install the retained T13 dual-limit collar and8magnet capsules if not already
    fitted. Check the actual stationary cover clearance and endpoint angles;
    those T13 site dimensions were never confirmed by the digital model.

## Commissioning

Start unpowered:full manual travel,real limit trip settings,free shaft rotation,
conduit flex,wire slack and no contact with surrounding structure. Establish
stopping distance before existing metal contact. Then test the loaded mechanism
attended with STOP available. Check the housing/jaw/saddle for flex or clamp slip.

Warm-soak at actual service conditions and recheck roof seating,fastener
indentation,clamp witness marks,shaft alignment and switch repeatability after
several complete cycles. Do not silently increase spring compression or motor
current to overcome a fit problem. Retain the existing motor/controller current,
runtime and temperature safeguards. The enclosure opening around the wheel
provides ventilation;this is a sun/dust guard,not an IP-rated sealed housing.

The ASA load screen uses intentionally reduced **assumed** hot stiffness and
stress limits. It is not a long-term creep rating or qualification of any friend's
printer/filament. T14 is a completed working-prototype design for this trial;
actual hot performance and site fit must be established on the assembled unit.
