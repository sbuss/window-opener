# SendCutSend feasibility — Q15,2026-10-15

**Decision:the general enclosure is millable,but the present package is not an as-finished SendCutSend order.** The reason is the fit/process contract,not just whether the STEP opens. This is our engineering comparison with public rules,no supplier acceptance or quote.

Primary rules checked today:[CNC guidelines](https://sendcutsend.com/guidelines/cnc-machining/),[service page](https://sendcutsend.com/services/cnc-machining/). They offer6061-T6 and3/3+2/5-axis milling,single-solid STEP files. Size/position tolerance is±0.127mm;custom tolerances are unavailable and drawings do not override that. Listed minimum concave radius is1.5875mm. The tap table includesM4/M5 andM12x1.75,notM12x1.5. Wall guidance suggests thickness≥height/8 and wall-corner radius≥height/5. Very thin parts and other materials have separate service limits. Facts and links are saved in research/q15/sendcutsend_policy.json.

## Current features and disposition

| Feature | Measured/model requirement | Result and action |
|---|---|---|
| Q01 open tub |71mm nominal width,192.5mm length,open top;actual exported bounds checked in output/sendcutsend_checks.json | Basic form fits the milling envelope. Rough from the top;index for nose bores,rear entries and underside holes. This is a proposed setup sequence,not holder/fixture simulation |
| Q01 pocket corners |58.416mm wall height,R12 plan corners | R12 is slightly above height/5=11.683mm;keep these corners |
| Q01 sidewalls |5mm walls,58.416mm height | Height/thickness11.68. Below their recommended stiffness proportion;ask for process acceptance or redesign wall support/thickness. Digital service-load stress is not a machining-deflection check |
| Wheel-bearing bore |19.010–19.021mm,coaxial faces/runout controlled | Required band0.011mm. Standard service variation would allow18.8885–19.1425 around the current19.0155 model. Oversized stock cannot be restored by reaming. Need a different near-net bore plus precision finishing,or another shop |
| Moving pivot pilots | Quote files7.8mm,finished8H7=8.000–8.015mm | Current pilots leave positive size stock even at7.927mm,so secondary finishing is possible. Position and paired-axis inspection still need a precision setup |
| Fixed shoulder registers | Actual shoulder matched to0.005–0.010mm clearance;common axis≤0.020mm | Cannot rely on standard-size/location machining. Leave finishing stock and finish the matched set. Ordinary loose holes are not acceptable substitutes for the load-bearing registers |
| Front root transition | Constant-radiusR3 fillet | Replaces Q14 ellipse;above the minimum concave radius and compatible with ordinary circular cutter paths |
| Rear root transition | Constant-radiusR6 fillet | Replaces Q14 ellipse;ordinary circular cutter profile. Root load and clearance checks repeated |
| Four spring seats |2.00±0.05mm lips,R3.4 shaped bores,R0.2 terminal blends,reverse-face access | Geometry is intricate and tighter than the service tolerance;body-seat backside tool access is not proven. Redesign around a simpler bearing interface or use a shop accepting these features |
| Cable entries | TwoM12x1.5 threads | Pitch absent from the public CNC menu. Use a confirmed secondary tap operation or change the gland/interface. Do not substituteM12x1.75 for the existing gland |
| Cover and pivot taps | M4/M5;major diameter in quote STEP | Thread sizes offered,but blind depths and tap-drill/major-diameter conventions must be resolved in the uploader. Existing bodyM4 holes represent4mm nominal;currentM5 thread bores5mm nominal. A successful upload is not thread-depth acceptance |
| Q02 stepped cover |3mm nominal plate with17mm ramp;local openings,R3corners | Overall form is within the size envelope. Thin lands/countersinks and0.5mm exterior easing need process review;do not assume precision countersink settlement from standard tolerance |
| Q05 keeper |56x22x4mm,flat | Use the matching flat-cut DXF route;4mm is below the milling minimum overall thickness. Check actual sheet-service thickness/tolerance before ordering |
| Q04 axle | Certified17-4PH H1025,5.985±0.002 journals,D flat/runout | Outside the offered milling material and much tighter precision. Source from a precision shaft/machine shop;do not upload as6061 |

## Tool access review

The main cavity is open. The19mm bearing bore can be approached through the25.4mm front service port with the plug and internals removed;the existing CAD cylindrical tool check verifies only an18.98mm straight cutting envelope. It does not check a full toolholder or workholding. Rear gland taps approach from the exterior. Underside pedestal holes and end/nose features require indexing. Q03/Q06 spring-seat shaped bores need access from both faces. The two Q01 spring seats are inside the tub:the wall and their undercut-like bore profile prevent claiming that a simple top-down3-axis setup suffices. No CAM or actual shop fixture review has been performed.

## Recommended next manufacturing step

Obtain a build-to-print precision-shop review of Q01/Q03/Q06,with the actual fits and spring-seat access acknowledged. Compare that complete quote against an SCS near-net plus secondary-finishing route. The latter needs deliberate model changes:undersized bearing/register pilots,a simpler spring interface and agreed gland-tap operations. Current files are not those near-net files;do not order them expecting finish-shop corrections to recover oversized holes.

Prepare/send only individual STEP solids. Keep the assembly STEP for reference. The current machining ZIP is a reviewed prototype package,not a blanket SCS acceptance. No CAD has been uploaded,no support message sent,and no price or manufacturability approval obtained. Supplier questions are drafted in research/q15/SUPPLIER_QUESTIONS.md.
