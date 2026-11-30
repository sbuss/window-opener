# SendCutSend prototype quote files

Cut four pieces from **6061-T6 aluminum, 0.125 inch / 3.175 mm**, flat cutting only. Request deburring; keep the natural metal finish for the first fit test. Do not select bending, tapping or welding. Price and acceptance have not been quoted.

| File | Quantity | Overall dimensions |
|---|---:|---|
| [J01_base.dxf](J01_base.dxf) | 1 | 67.5 × 189.0 mm |
| [J02_hinge_cheek.dxf](J02_hinge_cheek.dxf) | 2 | 128.0 × 49.5 mm |
| [J03_spring_side.dxf](J03_spring_side.dxf) | 1 | 84.0 × 28.0 mm |

Each DXF contains one part at 1:1 scale, millimeter units (`$INSUNITS=4`), layer 0, and only LINE/CIRCLE cutting entities. No dimensions, notes, bend lines, nested parts or kerf compensation are included. Separate flat STEP solids are also supplied. The native assembly STEP is for reference and is **not** the file to quote as one cut part. [Manifest](manifest.json) records material, quantities, areas and nominal mass.

On upload, verify the dimensions above in the vendor preview and set quantities individually. Have the vendor confirm actual sheet thickness and the 3.6 mm nut-pocket feature before ordering. Nominal holes are 4.5 mm diameter; the narrowest slots are 3.675 mm. Both exceed nominal plate thickness, as does the 3.6 mm pocket height. Small bridges and tab joints still require supplier preflight and a physical fit check; no blanket acceptance claim is made.

At the base joints, 3.0 mm tabs must remain shorter than the actual base thickness so the washers clamp the plate shoulders. Deburr the slots and pockets. The two hinge cheeks require alignment and bolt clamping; do not assume frictionless layers act like a solid thick plate.

These files reflect the modeled motor and bearing mounts; the housing clamps and remaining system are still provisional. Do not treat this cutting package as a complete installation kit.

Sources checked 2026-10-13: [SendCutSend file setup checklist](https://sendcutsend.com/faq/do-you-have-a-file-setup-checklist/) and [6061 aluminum material guidance](https://sendcutsend.com/materials/6061-aluminum/). The checklist requires clean, closed, full-scale geometry; the material guidance also recommends generous edge spacing. Quote-system preflight remains necessary.
