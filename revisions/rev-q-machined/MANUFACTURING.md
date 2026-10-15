# Q15 direct-drop machining and inspection package

**Comparison prototype; not released for fabrication or hot operation.** The original vertical gear-tube yoke and one stock rear tube clamp support the drive. Their short local drops connect directly to the existing housing pivots; there is no connecting bridge. The rear clamp stays atZ=-155. Q13 is preserved in Git and `reference/`.

Six custom pieces are included:

- **Q01_body, 6061-T6:** moving housing with unchanged geometry, bearing saddle, motor pedestals, sidewall pivots and cable entries.
- **Q02_cover, 6061-T6:** 3 mm cover, eased exposed edges and countersinks. Rear web opening starts atZ=-156.5 instead of-152.5,retaining its far endZ=-123.5 and R3corners,so the thicker rear web clears through release motion.
- **Q03_front_drop, 6061-T6:** 6mm lower jaw,short pivot/stop web and integral direct spring-hole plate.
- **Q04_axle, certified 17-4PH H1025:** unchanged precision axle and radiused D-flat.
- **Q05_keeper, 4 mm 6061-T6:** 56 × 22 mm plain upper jaw,now above the old lower leg; STEP and millimetre DXF. Order once by either route.
- **Q06_rear_drop, 6061-T6:** short clamp-mounted rear pivot/spring/stop support, adjustable bolt seat/socket relief and integral direct spring-hole plate.

[Q15_INTERFACE_CONTROL.md](Q15_INTERFACE_CONTROL.md) controls fits, materials, datums and assembly. The quotes and finished references differ only by 0.1 mm radial finishing stock in Q01's two pivot pilots. Thread forms are omitted: major-diameter STEP holes are not tap-drill instructions. Follow the manifest thread axes and usable lengths. Q03 and Q06 each carry one M5 pivot thread; Q03 has twoØ4.8 clip clearance holes;stock nuts replace tapped clip wings. Q06 uses a 48×29mm foot and web with integral smooth root haunches.

Retain the common 19.010–19.021 mm bearing bore, front locating/rear floating bearing, 8H7 pivot housings and matched shoulder registers. Inspect the independent drops against the assembled housing axis after clamp clocking, lateral seat adjustment and selected stock shim. Use fully seated pivots with free motion; do not force misalignment with screw torque. Clamp and shim faces must seat, the bolt head must span its offset clearance hole, and screw insertion/tip reserve must be rechecked for the selected shim stack. The nominal model has one 0.5 mm shim.

Deburr and ease new exposed edges. Keep precision and mating faces uncoated. The two small drops are separate setups; reduced aluminum mass is not a supplier price quote. The ZIP contains six quote STEP files, Q05 DXF, manifest, interface specification and fit audit. Actual local gap/thickness, rear band station, joint grip, strength, full site travel and hot-operation acceptance remain required.

Q15 deletes all fork slots and spring pins. Machine one4.50±0.05mm hook hole per short plate:two on Q01,one on Q03,one on Q06. Local lip2.00±0.05 thick,minimum boreØ4.50±0.05 at mid-plane,R3.40±0.10 axial bore profile and R0.20±0.05 terminal rim blends,12mm gross width,2.25nominal mid-plane edge ligament,3mm roots. Deburr and inspect free hook insertion/motion. Contoured bores require access from both faces and supplier approval of ball-end interpolation or equivalent process;no narrow3.6mm fork slot remains. No coating on precision fits or hook-contact edges.

Use MISUMI AUS10-50 stainless springs with180degree coplanar hooks;do not substitute90degree BUSS. Check>=2.30mm actual hook admission for the2.00±0.05mm lips,>=7.4mm hookID,and free rocking. Catalog rate/initial tension are reference values;verify actual force/traction before service. No hand-forming of tempered ends is permitted. No physical heat or fatigue qualification is claimed.

Q15 keeps the MISUMI AUS10-50 spring and83 modeled component groups. Its hook opening is not tolerance-dimensioned in the catalog;inspect>=2.30mm before machining acceptance. A deeper straight cylindrical drill hole does not implement the supplied contoured bearing seat. The R3.4 profile follows the hook curvature with clearance,not a certified full-area contact or wear rating.

## Spring-seat machining strategy — 2026-10-15

