# T17.1 — open wheel end

T17.1 removes the complete transverse top rail at the wheel end, including its plastic sensor pad. The pickup now bonds directly to the existing upper steel bracket on a small1.6mm neutral-cure electronics-RTV bed. The same eight magnets move from50.7mm to58.5mm radius;the nominal4.3mm axial sensing gap and eight pulses per revolution remain. No extra printed part,metal bracket or fastener is added. Only01_chassis.stl changes;the other three print files are byte-identical to T17.

T17 is preserved in commit07f7eea;T16.1 also remains preserved. This revision removes both tall ASA spring posts and their captive-nut ceilings. The spring now pulls a purchased steel bracket directly against a purchased metal bearing clamp. The lid remains a loose, nonstructural 3mm panel.

## Purchased parts and alignment

- goBILDA **1401-0043-0032**, 32mm two-side/two-post clamp, **$8.99**. Manufacturer STEP used, including the closing screw. Replaces1400-0032-0032 at the same catalog price. The supplier explicitly lists this clamp as related/compatible with retained1614-0016-0006 dual-bearing cartridge.
- goBILDA **1137-0002-0001**, zinc-plated steel T-grid bracket, **$4.49 per pair**. Use both2.5mm plates, stacked flat. Shorten each stem with one straight cut19mm beyond the mounting-hole row;deburr/protect the cut steel edge. The mounting screws and spring bolt use existing factory holes. No custom drilling or CNC anchor.
- Two **M4×10 button screws**,4.5mm nominal female-thread engagement through the5mm steel stack plus0.5mm head washers;stock clamp modeled core-end reserve at least1mm before tolerances. No upper spacers.
- Two **1502-0006-0050** 5mm floor spacers, **$1.94/4**, each with a retained0.5mm M4 washer. These replace the old3mm floor spacers. Lower M4×20 screws give4.5mm nominal thread engagement;1mm load-spreading washers are recessed into the underside of the10mm floor.
- One **M3×50 socket screw** replaces M3×45;retained spring,guide and locknut. Lower washer changes to DIN433 M3,6mm OD×0.5mm. The two upper7mm spring-seat washers remain.
- Original **2101-0006-0060 60mm D shaft**,1614 cartridge,6–6 flexible coupling,2mm front race spacer and4mm rear race spacer remain;add one stock0.25mm6ID×9OD shim ahead of the front spacer. No longer shaft needed.

The clamp’s mounting row isZ=−32.31mm. The cartridge is clamped2.5mm forward of that row, fully within its16mm body with1.5mm nominal edge margin. Its two bearing centers areZ=−35.31/−24.31mm. Wheel/Nub move0.25mm forward, with a matching stock2807-0609-0250 shim behind the Nub. Overhang is24.56mm versus24.20mm previously. Coupling/motor move only0.06mm rearward. Axle insertion in coupling is10.94mm;shaft-end gap1.56mm;motor engagement12.5mm. The Nub and its four wheel screws move together with the wheel.

The yoke capture and upper spring position remain unchanged within the measured28mm straight land. The centered spring axis isZ=−16.31mm and falls on the steel bracket’s factory center hole16mm ahead of the clamp row. The steel eye deflection screen is0.071mm at140N,without composite credit. Set spring loaded length approximately8.12mm;do not adjust until coil-bound. Nominal front/rear axle gaps are0.11/0.10mm. Set actual measured endplay0.15–0.30mm during assembly;the clamping coupling/Nub allow adjustment rather than demanding a precision machined spacer stack.

## Loads and torque

`output/load_screen.json` contains the reproducible calculation and explicit material assumptions. It uses the user’s3L **differential** opening load:29.42N traction,0.747Nm at the50.8mm friction wheel. The equal1L per-side rope tension is not added to turning force. Motor, tire and opening speed are unchanged.

The axial spring force goes through the M3 tie,nut,steel plates,metal bearing clamp,dual bearings,shaft and tire. It does not pass through the lid or printed front posts. The shaft still sees cantilever bending;using the cartridge’s axial adjustment keeps its overhang essentially unchanged. The two side-by-side M4 mount screws and chassis sidewalls carry motor reaction torque and lateral roll. The clamp’s supplied closing screw completes its split-frame roll-load path and must be installed/tightened.

