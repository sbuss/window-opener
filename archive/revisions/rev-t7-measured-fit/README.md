# T7 — measured mounting geometry

[Interactive model](http://127.0.0.1:8787/output/comparison.html) · [Native FreeCAD](cad/transom_hybrid_rev_t7.FCStd) · [SendCutSend ZIP](output/sendcutsend_rev_t7.zip) · [Upload guide](sendcutsend/UPLOAD_GUIDE.md) · [Print ZIP](output/asa_print_rev_t7.zip).

This revision applies the user's 23 October measurements to a new native model, preserving T6 and all earlier files. Pulley diameter is 126 mm, overall width 23.62 mm and groove opening 9.93 mm. The lower C-yoke leg is 4.48 mm thick and 16.51 mm wide, its top is 26.85 mm below the tube centerline, and the collar gap above it is 5.34 mm. Bare tube diameter is 27 mm. Lengths start at the tube-side flared pulley rim; the front contact reference is 25 mm behind that rim, or 36.81 mm behind the pulley midplane. Clear rear tube begins 90 mm behind the rim.

The drive and its metal floor rise 1.3662 mm toward the pulley axis. Front jaws move 5.81 mm toward the rear; the lower jaw drops 1.33 mm and the keeper drops 0.85 mm. The spring slot moves with the front attachment. Rear hanger development changes to suit the measured tube and raised hinge/drive plane. The printed spring opening moves; its old position is closed. Part count, stock hardware and material/thickness selections are unchanged.

Four custom metal parts and two printed service halves remain. Only the two top cover holes are tapped; four underside floor countersinks and four transverse hinge slots remain. S03/S04 retain their flat cutting profiles, with corrected assembly positions. S01/S02 require new cutting/bending files. **The old T6 supplier cart and $99.44 quote do not match this revision.** Obtain a fresh quote from these files.

## Verification

- [Complete check suite](output/check_suite.json): all nine combinations of hinge setup −1/0/+1 mm and spring-slot setup −3/0/+3 mm, plus independent interface/export checks.
- [Nominal geometry and motion](output/geometry_checks.json): exact-solid intersections and sampled release/window poses.
- [Measured interfaces](output/measured_fit_checks.json): native dimensions, jaw seating, U-bolt contact and spring-slot placement.
- [Native/STEP/DXF/STL correspondence](output/export_verification.json).
- [Shaft alignment](output/mount_alignment_checks.json), [fastener seats](output/countersunk_checks.json), [cover removal](output/cover_retention_checks.json), [bend/print screens](output/print_checks.json), [load/heat sensitivity](output/load_checks.json).

The tire's centered overhang is only **0.89 mm per side**. Native keeper-to-collar clearance is **2.165 mm** and front M4 screws project **3.47 mm** beyond the nuts. The rear clamp center is **46.69 mm into the reported clear tube section**. These are nominal digital measurements, not physical grip or runout tests.

Frame/carrier/swivel/linkage geometry and travel endpoints remain inherited photo-derived context. The old swivel-pad obstacle is retained conservatively even though its station conflicts with the reported clear-tube start; the rear mount is beyond that obstacle. The tube is displayed cropped at Z = −210, without an invented cap; the reported approximate 12 inch continuation does not establish a precise endpoint. Tire traction, real wobble/centering, hot duty and actual site travel still need commissioning. The 150°F target is not a certified whole-device rating. Manual M1 remains attended hold-to-run.

## Rebuild

Run the installed FreeCAD Python outside the sandbox with `cad/build_measured.py`, then `python3 build_delivery.py` and `python3 build_review.py`. Run `python3 run_checks.py` for the native/check suite and `python3 verify_delivery.py` for final package/link/hash checks. The build reads immutable T6 native geometry and the versioned measurement record. No older model is overwritten. FreeCAD recovery files stay local.

## Current purchasing update

Use the [current buying list](../../procurement/2026-10-23/BUYING_LIST.md) for
23 October prices, the confirmed 28 mm front flat, 20 ft switch route and matched
conduit. The purchasing interface report checks stock substitutions against this
unchanged model. Custom quote/print geometry remains T7; receipt inspection and
installed commissioning remain required.
