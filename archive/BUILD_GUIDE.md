> Current release: [T9 model and validation](CURRENT_MODEL.md), [buying list](PARTS_TO_BUY.md), [M4 maintained controls](controls/manual-m4/README.md). The earlier guide below is historical.

# Motorized transom window - Rev A prototype

Prepared September 12, 2026, from your nine photos and follow-up notes.

**Recommended first build:** a 12 V reversible gearmotor driving a small roller against the bottom of the existing pulley. A spring-loaded metal arm maintains contact. Remove the manual rope during powered operation. Two switches operated by the actual window linkage stop motion at each end. One small printed roller is required; the brackets are cut and drilled from aluminum stock.

**This is a dimensioned, measurement-dependent prototype, not a fabrication-released installation.** The photos support a roughly 4-3/4 inch pulley; they do not establish operating force, precise rim spacing, mounting geometry, or safe linkage travel. The CAD includes adjustable assumptions and simplified purchased-part envelopes. Buy the motor only after the pull test below; fabricate the mounting adapter only after measuring the fixed bracket. No structural load test or physical fit test has been performed.

## Files

- `cad/transom_drive.FCStd`: FreeCAD assembly, separate named components.
- `cad/transom_drive.step`: exchange-format CAD for other CAD programs; the optional site-trim guard is in FCStd/viewer only.
- `cad/parameters.json` and `cad/build_model.py`: editable dimensions and regenerating source.
- `stl/roller_ASA_or_nylon.stl`: the one printed component, placed flat on the bed.
- `cad/roller.step`: solid roller for editing or machining.
- `drawings/`: individual plate STEP files are under `cad/`; dimension schedules and 1:1 SVG/DXF profiles are here.
- `output/model_viewer.html`: offline orbit/explode viewer; purchased and existing parts can be hidden.
- `parts_list.csv`: quantities, price basis, supplier links and buying notes.
- `controls/`: wiring and a smart-control implementation specification, plus a Home Assistant automation template. Device firmware is not supplied or flashed.

## Shopping budget and cheapest buying strategy

The all-new manual build is **$156.05 estimated**: $102.05 in observed listed prices plus $54 in allowances. The smart components add **$23.80**, for **$179.85 estimated**. Prices were checked September 12, 2026. Tax, freight, tools, outsourced fabrication/printing, and major site-mount changes are excluded. This is not a guaranteed delivered-price cart.

Reuse a suitable listed 12 V regulated adapter and aluminum offcuts to save about $44. Buy electronics together, compare combined carts at Adafruit and DigiKey, and obtain generic fasteners locally rather than buying separate online packs. The $0.65 tires are cheap parts but not cheap if shipped alone: compare the Global O-Ring listing with McMaster 9396K83 in your hardware order. Generic KFL08 bearings have a USD allowance, not a verified USD quote; Olimex lists them at EUR1.30 each, but international postage may erase the savings. Home Depot is useful for stock and the trial spring; it does not provide the most suitable small gearmotor/controller pair found here.

