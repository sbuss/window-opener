# Endpoint switch mounting measurements — 2026-10-27

The preferred arrangement now reuses the existing screw-driven swing/crank arm as the actuator for two roller-lever endpoint switches mounted on adjustable brackets on the stationary pulley cover. The user supplied a close-up identifying that arm. This removes the separate rod clamp and actuating tab if its sweep provides safe contact at both endpoints. It senses actual linkage angle, separately from the eight-pulse pulley pickup.

| Measurement | User report |
|---|---:|
| Rotating rod outside diameter | 21.5 mm |
| Fixed cover flange thickness | 5 mm |
| Fixed cover flange height | 51 mm |
| Exposed rod length on left, along rod axis | 37 mm |
| Space right | 12 inches / 304.8 mm |

The clarification photo establishes the left 37 mm as exposed axial rod length between the existing rotating arm/collar and the stationary cover plate. It constrains clamp/tab axial width, including running clearance at both ends; it is not lateral mounting space for the switches. The right 12 inch report is retained with its exact end datums unconfirmed. The flange height is not silently treated as ledge width. See measurements.json for provenance.

The 21.5 mm rod measurement supersedes the 16 mm photo-derived cross-shaft placeholder for future context CAD regeneration. It does not change the measured 27 mm worm housing tube or the 6 mm motor/drive axle. Production CAD, metal manufacturing files and fit-print geometry have not been regenerated in this measurement-only update.

The current M5.2 buying list includes two Omron D2VW-01L2-1MS switches, four M3 switch screws and their nuts/washers, and field wiring. The cover-mounted adjustable switch brackets and their attachment hardware are not yet selected or covered by the published total. A separate rod clamp/tab is no longer part of the preferred concept; the 21.5 mm rod and 37 mm axial clearance remain useful site dimensions.

Before releasing mount hardware, establish open/closed rod angles, an existing-arm contact path that holds the appropriate switch actuated at each endpoint, clearance/overtravel and measured stopping allowance. Keep switch bodies rigidly mounted to stationary structure and allow roller overtravel without using switches as hard stops. Bracket screw lengths must account for the 5 mm mounting substrate plus actual bracket/washer/nut stack. No physical or CAD fit approval is implied by this record.

## Modeled arrangement

The additive [T10 model](../../revisions/rev-t10-endpoint-switches/README.md) now shows the existing arm, two stock roller-lever switches, direct standoffs and one flat extension. It uses the measured 21.5 mm rod and 37 mm axial gap; inherited endpoint angles and arm profile remain provisional. T9 manufacturing and base fit-print geometry remain preserved. See the T10 BOM for the mounting additions, which are outside the prior subtotal.

## Compact revision

The current [T11 candidate](../../revisions/rev-t11-compact-limits/README.md) rotates the same switch bodies axially into the 37 mm gap. Two identical small ASA saddles replace the T10 long standoffs and metal extension. Existing arm/rod actuation and electronics are unchanged. Actual site endpoints and hot-print performance still require commissioning.

## Clamp-on revision — 2026-10-28

The current [T12 model](../../revisions/rev-t12-clamp-limits/README.md) uses one stock metal edge clamp and a shared ASA carrier with independent switch slots. Smaller D2HW-C222M sealed NC long-lever switches replace the D2VW pair to clear their wire exits. No new flange holes or wire port; the measured rod/gap and original drive/base files are preserved. T11 remains a prior milestone. Actual endpoints, clamp grip, flange-edge access and hot commissioning remain physical checks.
