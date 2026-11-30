# Rev O — fabrication and purchasing package

Rev O details the approved integrated enclosure using two stock pipe clamps, two stock torsion springs, retained short pivots, mechanical release stops and flat laser-cut panels. Rev N and all earlier designs remain unchanged in their own folders.

- [Linked shopping list](PARTS_LIST.html), [Markdown list](PARTS_LIST.md), [CSV](PARTS_LIST.csv)
- [SendCutSend ZIP](sendcutsend/Rev_O_SendCutSend.zip) — unzip and upload individual DXFs
- [Cutting / finishing instructions](cut-files/README.md) and [part drawings](DRAWINGS.html)
- [Native FreeCAD](cad/transom_integrated_rev_o.FCStd), [assembly STEP](cad/transom_integrated_rev_o.step)
- [N vs O interactive comparison](output/comparison.html), [assembly instructions](ASSEMBLY.md)
- [Geometry checks](output/verification.json), [load screen](output/load_screen.json), [release-stop checks](output/stop_checks.json)

## What is ready, and what remains

The package supplies nine unique closed, millimeter DXF profiles: eight assembly profiles (11 pieces) and one optional fit coupon. All are flat. No bending, welding, custom shaft machining or tapped custom holes is specified. Four pivot holes do require **finish-reaming to 8 H7 after laser cutting**; the laser files deliberately contain 7.8mm pilot holes.

This is a **prototype quote / fit package**, not a released installation kit. Check the CADDY clamps and fit coupon before ordering the full plates: the actual clamp boss height/depth and torsional grip are not established by the catalog. The nominal CAD uses a 35mm tube-axis-to-boss-face distance and a 3/8-16 x5/8 inch mounting bolt. A different boss changes the mounting geometry and requires regeneration, not forcing the assembly to fit.

The linked list distinguishes exact products from dimension selectors and field-fit items. The stock drivetrain, spring, hinge, spacer and panel connections are detailed. Endpoint limit-switch positions and their installation brackets/flags remain field-fit work; those are explicitly held in row E20. Electronics are a separate shaded, reachable controller box, not packed into the moving motor shroud. The existing control specification is included by reference; smart firmware is not implemented by this package.

## Changes from the visual prototype

Real spring legs, screw heads, nuts and axial retention take space. O's complete purchased/custom hardware envelope is about **75.2 × 144.7 × 250.4mm**, compared with N's67.6 ×144.7 ×221mm concept envelope. The enclosure skins themselves remain about67.2mm wide; the full width includes side screw heads. The extra length accommodates full stock spring legs, the rear spring anchor and end fasteners. No spring trimming is required.

A flat-panel shroud replaces the unfinished wrap. It shades the motor and blocks coarse debris, but openings around the tire and fixed backbone mean it is **not dust-tight or weather-sealed**. It follows the housing swivel. Bare aluminum is the lowest-process-cost starting finish; optional anodizing should follow the first fit test because coating affects small fits.

## Procurement approach

Order clamps, shoulder screws, bushings, spacers and a fit coupon first. Check the fits in ASSEMBLY.md, then order the full set with the listed quantities/materials. This reduces the risk of paying for unusable plates. Most mechanical hardware comes from ServoCity; wheel/hub from AndyMark; springs from Lee; precision pivot screws from McMaster. Shared M4 hardware and flat cutting avoid machining and bending costs. Prices are not a delivered-cost quote; custom cutting, supplier stock, pack quantities and shipping must be priced in checkout. Nothing has been uploaded or purchased.

## Validation boundaries

The verifier reopens the saved FreeCAD/STEP files; compares solid volumes and positions; reconstructs DXF contours independently; checks changed rigid parts, spring-leg envelopes, release poses and the modeled site sweep. These are geometric checks. They do not establish clamp grip, rubber friction, fatigue, clamp-boss dimensions, actual window travel, cable clearance or environmental life. Loaded spring coils are simplified envelopes; release animation rotates the moving legs and carriage, not an elastic simulation of the coil.

The force screen uses the user's estimated5lbf pull, nominal rubber friction0.4 and assumed1.2kg moving mass. At nominal preload it predicts about71–96N normal force depending on direction. This is adequate for that assumed case, not a measured traction margin. At poorer friction or higher pull, it can slip. Required clamp torque resistance is approximately1.4Nm for5lbf. A positive physical grip/traction test is still required.

## Rebuild

Use FreeCAD's bundled Python for `cad/build_fabrication.py` then `cad/verify_fabrication.py` and `cad/check_stops.py`. Use the workspace Python with NumPy/Pillow for `research/analyze_fabrication.py`, `research/build_bom.py`, `build_review.py`, and `research/package_delivery.py`, then `research/verify_delivery.py`. Root `research/verify_exports.py` checks the preserved original exports separately. Inspect Git and preserve GUI edits before regeneration. Run `serve_review.py` for the loopback-only review on port8773.
