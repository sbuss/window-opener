# Rev M prototype manufacturing files

Five flat 3.175 mm 6061-T6 structural panels, one 1.6002 mm 5052-H32 roof. Each profile is quantity 1. DXFs are millimeters and contain closed cut contours on layer 0; do not apply manual kerf compensation. Flat STEP files match the DXF geometry. M06_stepped_roof_formed.step is the intended formed shape, not the flat stock.

The roof has two opposite 45 degree bends. See bend_spec.json for developed bend-center distances measured from the flat rear edge. Assumed inside radius.889 mm, K=.42. These values come from the supplier’s .063 inch 5052 table for 90 degree bends and require 45 degree preflight. The cut-only DXF intentionally has no open bend lines; use the formed STEP and companion bend specification to review the two bends with the supplier. Do not upload the cut-only DXF as a complete bending order.

Deburr all edges. Finish concept is bare/brushed or clear-anodized aluminum; dimensional changes from finishing must be considered at joints. Captured-nut pockets use ordinary M4 nuts, with screws and washers bridging the tabs. Test coupon fit before cutting a full set; sheet thickness, cut tolerance, nut AF and bend tolerances are not yet validated.

The rear cable notch needs selected edge protection and strain relief. Front and rear baffles leave ventilation gaps below the roof. No gaskets or dust-tight seal are specified.

Quote/prototype files only. No supplier preflight, structural proof or physical installation validation completed.