The 2.00±0.05 mm dimension is the local bearing-lip thickness, not a long unsupported pin. Each lip is nominally 12 mm wide and extends 7.7 mm from the 3 mm root transition to its free tip (3.2 mm root-to-hole-centre plus 4.5 mm centre-to-tip). Its nominal projection/thickness ratio is 3.85; using minimum thickness gives 3.95. The Ø4.5 mm bore and radiused perimeter reduce the section locally, so this ratio is a gross geometry screen, not a machining load rating. The mid-plane edge ligament is 2.25 mm nominal; rim blends reduce it at the faces.

**Shop process requirements:**

- Rough the surrounding bulk while leaving the spring tabs supported and locally oversized. Complete heavy stock removal before finishing the thin lips.
- Use light, controlled finishing cuts. Select the order on opposing faces to retain stiffness; do not finish one face completely and then apply heavy cuts to the unsupported other face. The shop controls the actual toolpath, feeds and speeds.
- Use backing or temporary stock support where the chosen setup needs it. Remove temporary support only after the relevant finishing operations. Do not clamp or lever directly on the finished spring lip.
- Review cutter, neck and holder clearance to both sides of each shaped bore, especially the two tabs inside Q01. The axial bore profile is not a straight drilled hole. Top access to the open tub alone does not prove access along the bore axis. Indexed/5-axis or suitable undercut tooling may be needed; the prior ball-end-interpolation suggestion is conditional on a verified collision-free tool path. Supplier approval of the actual setup is required before quoting this feature as routine machining.
- After release from the fixture, inspect lip thickness/profile, burr-free rounded rims, permanent set and visible cracks. Reject a bent or cracked tab; do not straighten it and accept it as meeting the drawing. Preserve the specified hook admission and free-rocking checks.

**Assessment:** 2 mm is a reasonable local aluminum milling thickness, and this short, wide geometry does not justify increasing thickness solely to prevent machining breakage. Thickness alone does not guarantee machining yield. Tool access, support and cutting sequence remain shop process decisions. Existing spring-service stress calculations do not establish permissible milling forces. No physical cutting trial, CAM/holder simulation or supplier manufacturability sign-off is claimed.

Basis, checked 2026-10-15: [Xometry thin-wall guidance](https://www.xometry.com/resources/machining/cnc-machining-thin-walls/) gives approximately 0.794 mm as a general starting minimum and 10:1 as a cost-oriented height/thickness guide, with geometry/support qualifications. [Protolabs Network design tips](https://www.hubs.com/knowledge-base/reducing-cnc-machining-costs-design-tips/) recommend metal walls above 0.8 mm and light passes for thin sections. These are general screens, not acceptance of this part. [Autodesk's thin-wall CAM guidance](https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID5B207B66-BFB4-43B7-BD30-E235B8A0E859.htm) explains how machining order can cause wall breakage and how depth ordering can help. Neither vendor has received or approved these parts.

## Q15 web roots — machine the full structural transitions

Q03 and Q06 have integral circular root fillets on both pivot-web faces. Rear:web6.175mm,R6fillets,21mm root and48mm foot. Front:web5.175mm,R3fillets,25mm root width. Q15 replaces Q14's elliptical transitions with standard constant-radius geometry. Keep socket relief and all controlled pivot/stop/spring seats clear. Supplier tool/holder access still needs acceptance.

The local root audit now excludes the separate spring tab. The old54.44mm² broad-plane check included36mm² of spring-tab material and did not qualify web-root strength. See output/root_section_checks.json for current local-section sensitivity and its stated assumptions. No supplier acceptance,hot strength or physical fatigue result is implied.

Q15 adds3mm to the rear web's back and2mm to the front web's back.Ø11mm stop-head reliefs end at each original web datum,so head seating and screw stacks stay unchanged. Cut the motor and socket reliefs through the added stock;do not fill a clearance while blending the root. Root-load analysis includes the offset to the moving bushing/stop interface and separate150N force-vector sensitivities at each point. It does not apply the load at the fixed threaded seat.

## SendCutSend service boundary

Read SENDCUTSEND_FEASIBILITY.md before treating any export as an order file. Standard service tolerances do not establish the specified precision bearing/register/axis fits. These exports are not a complete near-net revision. The gland thread pitch,spring-seat access and shape,wall machining stiffness and separate precision axle need the stated fabrication route. No supplier has accepted this geometry.
