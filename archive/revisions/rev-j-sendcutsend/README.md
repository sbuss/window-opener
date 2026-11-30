# Rev J — custom-cut carriage

This revision turns the stock tray and hinge-block stack into four flat aluminum plates. It preserves the Rev I motor, two roller bearings, tire, shaft, housing clamps, hinge position, spring attachment coordinates and housing-following motion. Rev I remains untouched, including its native model and exports.

- [Old vs new interactive comparison](output/comparison.html) — synchronized orbit, zoom and motion
- [Same-scale CAD comparison](output/comparison.png)
- [Flat-part layout](output/cut_layout.png)
- [New FreeCAD assembly](cad/transom_custom_rev_j.FCStd) and [assembly STEP](cad/transom_custom_rev_j.step)
- [Manufacturing files and instructions](cut-files/README.md)
- [Revised mechanical parts list](PARTS_LIST.md)
- [Verification results](output/verification.json)
- [Preserved Rev I](../rev-i-load-path/README.md)

## What changed

| | Rev I / stock | Rev J / custom cut |
|---|---|---|
| Motor support | 192 mm perforated channel | 189 mm shaped base plate with only needed holes and slots |
| Hinge support | Two separate 40 mm square blocks attached to channel wall | Two identical full-length cheek plates, bolted face-to-face |
| Spring attachment | Opposite channel wall | Low contoured side rail |
| Fabrication | Purchased metal parts only | Three unique laser-cut profiles, four plates total |
| Joining | Stock hole grid and stacked brackets | Broad locating tabs, four captured-nut joints, retained stock pivot mounts |
| Hinge support spacing | 64 mm | 64 mm |
| Drive and old-window pivots | Existing layout | Identical coordinates and motion |

All new plates use 3.175 mm (1/8-inch) 6061-T6 aluminum. The two hinge cheeks stack to 6.35 mm. These are separate bolted layers; their stiffness is **not** assumed equal to a bonded or monolithic 6.35 mm plate. The base is wider locally to make room for joints, and the overall mechanism envelope remains largely determined by the motor, wheel and existing hinge. This is a cleaner custom support, not a claim of a dramatically smaller mechanism or lower weight/cost.

The flat-cut approach avoids bending, welding, tapping and hand-drilled holes. A bent chassis could reduce the plate count, but would introduce bend allowances and interference near the lower pivot screws. This revision keeps the established drive geometry and makes the manufacturing change directly reviewable.

## Load path and assembly

The tire load enters the two existing bearing posts, passes through the base, into the paired hinge cheeks, and through the two existing pivot mounts to the common shaft and housing clamps. Tabs locate the plates and transfer shear by contact; the four vertical M4 bolts and large washers clamp the shoulders against the base. The low opposite rail carries the spring anchor. The two widely separated hinge stations remain in place to resist rocking.

The four plate-joint bolts engage ordinary 7 mm across-flats, 3.2 mm-thick M4 nuts captured in 7.5 × 3.6 mm pockets. Assemble the nuts from the side before fitting surrounding hardware. Large 12 mm washers bridge the base slots. Hinge joints use M4×25 bolts; spring-side joints use M4×20 bolts. Use removable threadlocker on these plain-nut joints. Do not substitute taller nylon-insert nuts into the pockets. Retained component mounting screws are detailed in the parts list.

The double-cheek slot is 6.85 mm wide; single-sheet slots are 3.675 mm wide. Both give 0.50 mm nominal total width clearance. Tabs extend 3.0 mm into the 3.175 mm base, leaving nominal 0.175 mm clearance above the washers. These small clearances depend on actual sheet thickness, burr removal and cut tolerances. The washers must seat on the base, rather than on protruding tabs. Verify this on a fit sample before cutting the full assembly; an actual thickness below the tab length requires changing that source dimension.

## What is still unproven

The new tab joints, nut pockets, base torsion and laminated-cheek behavior need physical fit/load checks. The previous Rev I elastic estimates for stock blocks do not validate these plates. Motor/tire geometry and lever arms are retained, but the moving mass and center of gravity have not been measured. Rev I's spring remains a trial candidate and did not pass its higher-load sensitivity case. Pipe-clamp grip, boss dimensions, old housing condition, actual endpoints, guard/catch and motor-protection commissioning remain unresolved.

The model is a review prototype. DXF and STEP round-trip checks establish file consistency; neither those checks nor the comparison render establishes SendCutSend acceptance or an installation load rating. No quote has been requested and no files have been uploaded to a vendor.

## Verification of this revision

The saved assembly reopens with 100 valid component shapes. Its 245 STEP solids match the native solids to less than 0.00001 mm centroid shift and one part per million aggregate volume difference. All three DXFs reconstruct as closed faces with no duplicate entities and match the corresponding flat STEP volumes. There are no detected unintended overlaps in 1,766 changed-part pair checks, nine release positions, or 45 sampled combined site/motion poses. The existing straight-axis solver passes 1,001 samples. These are sampled geometric checks, not stiffness or strength tests.

The browser comparison was visually checked at perspective and end views and at 48° crank / 8° release. Shared controls update both models. JavaScript syntax, local links and BOM arithmetic pass. Root export-integrity checks also pass.

## Reproduction and history

Use FreeCAD's Python runtime to run `cad/build_custom.py`, then `cad/verify_custom.py`. The generator imports Rev I read-only and writes only Rev J. Flat sketches are included in the native document; the generator controls their dimensions. Use the bundled NumPy/Pillow Python runtime for `build_review.py`. Run the root `research/verify_exports.py` for the preserved root delivery and `research/verify_delivery.py` for this revision's links, syntax and BOM. Keep generated sources and matching files together in Git.

The source baseline is commit `b52a0c1`; new branch `codex/sendcutsend-rev-j`. The old model hash is recorded in the build and verification reports. Earlier tags and models are preserved.