The $15.58 motor is the lowest-priced documented motor found in this search that plausibly meets this light-load design. The $38.95 Pololu 150:1 alternative is better documented but faster and has a higher stall-current requirement; it is not a drop-in electrical substitute. The proposed small motor must be checked against your pull measurement. Do not buy an oversized motor solely for its stall-torque advertisement. [Pololu comparison](https://www.pololu.com/product/2829/pictures).

## What the photos establish

The large pulley appears to drive a threaded operator connected to the shared window linkage. The screw and tube remain in place. Your heavily lubricated operator currently moves with moderate effort, the mounting threads are seized, and a full trip takes more than a dozen pulley rotations. One motor therefore moves several linked window sections; check every sash at both endpoints.

The OD is approximately 120 mm (4-3/4 inch nominal in CAD). Perspective and ruler placement prevent a precise reading. The approximately 25 mm pulley width, 21 mm rim-center spacing, 75 mm linkage travel, and all new-bracket offsets are **assumptions**, not measurements. The CAD's screw and limit positions illustrate the arrangement, not the measured stroke. The existing rope is omitted at your request.

## Mechanical arrangement

The roller sits below the large pulley with parallel shafts. Two silicone O-rings on a grooved drum contact its two rim edges. Their spacing is adjustable in the model. This avoids relying on an exact groove profile; a different pulley width only requires regenerating the small roller. Do not let lithium grease reach either contact track. Clean only those tracks with a material-compatible method and remove loose debris; retain lubrication on the screw.

Two KFL08 bearings support an 8 mm shaft on opposite sides of the roller. A flexible 6-to-8 mm coupling connects the shaft to the motor. The bearing flanges bolt to two 1/8 inch aluminum cheeks. Four metal spacers support the motor face plate. This keeps spring radial loading out of the gearbox shaft. KFL08 variants and coupling lengths vary: measure the delivered parts before cutting spacers.

The cheeks swing on an M8 pivot in a fixed metal cradle. A rear-mounted extension spring pulls the arm toward the pulley. Its anchor must be adjustable; the shown coil is a routing illustration. Use metal spacers and locknuts, and shim the pivot so it swings freely without side play. Do not tighten the moving cheeks rigidly against the fixed bracket. Add a retaining lanyard to the spring and an independent tether from the overhead assembly to sound fixed structure.

Provide a hook or removable pin to retain the arm swung down when disengaged, and physically disconnect motor power before releasing the spring. Do not force the pulley by hand with the roller engaged. Store the rope for use after disengaging the roller. Confirm the existing mechanism holds the windows stationary when power and friction drive are removed; do not assume it is self-locking.

Mount the fixed base to the **stationary operator support**, using a site-fitted clamp/backing plate or verified free holes. The four CAD slots are an adapter interface, not permission to drill the glazing frame. Do not rely on the thin pulley rope keeper, glazing beads, glass, or the moving linkage for the motor mount. The two backing straps in CAD are conceptual; their bolt locations must actually straddle the chosen support or align with measured holes. Seized screws need not be removed for the friction concept.

The model has a site-trim guard envelope. Make a removable sheet-metal or polycarbonate cover around the pulley/roller nip, exposed coupling and shaft ends; complete its edges and fasteners after a fit check. The guard is not a validated finger-access design. Keep electronics enclosed away from condensation, and keep moving leads restrained with a flex loop.

## Motor sizing: the important measurement

Before removing the rope, pull it with a luggage or fish scale. Measure the peak force to start movement and the highest force through **both** directions, especially just before fully closed. Keep the other rope run only lightly tensioned; if both runs are loaded, torque depends on their tension difference. Do not include pulling against a hard mechanical stop. Record force in pounds-force or newtons, not pounds of window weight.

For a conservative estimate, treat rope and driven rim radii as equal. With a 51.52 mm roller, motor torque is approximately pull force x 0.02576 m. Apply a 1.5 sizing margin. The proposed E-S Motor 37SG-3530-168.75K-EN is listed at 0.847 N m rated torque, 23 rpm rated speed, 0.48 A rated current and 1.6 A stall current at 12 V. Its stall torque is not its working torque. [Motor listing](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-30rpm).

| Peak rope pull | Motor torque with 1.5 margin | Starting contact-force estimate* | Decision |
|---|---:|---:|---|
| 2 lbf / 8.9 N | 0.34 N m | 22 N / 5 lbf | Promising |
| 3 lbf / 13.3 N | 0.52 N m | 33 N / 7.5 lbf | Promising |
| 5 lbf / 22.2 N | 0.86 N m | 56 N / 12.5 lbf | At the motor limit; choose more margin |
| 8 lbf / 35.6 N | 1.37 N m | 89 N / 20 lbf | Re-size or repair/replace operator |

*Contact force assumes a dry coefficient of friction of 0.6 and a 1.5 traction margin: N = 1.5 F / 0.6. These are engineering assumptions to test, not measured friction data. Worn narrow rims may slip or damage the tires. If this needs excessive spring pressure, stop and change the drive approach instead of continually tightening it.

The nominal arm has a 90 mm pivot-to-roller distance and a spring attachment 45 mm from the pivot. The angled spring gives about 0.47 N of contact force for each 1 N of spring tension, before gravity. Thus 33 N contact needs approximately 70 N (16 lbf) spring tension, plus any gravity contribution. Installed orientation, motor weight and center of gravity matter. Measure actual pull-off force at the roller with a scale. The Home Depot spring is a cheap **test candidate**; its working-load label is not its spring rate. Buy a specified-rate spring if the candidate cannot reach the measured preload over a small, usable adjustment range.

The pulley runs around 9.8 rpm at the motor's rated speed, or 12.8 rpm unloaded. Twelve pulley turns therefore take roughly 73 seconds loaded; fifteen take roughly 92 seconds, before slip. Exact turn count is unnecessary for physical limits. Time several full trips to set the backup timeout.

## Fabrication and assembly

1. Confirm fit and load first. Measure OD, rim-center spacing, rim condition, and space below and on both sides of the pulley. The assembly extends approximately 150 mm toward the motor side from the pulley plane. Check it throughout window travel. Make a cardboard bracket mockup before cutting metal.
2. Update `cad/parameters.json`; run `cad/build_model.py` using FreeCAD Python. Local command: `/Applications/FreeCAD.app/Contents/Resources/bin/python cad/build_model.py`. The properties in FCStd document the exported values; editing those properties alone does not regenerate geometry.

   The JSON contains main fit dimensions, including pulley diameter and rim spacing. Cheek spacing and several component offsets remain fixed in the Python source. Changes to thickness, axial spacing or purchased hardware require coordinating the generator and spacer schedule; this is not an assembly solver that automatically resizes every fastener.
3. Cut two 130 x 50.8 mm arm cheeks, one 210 x 50.8 mm base, one 100 x 50.8 mm outer pivot plate, and one 50.8 mm square motor plate from 3.175 mm aluminum. These consume about 621 mm of a 914 mm bar, leaving stock for straps and tabs, before saw kerf. The large center hole in each cheek provides clearance; the purchased flange bearing carries the shaft. Deburr all edges.
4. Print the roller once in ASA or appropriate nylon, with the shaft vertical, at least six perimeters and solid material around the bore/nut pockets. Avoid PLA in the sunroom. Final bore may need reaming. The model has two M4 captive-nut slots and radial screw bores. Insert nuts from the bottom face; use two M4 x 20 screws on opposing shaft flats. The printed hub is a prototype: proof-test transmission at required working torque and check creep before overhead service. If it creeps, use a machined roller/hub rather than overtightening plastic.
5. Fit two AS568-224 silicone O-rings. Their catalog ID is 44.04 mm and section 3.53 mm; the modeled groove root is 44.5 mm. Installed OD is approximately 51.5 mm. They must be securely seated and aligned with the actual rims. [O-ring dimensions and price](https://www.globaloring.com/product/s70224/).
6. Assemble the shaft, bearings, coupling and motor coaxially. Do not pull a misaligned bearing into place with bolts. Set-screw collars in the purchased bearing inserts locate the shaft; verify your bearings actually include this feature, otherwise add two 8 mm collars. Leave a small axial clearance, not bearing preload. Motor face screws must enter the gearbox no more than 3 mm.
7. Mount the arm and spring with power disconnected. Start with minimum preload and gradually increase only enough to drive both ways. Check rim runout, spring retention, coupling clearance, release access and mount flex.
8. Put one limit at each **actual linkage endpoint**. Prefer separate fixed brackets and a clamped flag on a nonrotating moving link or sash. Do not trigger limits from motor revolutions or a single cam on the many-turn pulley. A switch must remain held open at the limit even with small coast/overtravel; do not let a flag pass completely over it and re-enable the motor. Both switches must trip before screw bottoming, linkage binding or harmful sash compression.
9. Wire and test the controls with the motor decoupled first. Then test with the window under observation. Add the guard and overhead tether before normal use.

## Controls and protection

The least expensive manual version uses the DRV8871 motor driver, a 5 V buck converter and two momentary buttons. Each normally-closed limit switch is wired **in series with its corresponding driver's direction input**, with a 1 kilohm pull-down at the driver input. Releasing a button or opening its limit drops that direction input low; the opposite direction remains available. These are logic-level switches, not motor-current interrupters. The specified SS-01GL2 is the low-current contact version. See the wiring drawing for the exact connections.

This avoids reversing motor current through miniature switch contacts. Use 18-22 AWG appropriately sized motor wiring, strain relief, a fused 12 V supply and a reachable master motor-power disconnect. A 2 A fuse is an initial short-circuit/wiring choice for the proposed 1.6 A stall motor, not a reliable stall cutout. Confirm fuse type against measured starts. Add 100 nF across the motor and local bulk capacitance at the driver. A single ordinary diode across a reversing motor is incorrect; this H-bridge handles recirculation. [Driver specifications](https://www.adafruit.com/product/3190).

The manual version is **hold-to-run, supervised**. Limits address end-of-travel, not a jam halfway through a trip. Release immediately if the window stops moving. For unattended use, add the current sensor and local controller, implement a latched overload fault plus maximum run time, and commission these protections. The driver's factory approximately 2 A regulation does not protect a 1.6 A stall motor from sustained stall. Its chip thermal protection protects the driver, not the window or motor.

For a smart version, replace the button-to-driver source with ESP32 outputs; keep the same hardwired limit chain. Reuse the buttons as controller inputs and retain the master power disconnect as physical STOP. Do not parallel a 5 V manual source onto an ESP32 output. The smart-control specification explains how the controller monitors the signal **after** each limit, handles startup and timeout, and refuses automatic retries after a fault. Firmware still needs implementation and hardware commissioning; the Home Assistant file assumes that controller contract.

## Smart home: Google Home and your Home Assistant kit

Set up your existing Home Assistant kit, then use ESPHome on the small Wi-Fi controller. Home Assistant can expose a cover named `Sunroom transom`, and can bridge it to Google Assistant. Home Assistant Cloud is the easier Google connection but requires a subscription; Google's manual integration is an alternative. Local temperature operation itself requires neither that subscription nor Google. [Google integration](https://www.home-assistant.io/integrations/google_assistant/).

Use a shaded room-air sensor at occupied height, away from the hot roof, direct sun and motor. Open when room temperature stays **above 75 F (23.89 C) for two minutes**. Close when it stays **below 70 F (21.11 C) for two minutes**. Between those values, retain the last position. Limit changes to one automatic start command per ten minutes. Provide an Auto enable switch and a latched Fault indicator; turn Auto off on restart until the state is checked. Stale/unavailable temperature, motor overload, timeout or loss of controller communications must inhibit new automatic movement. No automatic retry after a jam.

Temperature-only opening can admit rain and can heat the room when outdoor air is hotter. Before unattended operation, decide whether to add rain, wind and outdoor-temperature permissions; for now this package leaves Auto off by default. Current limiting and friction slip are not certified obstruction protection. Keep people, pets and objects out of the linked sash closing zones, including the sections away from the motor.

## Could a replacement actuator be cheaper?

Possibly. It eliminates the roller, bearings and spring, and many actuators have internal end limits. It requires confirmed retracted/extended pin-to-pin distances, stroke, force, structural mounting and a way to disconnect the old operator. First inspect the accessible linkage pivot/clevis bolt visible in the photos: a fabricator may be able to disconnect that joint while leaving the seized support screws alone. Support the windows before loosening any load-bearing connection. Do not drive the old fixed screw mechanism and a new actuator against each other.

The Progressive PA-MC2 family starts at $79.99 and offers different strokes and forces. A low-cost VEVOR 6 inch unit is another candidate, but its advertised 1000 N force and power needs are substantially different. Neither is a selected drop-in part. Do not order by stroke alone or assume built-in limits coincide with your window's limits. Given the frozen hardware and missing force/pin measurements, the friction retrofit is the better reversible first investigation; it is not guaranteed to be the cheapest installed solution. [Progressive options](https://www.progressiveautomations.com/pages/micro-linear-actuators), [VEVOR candidate](https://www.vevor.com/linear-actuators-c_11633/vevor-linear-actuator-12v-6inch-0-55-s-high-speed-220lbs-1000n-ip54-protection-p_010576478447).

## Before fabrication release

Record: maximum rope pull in both directions; actual pulley OD and rim-center spacing; minimum mounting clearances; solid fixed-support dimensions and usable holes/edges; actual motor pilot/coupling/bearing dimensions; safe fully-open and fully-closed positions for every sash; and trip times. These determine the final roller, spring, motor and mount. Exact pulley turns are optional.

Commission in sequence: unloaded driver directions; each hardwired limit with the command held; reverse-away from each limit; all-sash travel and switch overtravel; minimum traction preload; normal motor current; brief controlled overload response; timeout with roller disengaged; loss of Wi-Fi/controller reboot; manual disconnect and release. Perform obstruction tests with a compliant test piece and active supervision, never a hand. Keep Auto disabled until the local fault and timeout behavior are demonstrated.
