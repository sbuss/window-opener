# Q15 load-path audit — 2026-10-15

This audit traces every mechanism load connection. It is a completed analytical/design review,not a physical qualification. Sources,nominal geometry and assumptions are distinguished below. Native fingerprint:`e47a1902fc0290f00b2aa60d14f2f6601bf66dc371664acbc0ba28fbb81bd93e`. Re-run `audit/check_load_paths.py` and the normal geometry/interface checks after changing geometry.

## Force balance and scope

1488 correlated rigid-body cases close all six force/moment balances to1e-8N/1e-7Nmm. Cases include both drive directions at5lbf tangential effort and1.35Nm motor torque,150N resultant radial wheel sensitivity,±10N axial tire sensitivity,three modeled housing angles,mass1.2/1.6kg,CG X±10/Z-125..-60 and assumedY=-90mm. These are engineering bounds to test sensitivity,not measured mass/CG/force. The release endpoint is8.9degrees. Either stop can carry the entire reaction;either pivot can take axial load. Tire normal force is solved from moment balance in drive cases rather than setting it to5lbf/friction. Spring forces use the catalog reference curve,not a hot calibrated curve.

The drive-case normal force is42.6–121.0N. At5lbf alone,the normal range is59.8–103.8N and required traction coefficient reaches0.372. This shows why spring preload,friction and reversal matter. At5lbf tangent,the required traction coefficient varies with pose and weight;the low-normal cases may slip. A numerical preload is not a traction test. With a150N radial wheel envelope,bearing reactions reach454.9N;the overhang amplifies internal load. Pivot reactions reach rear132.4/front242.0N. Individual stop reactions reach122.1N;selected spring reference stays below27.25N. Maxima occur in different cases and must not be summed as one load case.

## Complete load map

| Connection | Load and verification | Assessment |
|---|---|---|
| Tire → pulley rim | Traction,radial preload,reversal and shaft torque;old rim contact and user5lbf remain estimates | Tire compression,grip,wear and hot service require bench testing;slip is not a guaranteed overload limiter |
| Tire → HD Nub → axle | Four wheel screws and stock D-bore hub transfer torque;hub/spacer engagement checked in CAD | Keep full10mm hub engagement;verify screw retention and1.35Nm torque holding on actual shaft;no supplier joint rating invented |
| Axle → two F626 bearings | Overhung reactions above;unchanged certified17-4H1025 axle exact D/runout audit | Static axle screen remains412.1MPa at150N/1.35Nm with K2 against900MPa assumed allowance;cyclic/fatigue margins are not certified |
| Bearings → integral Q01 saddle | 3.99MPa gross projected pressure using19x6mm;flange seating and bore tool path checked | Precision seats/front retention/rear axial float essential;average pressure does not resolve local contact or creep |
| Motor rotor → flexible coupling → axle | Motor shaft12.5mm and axle11mm insertion;1.5mm shaft-tip gap;independent radial bearings protect gearbox | Both clamp joints need1.35Nm holding verification;flexure life/misalignment capability not quantified by published product page |
| Motor stator →37mm stock clamp → two M4 feet/pedestals → Q01 |1.35Nm requires364.9N wrap normal force if assumedfriction0.2;torque-only foot couple±42.2N at32mm spacing | Exact stock mount and M4 engagement retained;published clamp page has no holding-torque rating;inspect grip,full foot contact and thread depth |
| Q01 saddle/floor/walls → moving pivot and spring roots | Ten actual CAD transverse sections;radial load distributed at both bearing stations and stator torque at motor station;lid absent from stiffness model | Gross section results below;does not resolve local3D pedestal/ear/fillet stresses |
| Moving ears → igus bushes → shoulder pins → fixed drops | Front pivot can exceed150N. Cold/hot running fit,positive capture,axial freedom and full shoulder seats checked separately | Shoulder/register contact is necessary;175.9MPa K2 journal sensitivity at242.0N and7.5mm arm. No pin proof/fatigue rating without actual material data;do not accept loose standard-tolerance registers |
| Fixed pivot/stop → Q03/Q06 root → clamp/jaw | Correlated pivot and stop vectors applied together at their actual interfaces;26sections per drop | Rounded roots retained. Local independent150N screens remain sensitivity checks,not substitute for this force balance |
| Both spring hooks → contoured2mm lips →3mm roots → floor/drop feet | Existing81.703N mount sensitivity exceeds selected30.99N spring max;four seats and60motion/shift combinations checked | Retain free rocking and actual throat≥2.30mm;wear,hook retention and hot spring-force calibration are physical checks |
| Rear Q06 → shim →3/8bolt/nut face → stock clamp → tube | Calculated joint wrench and friction/preload sensitivity below;complete pad/bolt seats and socket path checked | Hanger axial rating is not a torsion/grip or boss-moment rating;installed proof required |
| Front Q03/Q05 jaws → two M4 bolts → old lower yoke leg → old tube screws | Same two-bolt jaw and complete nut/thread engagement;local jaw sensitivity retained but older187.5N example is not the new242N pivot maximum;the correlated jaw wrench and preload sensitivity below govern this review | Old casting/strip,contact friction,preload,prying and old tube-screw condition remain unqualified;do not remove either jaw bolt |
| Tube/yoke → existing swivel → carrier/frame;pulley → old screw/linkage → windows | Correct pivot topology and sampled site sweep retained | No old-metal section properties,thread lead/efficiency,window force or actual travel data establish strength. Preserve endpoint,current,time and thermal cutoffs;module release stops are not window travel limits |
| Cover → four screws/rim bosses | Self-weight and handling only;no mechanism torque or bracket-stiffness credit | Closing the channel improves shielding;it is not a sealed or thermally qualified enclosure |

