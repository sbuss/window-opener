> New optional variant: [T14 — printed ASA structural box](revisions/rev-t14-asa-box/README.md), with [printer ZIP](revisions/rev-t14-asa-box/print/T14_ASA_print_package.zip). The metal model below remains preserved.

> Current release: [T9 model and validation](CURRENT_MODEL.md), [buying list](PARTS_TO_BUY.md), [M4 maintained controls](controls/manual-m4/README.md). The earlier guide below is historical.

# Transom window motorization

Current integrated prototype: **[T8 compact437RPM drive](revisions/rev-t8-compact-drive/README.md)** with [manual M2 hold-to-run controls](controls/manual-m2/README.md). [Current buying list](PARTS_TO_BUY.md) · [Interactive model](http://127.0.0.1:8788/output/comparison.html) · [SendCutSend ZIP](revisions/rev-t8-compact-drive/output/sendcutsend_rev_t8.zip).

Current digital checks pass. Estimated49-turn stroke19–25seconds;15seconds is a goal. Motor temperature,traction,actual limits/stopping margin and supplier preflight require installed/quote checks. All prior native models are preserved.

[**Watch the narrated design-history video: Rev A → T6**](output/design_history/index.html) · [Download MP4](output/design_history/transom_design_evolution.mp4) · [Transcript](output/design_history/TRANSCRIPT.md). Rendered from the actual saved CAD models.

Preserved previous mechanical design: **[T7 — measured metal base and printed enclosure](revisions/rev-t7-measured-fit/README.md)**. [Current buying list](PARTS_TO_BUY.md). Manual controls start with [M1 hold-to-run](controls/manual-m1/README.md).

Preserved Q17 controls/enclosure study: **[Q17 — closed walls,one conduit and wall controls](revisions/rev-q-machined/README.md)**. [Interactive Q16/Q17 model](revisions/rev-q-machined/output/comparison.html),[system diagram](revisions/rev-q-machined/output/system_review.html),[unified controls](controls/rev-c/SYSTEM_DESIGN.md),[purchase list](revisions/rev-q-machined/PARTS_LIST.md). Native and exports are versioned together. Q16 and older milestones remain preserved. This is a digital/electrical design package;the PCB/I/O adapter is not fabricated or flashed and physical hot commissioning remains.

Preserved value-engineering baseline: **[Rev P — value-engineered spring carriage](revisions/rev-p-value/README.md)**. [Interactive O/P comparison](revisions/rev-p-value/output/comparison.html), [parts list](revisions/rev-p-value/PARTS_LIST.html), [FreeCAD](revisions/rev-p-value/cad/transom_value_rev_p.FCStd), and [SendCutSend ZIP](revisions/rev-p-value/sendcutsend/Rev_P_SendCutSend.zip). Native/export/clearance checks pass; physical clamp fit, spring calibration and installation commissioning remain required. Rev O is preserved.

Preserved package: **[Rev O — fabrication and purchasing prototype](revisions/rev-o-fabrication/README.md)**. Includes [SendCutSend DXFs and order manifest](revisions/rev-o-fabrication/sendcutsend/Rev_O_SendCutSend.zip), a [linked shopping list](revisions/rev-o-fabrication/PARTS_LIST.html), [assembly instructions](revisions/rev-o-fabrication/ASSEMBLY.md), and [N/O interactive comparison](revisions/rev-o-fabrication/output/comparison.html). Catalog springs, retained pivots, mechanical release stops and bolted flat panels replace unfinished concept details. **Check actual pipe clamps and the fit coupon before ordering the full plates.** Four pivot holes need post-cut reaming; endpoint mounts remain field-fit. This is a prototype quote/fit package, not a physically qualified installation.

Preserved design study: **[Rev N — integrated saddle and internal torsion cradle](revisions/rev-n-integrated/README.md)**. Two clamps attach directly to a structural roof; internal pivots and torsion preload replace the long support eyes, third clamp and exposed spring. Nominal width drops from125 to67.6mm. See the [interactive M/N comparison and cutaway](revisions/rev-n-integrated/output/comparison.html), [FreeCAD model](revisions/rev-n-integrated/cad/transom_integrated_rev_n.FCStd), [load screen](revisions/rev-n-integrated/output/load_screen.json), and [hardware changes](revisions/rev-n-integrated/PARTS_CHANGES.md). This is an architecture prototype: exact torsion springs/legs, pin retention and cover manufacturing remain unfinished. [Rev M is preserved](revisions/rev-m-enclosure/README.md).

Preserved first custom-cut study: **[Rev J — SendCutSend custom-cut carriage](revisions/rev-j-sendcutsend/README.md)**. Four flat aluminum plates replace the stock tray and hinge blocks. See the [interactive old/new comparison](revisions/rev-j-sendcutsend/output/comparison.html), [comparison image](revisions/rev-j-sendcutsend/output/comparison.png), and [DXF/STEP cutting package](revisions/rev-j-sendcutsend/cut-files/README.md). Original Rev I geometry is unchanged. Prototype cutting files and bolted joints still need supplier/physical qualification.

Preserved stock-only design: **[Rev I — stock hardware and load-path revision](revisions/rev-i-load-path/README.md)**. Widens hinge-support spacing, replaces thin plates with stock blocks and removes redundant motor-mount hardware. See the [load analysis](revisions/rev-i-load-path/LOAD_PATH_REVIEW.md), [stock parts audit](revisions/rev-i-load-path/PARTS_LIST.md), [comparison](revisions/rev-i-load-path/output/comparison.png) or [interactive model](revisions/rev-i-load-path/output/motion_review.html). Clamp grip and spring force remain unqualified; this is not a complete shopping release. [Rev H is preserved](revisions/rev-h-clamp/README.md).

Preserved catalog baseline: **[Rev G — catalog hardware](revisions/rev-g-catalog/README.md)**. Uses the corrected **7/8-inch pulley width**, a stock 60A Stealth wheel and purchased housing-mounted motor hardware. Start with the [motion review](revisions/rev-g-catalog/output/motion_review.html), [linked parts list](revisions/rev-g-catalog/output/parts_review.html), and [FreeCAD assembly](revisions/rev-g-catalog/cad/transom_catalog_rev_g.FCStd).

Rev G drive-module pack cost is $165.59; with endpoint mounts/basic electrical parts and allowances, $241.90 before freight/tax. This is a bench-fit candidate: physical grip/load/endpoints and motor-protection firmware remain unresolved. See [milestone checks](VERSION_HISTORY.md). Earlier models are preserved.

## Archived Rev A package

The links, prices and fabrication instructions below describe Rev A and are superseded for the current mechanical design.

Start with [the offline 3D viewer](output/model_viewer.html), [build guide PDF](output/build_guide.pdf), and [linked shopping list](output/parts_list.html).

The package contains a measurement-dependent friction-drive prototype based on the supplied photos. Estimated new hardware: $156 manual or $180 with smart components, excluding shipping, tax and outside fabrication. The motor and spring selection remain conditional on measured rope-pull force. Building attachment and end-stop locations require field measurements. Smart device firmware still requires implementation/commissioning; a local-control specification and Home Assistant automation template are included.

CAD: [FreeCAD](cad/transom_drive.FCStd), [STEP](cad/transom_drive.step), [roller STL](stl/roller_ASA_or_nylon.stl), [parameters](cad/parameters.json). Plate profiles: [drawings](drawings/). Circuit: [manual wiring](drawings/wiring_manual.svg).

The native file has colored components and grouped parts saved from FreeCAD. `cad/open_in_freecad.FCMacro` reapplies that presentation after regenerating geometry; update its root path if moving this folder. Each solid is editable as a CAD feature, but this file does not contain a fully constrained assembly or sketch-based design history.

Regeneration on this Mac:

```sh
/Applications/FreeCAD.app/Contents/Resources/bin/python cad/build_model.py
python3 research/build_parts.py
/Users/sbuss/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 research/build_outputs.py
```

FCStd parameters describe the saved export; edit the JSON and regenerate to change geometry. The purchased-part envelopes, screw travel, attachment straps and guard are layout aids. Read the guide before fabricating. No parts have been ordered and no hardware has been modified.

JSON contains the main fit dimensions. The 56 mm cheek spacing and several component offsets are fixed in the Python generator; changing stock thickness, axial spacing or purchased hardware requires coordinating those source dimensions and the spacer schedule. This is not a constraint-solved assembly that automatically adapts every fastener.

Version history is maintained in Git, including native CAD files and matching exports. The initial milestone is tagged `rev-a-prototype`; see [model milestones](VERSION_HISTORY.md) for its status and a command to recover a separate copy. Preserve native GUI edits before regenerating geometry. No remote backup is configured.
