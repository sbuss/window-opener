# Q8 — vertical gear-tube yoke and lower-gap clip

[Interactive comparison](http://127.0.0.1:8775/output/comparison.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [Assembly STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Interface specification](Q8_INTERFACE_CONTROL.md) · [Audit](audit/FIT_AUDIT.md)

The existing gear-tube C-yoke is now vertical, with30mm strip width confirmed by the user. A short upper jaw enters the gap above its lower leg; a small pressure plate and two M4×16 screws grip only that leg. The rear stock tube clamp stays in place. The tall full-wrap keeper and its two spacers are removed. Provisional front/rear stations-31/-175 give144mm support spacing. The original housing bolts stay untouched;the attachment follows the housing swivel.

Q7 is preserved at tag rev-q7-front-capture and in reference/q7.FCStd,with its native mesh and BOM. The interactive comparison shows Q7 beside Q8 so the orientation and mounting changes can be inspected directly.

The motor enclosure remains nominally 192.5 × 71 mm. Four custom 6061 pieces weigh 928.7 g in CAD; the fifth custom part, the specified 17-4PH H1025 axle, weighs 12.9 g. Q05 keeper can be flat-cut from its DXF; Q01–Q04 require machining. The revised clamp and bridge reduce custom aluminum mass from953.4g to928.7g. No supplier quote or delivered-price reduction is claimed. Q4 and Q6 remain preserved in local Git. Q5 pricing is historical, not a current Q8 quote.

The axle calculation includes the actual D section and an R2 runout: 412.1 MPa at 150 N radial / 1.35 N·m, with explicit K=2 allowances, against a stipulated 900 MPa design allowance. This is a static screen, not a fatigue or installation rating. Bearings seat in the enclosure, with the front locating and rear outer ring floating. The specification defines material, retention, precision fits and incoming acceptance bands rather than assuming that nominal catalog dimensions inspect an unpurchased part.

[CAD/export/motion checks](output/verification.json), [mounting contacts](output/support_checks.json), [drivetrain](output/drivetrain_checks.json), [tolerance budgets](output/tolerance_checks.json), [bounded clearances](output/interface_envelopes.json), [service and mass](output/comparison_metrics.json) and [delivery integrity](output/delivery_checks.json) refer to the saved native SHA.

The [thermal audit](../../controls/rev-b/THERMAL_AUDIT.md) identifies an overheating sensitivity in the former small controller box. The BOM now selects 105°C motor/sensor cable, a supply with published derating, a larger shaded polycarbonate control box and separate board/motor protection sensors. The two mechanical cable entries are modeled and checked. Temperature fault logic passes host tests; hardware adapters, schematic and PCB remain the next board work. Manufacturer duty/temperature limits for the existing motor and tire remain unavailable. No physical heat, load or travel test has occurred; fabrication and hot operation remain held for those specific inputs.

Every purchasing row has an SKU or manufacturing-service link; some require quotes. No Q8 delivered total or CNC price is claimed. No order, vendor upload or remote push has occurred.
