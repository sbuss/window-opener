# S2 — measurements before ordering custom metal

16 October 2026. Applies to the metal-base/ASA-cover design, with the
user-selected [manual M1 controls](../../controls/manual-m1/README.md).
The four custom metal parts are **laser-cut sheet, two with bends**. No
custom axle, bearing seat, precision pivot or billet housing is being ordered.
Native CAD and exports remain unchanged. This is an outstanding-measurement
worksheet, not a record of measurements already completed.

## Six checks on the existing opener

Use one longitudinal datum: **the plane halfway between the pulley’s two
outer faces**. “Behind” means toward the capped tube. Record where a tape
starts; distances from the front rim and the middle plane differ by about
11.1 mm. Keep the existing yoke, bolts, swivel and retaining strip in place.

| Check | What to measure / record | Current model and consequence |
|---|---|---|
| 1. Lower leg of the vertical C-yoke | Width across its broad face; actual metal thickness at the intended jaw contact; minimum gap between the top of that leg and the dark collar; usable flat contact length before steps, bends and bolt heads | Width **about 30 mm is user-confirmed**. Thickness **4 mm is assumed**, with **3–5 mm** used in the assembly acceptance. Both new jaws are **3.175 mm sheet**. The jaw entering the lower gap needs that thickness plus clearance: use **at least 1 mm remaining clearance to the collar** as the fit target, including paint/irregularities. Check the whole insertion path, not just one edge. These measurements can change S03/S04 and their screw stack. |
| 2. Tube at the rear U-bolt | Diameter in two perpendicular directions at the actual mounting patch; mark the limits of fully bare circular metal between swivel/pad/fasteners and cap | **86 mm circumference** is recorded, giving **27.37 mm inferred OD**. Do not assume this proves roundness or that a clamp can pass over the old strips/pad. The current part is **National N222-422 U-bolt**, not the older lined pipe clamp. Check its actual seating and tool envelope. Can change S02. |
| 3. Position of both attachments | From the pulley middle plane, measure the front jaw’s intended contact region, rear U-bolt center, swivel-pad edges and start of cap; measure the lower-yoke contact height relative to the tube centerline | Model front reference is **31 mm behind** the pulley; rear U-bolt center **148.5 mm behind**. These are provisional stations, **not instructions to force the hardware to those locations**. Front lower-leg faces are modeled 26/30 mm below the tube centerline. Check real usable contact regions and heights before freezing hanger length/angle and spring alignment. The 6 mm spring adjustment slot cannot correct arbitrary attachment errors. |
| 4. Pulley contact geometry | Direct outside diameter across outer lips, maximum width across the two lips, radial runout and sideways wobble while turning by hand | Width **7/8 inch = 22.225 mm is confirmed**. Model OD **128.7 mm** is inferred from the 395 mm circumference measured below the lip, rather than directly measured. The **25.4 mm tire spans both outer lips**; nominal centered overhang is only **1.59 mm each side**. It does not enter the 1/4–3/8 inch groove. Diameter/runout change contact height/preload; width/wobble affect tire alignment and guard clearance. |
| 5. Space throughout actual travel | At closed, open and intermediate positions, record the smallest clearances to the carrier, roof/frame, retaining strip, swivel, screw/nuts and linkage. Also check the drive-release movement, fastener/tool access and rear wire loop | The site carrier dimensions and motion endpoints still include photo-derived assumptions. A static photo does not prove a clear swept envelope. Use a physical mock-up of the full assembly from the current model; the **ASA cover footprint is about 204.5 × 86 mm**, but that footprint alone omits projecting mounts/tire and movement. Interference can require changing any of S01–S04. |
| 6. Real endpoints and wire route | Mark actual fully closed and desired open linkage positions; identify a fixed mounting surface and moving flag for each end switch; measure routed cable lengths including all swivel/release slack | Needed to place the two **M1 D2VW power limits** and select their brackets. Do not rely on wheel turns for position because the tire can slip. Limits must trip before hard end contact and release when backing away. Their brackets are not yet modeled. This usually affects limit hardware/harness, rather than the four main metal parts, unless brackets need new holes in those parts. |

Useful measurement precision: aim for roughly **0.1–0.2 mm readings for the
small front gap, strip thickness, tube OD and purchased fastener stacks**;
roughly **0.5–1 mm for site stations and larger clearances**. These are
practical recording goals, not manufacturing tolerances or a promise that
1 mm uncertainty is acceptable at a nearly touching feature. If clearance is
close, resolve it with a direct fit/template check. A ruler is useful for
layout; a borrowed ordinary caliper helps with the small fits. No micrometer
or custom shaft machining is required for this revision.

## Purchased parts: check on the bench, not on the window

Prefer buying/assembling the stock drivetrain, hinge and U-bolt before
paying for the custom sheets. Supplier nominal CAD was checked; these are
receipt/dry-assembly checks against actual parts:

- **U-bolt N222-422:** current model acceptance is inside width **≥27.9 mm**,
  leg diameter **≤6.5 mm**, leg-center spacing **34.925 ±1 mm** and overall
  length **≤60.5 mm**, with complete nut seating and no old-hardware/tool
  interference. Actual fit around the measured tube still governs. This is
  not the obsolete Walraven blind-stud/depth check.
- **Motor and bearing mounts:** verify **32 mm mounting-hole centers** and
  actual thread depth. With the selected 10/3 mm spacers and 20/14 mm screws,
  modeled insertions are **4.45 mm motor / 5.45 mm bearing mount**. Check the
  actual washer/sheet stack, adequate engagement and non-bottoming screws.
- **Shaft, cartridge, coupling and wheel hub:** dry-fit the stock **6 ×60 mm
  D shaft**; it must insert freely and run without binding. Model coupling
  engagement is **12.5 mm motor / 11 mm axle**, with **1.5 mm between shaft
  ends**. Use the actual assembly to establish **0.10–0.30 mm cold endfloat**;
  do not preload the bearing races to eliminate it. No bearing adhesive.
- **Stock GN237 hinge:** verify exact 50 ×50 type A part, **30 ×30 mm M6
  mounting pattern**, actual countersunk screw seating, nut engagement and
  free hinge travel with the real sheet stacks.
- **Rear entry fitting:** the current S2 base has a **16.5 mm hole** and the
  ASA has **27 mm clearance**. The modeled stack is **4.7498 mm metal +
  1.5 mm seal +3.5 mm nut** on an **11 mm fitting thread**, leaving about
  **1.25 mm nominal projection**. Matching small-quantity conduit/nut/seal
  supply is unresolved; finalize an obtainable fitting and actual stack
  before ordering that hole. M1 does not require the previous ten-wire
  harness. Do not buy incompatible fittings just to preserve this hole.

## Supplier check before payment

Use [the four S2 files and material/process table](sendcutsend/UPLOAD_GUIDE.md).
Ask for sheet-metal service: **S01 0.187-inch 5052, four 90° bends; S02
0.125-inch 304, one 93° bend from flat; S03/S04 0.125-inch 6061 flat cut**.
Confirm accepted bend radii, sequence/access around the short spring return,
and resulting hole positions in the supplier preview. Their accepted bend
development must match the assembled dimensions; a successful STEP upload
alone does not establish this. If any datum changes, regenerate and verify
the source, native CAD and matching exports together before ordering.

**Ordering gate:** settle checks 1–5 and the actual purchased mount/entry
interfaces first. Check 6 can finish during installation if it requires no
changes to the custom parts. Tire traction, spring setting, clamp slip,
current/travel and heat are commissioning tests, not dimensions to invent.
The manual circuit does not resolve the prior motor/tire hot-service limits.
