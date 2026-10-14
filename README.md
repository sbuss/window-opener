# Transom window motorization

Latest design study: **[Rev M — structural enclosure](revisions/rev-m-enclosure/README.md)**. Five flat structural panels and a removable stepped aluminum roof replace the exposed carriage supports. Stock clamps, pivot mounts, bearings and drivetrain remain. See the [interactive L/M comparison with roof toggle](revisions/rev-m-enclosure/output/comparison.html), [FreeCAD model](revisions/rev-m-enclosure/cad/transom_enclosure_rev_m.FCStd), [linked mechanical BOM](revisions/rev-m-enclosure/PARTS_LIST.md), and [prototype cutting/bending package](revisions/rev-m-enclosure/cut-files/README.md). Heat/dust performance, bending preflight, clamp grip and spring selection remain unqualified. [Rev L is preserved](revisions/rev-l-hybrid/README.md).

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