## Actual section screens

| Part | Maximum K2 combined screen | Interpretation |
|---|---:|---|
| Machined_rear_drop | 45.7 MPa | Conditional gross-section screen below200MPa comparison threshold |
| Machined_front_drop | 49.4 MPa | Conditional gross-section screen below200MPa comparison threshold |
| Machined_body | 150.1 MPa | Conditional gross-section screen below200MPa comparison threshold |

These use actual net section integrals,linear bending,direct shear and conservative rectangular torsion sensitivities. The housing torsion idealization uses verified parallel floor strips without credit for tall sidewalls or cover. The200MPa threshold is an engineering comparison value,not a certified70°C yield or a safety factor. These static screens do not predict fillet peaks,fatigue,assembly stiffness or machining forces. The low correlated root values versus the arbitrary-direction150N envelope result from actual vector correlations;they do not justify thinning the roots. The shorter circular rear transition increases that independent-direction screen from Q14's120.73to186.28MPa;front is100.59MPa. Both remain below the preselected200MPa comparison threshold,but Q15 is not claimed stronger than Q14. This tradeoff simplifies cutter geometry while retaining the thicker webs;physical fatigue remains unqualified.

## Joint grip and preload demands

With assumed friction0.2,the rear pad needs up to1369N compression in a full-contact/no-lift sensitivity,and626N in a combined sliding/twisting sensitivity. The front jaw total is1537N/no-lift and1123N/friction. The first is an annular10/16mm pad idealization,the second a30x22mm jaw-contact idealization. They are separate worst cases,not additive bolt instructions. Full-contact is conservative;partial contact/prying would need a joint model. The output records full governing wrenches. No tightening torque is prescribed from these numbers:actual fastener grade,nut/boss strength,strip compliance,friction and allowable pressure have not been established.

Acceptance for these joints is therefore explicit:an inspected preload/torque method accepted for the actual clamp/old metal,and an installed reversible load test at the selected service/proof envelope with witness marks showing no rotation,sliding,pad lift or loosening. Proof does not establish fatigue life. The motor clamp,hub and coupling need equivalent torque holding/free-rotation checks,including hot repeat checks. Do not translate the hanger's180lbf support rating into these capacities.

## Simplification decisions

Implemented:remove the obsolete continuous lid channel;replace it with local front-pivot and rear screw-withdrawal openings. Replace the long elliptical root transitions with circularR6 rear/R3 front fillets. No new piece or fastener. These retain thicker webs and pass both independent-direction and correlated load screens;no measured machining-cost saving is claimed.

Retain both pivot stations:they react the wheel's overhung moment and prevent pitching. Retain both front jaw bolts:they clamp the strip and resist rocking. Retain the coupling:the independent stock motor and integral bearing axes need misalignment accommodation. Retain rear bearing float,precision fits,root haunches and sidewall/floor sections. Deleting these would exchange visible simplicity for an uncontrolled joint or worse shaft load.

The next useful manufacturing simplification is the four contoured spring seats. A stock wear sleeve or simpler pinned spring interface could remove small three-dimensional machining operations,but no compatible part or cheaper proven replacement is selected in this revision. A flat roof would simplify Q02 but needs a height/clearance redesign;the current17mm ramp remains for compactness. One combined motor/sensor cable might remove a gland but introduces new cable/EMI/thermal verification and is not adopted. These are ranked design options,not undocumented geometry changes. See SENDCUTSEND_FEASIBILITY.md for the recommended fabrication route.

Primary joint pages rechecked2026-10-15:[ServoCity coupling](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/),[37mm motor mount](https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/). Their public descriptions establish interfaces and intended use,not a numeric holding-torque guarantee. Axle,bearing,clamp and thermal primary evidence remains in the existing research audits. No physical testing or supplier acceptance is represented.
