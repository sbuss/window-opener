# Rev I — load-path revision using stock hardware

The hinge-support spacing increases from **32 to 64 mm**, with the rear support moved toward the motor. Two stock 6 mm mounting blocks replace the thin upright plates. One motor clamp, its two spacers and two screws, and one redundant hinge-shaft collar are removed. A stock 4-inch shaft replaces the 3-inch shaft; three stock jam nuts now lock the threaded eyes. The spring-anchor washers also have an actual catalog size.

**Three housing clamps remain:** two support the hinge, and the third provides the spring's offset anchor. The examined two-clamp layouts need extra offset hardware or higher spring force. The original housing swivel and straight screw linkage remain intact. Motor, tire and 192 mm tray stay at their stock dimensions; the revision reduces clutter and rocking loads, rather than claiming a smaller overall envelope.

- [Load-path analysis and decisions](LOAD_PATH_REVIEW.md)
- [Stock mechanical parts list](PARTS_LIST.md) and [CSV](parts_list.csv)
- [Before / after CAD image](output/comparison.png)
- [Load comparison diagram](output/load_paths.png)
- [In-situ CAD view](output/in_situ_cad.png), with the modeled surrounding carrier, roof rail and linkage
- [Sunroom appearance mockup](output/in_situ_photo_concept.png) — generated illustration; bracket shapes and hinge details differ from CAD
- [Native FreeCAD model](cad/transom_load_rev_i.FCStd), [STEP](cad/transom_load_rev_i.step), and [interactive motion review](output/motion_review.html)
- [CAD checks](output/verification.json), [full-thickness mounting-hole checks](output/stock_block_verification.json), [stock provenance](research/stock_audit.json)
- [Preserved Rev H](../rev-h-clamp/README.md)

## What the calculation establishes

Using the same estimated 5 lbf pull, assumed friction 0.4 and moving mass 1.2 kg, peak hinge-eye force falls from **156 to 96 N**, approximately **38%**. At the chosen 10 lbf sensitivity case it falls from **317 to 192 N**. Static force and moment balances are checked for both directions, with additional mass, pose and contact-position sensitivities. These are calculated reactions, not measured deflection or a physical strength rating.

The analysis also exposes unfinished decisions. At the doubled pull and friction 0.4, required spring force is about 91 N at nominal conditions and 93 N across the sampled sensitivities; the trial spring's published maximum is only 78.45 N. It is not qualified. The clamp's actual torsional grip, mounting boss, weld strength and usable thread depth remain unknown. Do not use its pipe-suspension rating as a torque rating. The pipe-clamp and rod-end geometry is a catalog candidate envelope; amber is a review color, not a specified finish.

All proposed metal parts are off the shelf: no cut shafts, drilled plates, fabricated brackets or custom washers. A stock-part identity does not prove that its connection to this old housing is suitable. The parts list remains a **conditional study**, not an installation-ready order. All 29 mechanical rows have product links, SKUs and pack quantities. Listed mechanical subtotal is $171.22, including a provisional $13.20 indexed clamp quote; four McMaster eye/jam-nut/washer lines remain unpriced. Current stock is not verified and no complete revised total is claimed. Rev G's separate controls and endpoint stations remain preserved, with their installation and commissioning requirements.

## Saved-model checks

All **99 native shapes** and the **244 STEP solids** reopen as valid. Native/STEP solid centroid differences are below 0.00001 mm and aggregate volume difference is below one part per million. Fifteen hole probes and 16 M4 screw-head checks pass; eight complete mounting screws also clear both thick stock blocks and the channel. Nine hinge-release samples and 90 combined housing/release poses have no checked unintended collision against the estimated site, crank and screw. The 1,001 analytic screw-axis closure samples pass. Tire compression is the intentional overlap. Spring span is 65.39–76.79 mm.

The root export-integrity check also passes. CAD-derived images and the force chart are visually inspected; the browser review's source and links are checked separately. These checks do not cover continuous collision clearance, real site endpoints, component tolerances, contact traction, threaded-eye wear/retention, clamp slip, whole-tray torsion, old tube/pivot strength, spring force, service catch/guard or implemented jam-protection controls.

The in-situ CAD image is produced by `build_in_situ.py` from the committed mesh and the same linkage solver. Its roof rail is cropped for presentation and distant frame/glazing omitted; mechanical source geometry is unchanged. The separate photo mockup was made with the built-in image-generation tool using the user's sunroom photo and the Rev I CAD images. It gives an impression of exposed silver hardware in the room, but changes some bracket shapes and does not faithfully reproduce the separate hinge shaft. Use the CAD view for the mounting arrangement. Prompts are saved in `research/in_situ_render_prompt.txt` and `research/in_situ_correction_prompt.txt`; provenance and limits are in `output/in_situ_render_verification.json`.

## Reproduce

Preserve any native GUI edits before regeneration. Run `cad/build_load_path.py` with FreeCAD Python, then `cad/check_fastener_heads.py`, `cad/verify_load_path.py` and `cad/check_stock_blocks.py`. Run `research/analyze_load_paths.py` with Python/NumPy. Run `make_parts_list.py`, `build_review.py`, `build_comparison.py` and `build_load_review.py` (NumPy, Pillow and Matplotlib). The latter was rendered with Matplotlib 3.11.2 installed under `/tmp/window-opener-plotting`, exposed through `PYTHONPATH`; it is not a project dependency or a system-Python change.

The optional `cad/present_in_freecad.FCMacro` opens the saved file and applies colors without overwriting geometry. The model is a collection of editable solid features, not a fully constrained assembly or automatic structural simulation. Vendor CAD in Revs G and H is read in place and remains byte-preserved. The new mounting block and evaluated alternatives are archived with hashes in this revision. Git branch: `codex/stock-load-paths-rev-i`; milestone tag: `rev-i-load-path-study`.