The ASA floor **remains structural**:residual spring/wheel pitch moment reaches the rear hinge through the lower clamp joint and floor. The calculation includes this path,washer pressure and floor bending. It does not claim that the whole assembly is metal-supported.

The full-stall case uses54.05N tire traction from1.373Nm/25.4mm,not the lower29.42N measured breakaway force. The calculation includes yaw about the vertical axis,lower-screw shear/bending and printed-hole bearing. A1.5mm heel sensitivity and half-annulus washer contact produce about14.9MPa local pressure;that is reported as an unverified hot-ASA contact capacity,not a passed pressure gate. The motor clamp,coupling grip and rear hinge reactions are included.

The steel calculation includes every perforation in sampled CAD sections,70/30 load sharing between independent2.5mm plies,and no bonded5mm composite credit. Shaft calculation includes the D-flat product of inertia,11mm bearing span,combined bending and full motor stall torque. The peak screen reaches approximately448N front-bearing reaction,0.095mm elastic shaft deflection and313MPa required shaft proof strength with a1.5 static factor. These are demand calculations,not published supplier ratings.

**Validation limit:**the selected suppliers do not publish shaft grade/proof strength,bearing load capacity,clamp holding torque or hot ASA creep data. The numerical screens use stated assumptions;they do not establish fatigue life or guarantee these undocumented capacities. This remains a powered prototype requiring the physical checks below. There are no new hidden site measurements in the revised front anchor;retained linkage/switch endpoint angles remain unmeasured.

## Assembly and commissioning

1. Print the four files in `print/window_opener_ASA_for_printer.zip`;use the supplied orientation and friend’s ASA profile. The ZIP contains four STLs and one short README. Reuse the lid and collar prints if already printed;the chassis changes.
2. Cut/deburr the two stock steel stems to the matching `procurement/anchor_trimmed.step`. Mount them flat together directly on the stock clamp. Check actual thread depth before tightening M4×10 screws. The two retained0.5mm head washers give at least1mm modeled core-end reserve;usable full tap depth is not specified by the supplier,so confirm screw insertion by hand and at least4mm usable threads before clamping. The native audit measures over3.3mm reserve to the modeled cylindrical-core ends;that is separate from usable full tap depth.
3. Clamp the bearing cartridge at the dimensioned station;install unchanged shaft,coupling,spacers and Nub. Set endplay with a feeler gauge and confirm free rotation,not bearing preload. Check the clamp’s1.5mm edge margin and screw-head/tool access.
4. Install M3×50,guide,spring and washers. Set approximately8.12mm spring length at neutral. Verify clearance to the tire,magnet sweep and bearing throughout the permitted release. Check at least7.26mm spring length at the tighter end and never run against solid height6.875mm.
5. Set the Hall body upright at the steel bracket tip,with its flat sensing face toward the magnets. Use a small cured bed of electronics-grade neutral-cure silicone,such as MG1035,approximately1.6mm thick. Route the three insulated leads behind the body before turning upward/sideways;strain-relieve them to the metal. Allow the adhesive to cure before testing. Install the eight magnets on the58.5mm circle and check eight clean pulses per revolution with the sensor on the actual steel bracket before unattended operation.
6. With the motor off,briefly load the metal anchor to140N and measure eye deflection<=0.30mm and residual set<=0.10mm after unloading,then inspect clamp slip,shaft runout and free rotation. Start powered tests current-limited. Verify both endpoint switches and physical STOP before unattended motion.
7. At the hottest expected condition,inspect floor washer embedding,creep,preload loss and grip after a sustained parked preload. Confirm traction at the measured opening breakaway. Lower preload if possible while preserving reliable grip;dust and surface condition affect friction.

## Reproduction

Run the bundled FreeCAD Python with `cad/build.py`,then `research/verify_exports.py --printed-housing revisions/rev-t17-bearing-spring`,`reuse_load_sections.py` (or recompute with `engineering_sections.py`),`calculate_loads.py`,`check_motion.py`,`audit_prints.py`,`package.py` and `verify_delivery.py`. CAD generation refuses to overwrite changed native files;T16 source hashes are guarded. `output/export_verification.json`,`motion_checks.json` and `print_constraints.json` bind their findings to the native revision. Viewer meshes retain all source triangles;no aggressive decimation.
