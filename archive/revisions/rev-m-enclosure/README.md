# Rev M — structural enclosure

Rev M replaces the open carriage’s upright hinge cheeks and spring rail with enclosure side walls. A lower tray holds the existing motor clamp and two purchased bearing posts. The right wall carries two stock 3/8 inch clamping pivot mounts; the left wall carries the spring anchor. Front and rear baffles close the ends. A removable stepped 5052 aluminum roof covers the motor and drops lower around the tire. Rev L and earlier models remain unchanged.

This is a six-panel metal assembly: five flat 3.175 mm 6061 panels plus a 1.6002 mm 5052 roof with two opposite 45° bends. Ordinary M4 screws, washers and captured nuts connect the panels. No custom axle standoffs, machined pivot blocks, tapped custom holes or welded joints. The stock motor, tire, coupling,6 mm axle and bearing posts are retained. The roof is nonessential to the primary load path and attaches with four screws; captured nuts must be retained by hand during service. The complete extraction/tilting path around the existing pulley and clamps still needs an assembly-access check; the viewer toggle only shows the intended service state. The cable is routed through a rear top-open notch, with trim and strain-relief selection still pending.

The stepped profile follows the drivetrain rather than enclosing the tallest hinge hardware in a large rectangular box. The hinge mounts and spring stay accessible outside the shield. The complete drive still follows the original housing swivel, with its own 0–8° spring-release motion. A separate powered release actuator is not included.

## Load path and tradeoffs

Pulley contact loads enter the tire, then its hub/axle, the two stock bearing posts, the base, the right structural wall, the two stock pivot mounts, the common shaft, the two fixed eyes and their housing clamps. The motor clamp carries torque reaction and motor weight; the separate bearings carry the wheel contact load. Spring force enters the opposite wall and closes through its base joints and hinge, with the third housing clamp anchoring the other spring end.

The continuous right wall ties the two hinge stations together. This removes the isolated upright cheeks but does not prove stiffness or fatigue life: base-to-wall tab joints, washer pull-through, local panel bending, eye bending and grip on the old painted tube need prototype checks. End baffles and the opposite wall support the enclosure shape, but no unverified monocoque stiffness claim is made. The detachable roof is not relied on to keep the wheel aligned.

The enclosure adds sheet mass and length for end protection. It is intentionally not claimed smaller overall than Rev L. Generated dimensions, custom-sheet mass and conditional equilibrium results are in output/compact_analysis.json and output/build_report.json. Moving mass and CG remain assumptions; compare the 0.8–1.8 kg sensitivity cases, not just the nominal case. The hand-estimated 5 lbf pull is not a measured design load.

## Heat, sunshine, humidity and dust

Use a light metallic finish, with a removable roof shading the motor and deliberate air space above it. Low side slots and gaps beneath the roof at both ends allow passive airflow; they are not a guaranteed cooling system. No fan or foam filter is selected. The large tire port, hinge relief and spring opening prevent a dust-tight seal, and ambient humidity still reaches the bearings. This is a ventilated sun/debris shield, not a sealed or IP-rated enclosure.

The manufacturer's bearing specification is high-carbon steel, so the existing bearings still need a corrosion/service-life check or a verified compatible sealed alternative. The motor/encoder’s actual ambient-temperature limit remains unconfirmed. Do not coat tire contact surfaces or lubricate them. Keep control electronics and the power supply in a separate suitable location; this model encloses the mechanical drive only.

Before automatic operation, log sunroom ambient, shaded enclosure air and motor-case temperatures in the hottest sun exposure while cycling at the intended duty. Check the selected component limits, hot restart, current and runtime cutoffs, endpoint switches, release access and cable motion. Ventilation cannot cool below ambient. Actual ambient maximum, dust accumulation and humidity cycling remain unknown. No thermal protection threshold is invented here.

## Manufacturing and validation limits

Bend development uses SendCutSend’s published .063 inch 5052 K=.42 and effective 90° radius.889 mm as a study assumption. The 45° roof bends, relief shape, dimensional tolerances and flat development require supplier preflight. Cut-only DXFs, flat STEPs, a formed roof STEP and bend_spec.json are provided. See cut-files/README.md. No quote/upload/order has been made.

Clamp selection retains Rev L’s unresolved supply and fit issues: the manufacturer lists CADDY454005 as unavailable while a distributor listing remains. Boss geometry is an envelope, not manufacturer CAD. Actual thread depth, eye running clearance, clamp slip resistance, spring force curve and tire friction are not qualified. The exact original linkage travel and surrounding structure remain photo-derived estimates. A passing sampled CAD check is not a physically proven mechanism.

## Files

- output/comparison.html: preserved Rev L versus Rev M, synchronized views, roof toggle, window motion and release.
- cad/transom_enclosure_rev_m.FCStd and .step: native assembly and exchange model.
- cad/build_enclosure.py and parameters.json: authoritative generated geometry; imports preserved vendor/Rev I data read-only.
- cut-files/: six profiles, formed roof, bend specification and manifest.
- parts_list.csv and PARTS_LIST.md: linked mechanical parts list; selection-only links marked explicitly.
- cad/verify_enclosure.py: native/STEP identity, independent DXF reconstruction and sampled nominal/release/site interference checks.
- research/analyze_enclosure.py: assumed-load equilibrium and envelope comparison; not FEA.
- research/sources.md: supplier and environmental research.

Use installed FreeCAD Python for build/verification, and NumPy/Pillow Python for analysis/render. Preserve any native GUI edits before regenerating. Review output/verification.json for the actual validation result; manufacturing_release and physical_validation remain false.

Verified delivery: 134 native shapes, 280 assembly STEP solids, 5,906 nominal changed-part pair checks, nine release samples and 45 combined site/release poses pass. Six DXF/flat STEP round trips pass. Overall hardware bounds are approximately 125 ×149 ×228 mm; custom sheet mass is approximately 448 g.
