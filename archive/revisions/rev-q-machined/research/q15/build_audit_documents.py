from pathlib import Path
import json,math,hashlib
r=Path(__file__).resolve().parents[2];d=json.loads((r/'output/load_path_checks.json').read_text());m=json.loads((r/'machining/manifest.json').read_text());p=json.loads((r/'cad/parameters.json').read_text());sha=hashlib.sha256((r/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
assert d['native_sha256']==sha,'Run final load-path audit before building reports'
# Primary policy facts, deliberately kept separate from our CAD inferences.
facts={'retrieved':'2026-10-15','url':'https://sendcutsend.com/guidelines/cnc-machining/','primary':True,'material':'6061-T6','axes':[3,'3+2',5],'bounds_min_mm':[12.7]*3,'bounds_max_mm':[177.8,177.8,304.8],'size_and_position_tolerance_mm':.127,'custom_tolerances':False,'drawings_used_only_for_tapping':True,'single_solid_step':True,'minimum_cutout_mm':3.175,'minimum_internal_radius_mm':1.5875,'minimum_drilled_hole_mm':1.597,'wall_thickness_recommendation_ratio':1/8,'supported_wall_height_thickness_example_ratio':10,'wall_corner_radius_recommendation_height_ratio':1/5,'M12x1_5_in_thread_table':False,'M12x1_75_in_thread_table':True,'smallest_listed_ball_end_mill_diameter_mm':3,'default_edge_break_mm':.254,'supplier_upload_or_acceptance':False}
(r/'research/q15/sendcutsend_policy.json').write_text(json.dumps(facts,indent=2)+'\n')
parts=[]
for x in m['parts']:
 dims=sorted(x['dimensions_mm']);lo=facts['bounds_min_mm'];hi=facts['bounds_max_mm']
 parts.append({'id':x['id'],'material':x['material'],'sorted_bounds_mm':dims,'size_within_milling_bounds':all(a>=b and a<=c for a,b,c in zip(dims,lo,hi)),'material_supported_for_milling':x['material']=='6061-T6'})
dfm={'native_sha256':sha,'as_finished_sendcutsend_compatible':False,'supplier_acceptance':False,'parts':parts,'bearing_bore':{'required_mm':[19.010,19.021],'modeled_mm':19.0155,'SCS_size_band_mm':[19.0155-.127,19.0155+.127],'oversize_cannot_be_fixed_by_boring':True,'recommended_near_net_bore_diameter_mm':18.7,'proposed_near_net_diameter_band_mm':[18.7-.127,18.7+.127],'near_net_revision_prepared':False},'pivot_quote_pilot':{'nominal_mm':7.8,'size_band_mm':[7.8-.127,7.8+.127],'below_finished_min_8mm':7.8+.127<8,'position_still_needs_finish_alignment':True},'front_haunch':{'minimum_radius_mm':p['front_root_haunch_spread_each_side_mm']**2/p['front_root_haunch_reach_mm'],'below_published_minimum_internal_radius':False},'rear_haunch':{'minimum_radius_mm':6.0},'main_tub_wall':{'height_mm':-58-(p['roller_center_y_mm']-27),'thickness_mm':5,'height_to_thickness':(-58-(p['roller_center_y_mm']-27))/5,'recommended_thickness_at_one_eighth_height_mm':(-58-(p['roller_center_y_mm']-27))/8,'plan_internal_radius_mm':12,'height_divided_by_5_mm':(-58-(p['roller_center_y_mm']-27))/5},'threads':{'body_gland':'M12x1.5 not in CNC table;do not substituteM12x1.75','body_cover':'M4x0.7 listed,but blind-depth/major-diameter setup must be corrected for checkout','drop_pivot':'M5x0.8 listed;matched register and alignment still need finishing'},'spring_seats':'ContouredR3.4 bore,2+/-0.05lip,R0.2rims and internal reverse-side access require DFM redesign or precision-shop process;not accepted by a valid STEP alone','quote_file_scope':'Current machine review exports still reflect precision-finished geometry except8H7 pivot pilots;not SCS near-net manufacturing instructions.'}
(r/'output/sendcutsend_checks.json').write_text(json.dumps(dfm,indent=2)+'\n')
rows=[]
for name in ['Machined_rear_drop','Machined_front_drop','Machined_body']:
 q=d['section_screens'][name]['worst'];rows.append(f"| {name} | {q['K2_screen_MPa']:.1f} MPa | Conditional gross-section screen below200MPa comparison threshold |")
joint=d['joint_demands'];rear=joint[0];front=joint[1]
pin=max(d['max_pivot_N']);sigma=32*pin*7.5/(math.pi*5.975**3);tau=pin/(math.pi*5.975**2/4);pinvm=2*math.sqrt(sigma**2+3*tau**2)
extra={'native_sha256':sha,'pin_sensitivity':{'radial_N':pin,'cantilever_from_register_face_mm':7.5,'minimum_shoulder_diameter_mm':5.975,'K2_gross_von_mises_MPa':pinvm,'no_strength_claim_without_purchased_pin_material':True},'bearing_housing_average_pressure_MPa':d['maximum_bearing_N']/(19*6),'moving_bush_average_projected_pressure_MPa':pin/(5.975*2),'motor_torque_Nm':1.35,'motor_clamp_wrap_normal_demand_mu02_N':1350/(18.5*.2),'motor_two_foot_force_from_torque_each_N':1350/32,'cover_structural_credit':False,'mechanism_joint_capacity_qualified':False}
(r/'output/joint_demand_checks.json').write_text(json.dumps(extra,indent=2)+'\n')
text=f'''# Q15 load-path audit — 2026-10-15

This audit traces every mechanism load connection. It is a completed analytical/design review,not a physical qualification. Sources,nominal geometry and assumptions are distinguished below. Native fingerprint:`{sha}`. Re-run `audit/check_load_paths.py` and the normal geometry/interface checks after changing geometry.

## Force balance and scope

{d['case_count']} correlated rigid-body cases close all six force/moment balances to1e-8N/1e-7Nmm. Cases include both drive directions at5lbf tangential effort and1.35Nm motor torque,150N resultant radial wheel sensitivity,±10N axial tire sensitivity,three modeled housing angles,mass1.2/1.6kg,CG X±10/Z-125..-60 and assumedY=-90mm. These are engineering bounds to test sensitivity,not measured mass/CG/force. The release endpoint is8.9degrees. Either stop can carry the entire reaction;either pivot can take axial load. Tire normal force is solved from moment balance in drive cases rather than setting it to5lbf/friction. Spring forces use the catalog reference curve,not a hot calibrated curve.

The drive-case normal force is{d['operating_normal_range_N'][0]:.1f}–{d['operating_normal_range_N'][1]:.1f}N. At5lbf alone,the normal range is{d['five_lbf_drive']['normal_range_N'][0]:.1f}–{d['five_lbf_drive']['normal_range_N'][1]:.1f}N and required traction coefficient reaches{d['five_lbf_drive']['maximum_required_traction_coefficient']:.3f}. This shows why spring preload,friction and reversal matter. At5lbf tangent,the required traction coefficient varies with pose and weight;the low-normal cases may slip. A numerical preload is not a traction test. With a150N radial wheel envelope,bearing reactions reach{d['maximum_bearing_N']:.1f}N;the overhang amplifies internal load. Pivot reactions reach rear{d['max_pivot_N'][0]:.1f}/front{d['max_pivot_N'][1]:.1f}N. Individual stop reactions reach{max(d['max_stop_N']):.1f}N;selected spring reference stays below{d['maximum_spring_N']:.2f}N. Maxima occur in different cases and must not be summed as one load case.

## Complete load map

| Connection | Load and verification | Assessment |
|---|---|---|
| Tire → pulley rim | Traction,radial preload,reversal and shaft torque;old rim contact and user5lbf remain estimates | Tire compression,grip,wear and hot service require bench testing;slip is not a guaranteed overload limiter |
| Tire → HD Nub → axle | Four wheel screws and stock D-bore hub transfer torque;hub/spacer engagement checked in CAD | Keep full10mm hub engagement;verify screw retention and1.35Nm torque holding on actual shaft;no supplier joint rating invented |
| Axle → two F626 bearings | Overhung reactions above;unchanged certified17-4H1025 axle exact D/runout audit | Static axle screen remains412.1MPa at150N/1.35Nm with K2 against900MPa assumed allowance;cyclic/fatigue margins are not certified |
| Bearings → integral Q01 saddle | {extra['bearing_housing_average_pressure_MPa']:.2f}MPa gross projected pressure using19x6mm;flange seating and bore tool path checked | Precision seats/front retention/rear axial float essential;average pressure does not resolve local contact or creep |
| Motor rotor → flexible coupling → axle | Motor shaft12.5mm and axle11mm insertion;1.5mm shaft-tip gap;independent radial bearings protect gearbox | Both clamp joints need1.35Nm holding verification;flexure life/misalignment capability not quantified by published product page |
| Motor stator →37mm stock clamp → two M4 feet/pedestals → Q01 |1.35Nm requires{extra['motor_clamp_wrap_normal_demand_mu02_N']:.1f}N wrap normal force if assumedfriction0.2;torque-only foot couple±{extra['motor_two_foot_force_from_torque_each_N']:.1f}N at32mm spacing | Exact stock mount and M4 engagement retained;published clamp page has no holding-torque rating;inspect grip,full foot contact and thread depth |
| Q01 saddle/floor/walls → moving pivot and spring roots | Ten actual CAD transverse sections;radial load distributed at both bearing stations and stator torque at motor station;lid absent from stiffness model | Gross section results below;does not resolve local3D pedestal/ear/fillet stresses |
| Moving ears → igus bushes → shoulder pins → fixed drops | Front pivot can exceed150N. Cold/hot running fit,positive capture,axial freedom and full shoulder seats checked separately | Shoulder/register contact is necessary;{pinvm:.1f}MPa K2 journal sensitivity at{pin:.1f}N and7.5mm arm. No pin proof/fatigue rating without actual material data;do not accept loose standard-tolerance registers |
| Fixed pivot/stop → Q03/Q06 root → clamp/jaw | Correlated pivot and stop vectors applied together at their actual interfaces;26sections per drop | Rounded roots retained. Local independent150N screens remain sensitivity checks,not substitute for this force balance |
| Both spring hooks → contoured2mm lips →3mm roots → floor/drop feet | Existing81.703N mount sensitivity exceeds selected30.99N spring max;four seats and60motion/shift combinations checked | Retain free rocking and actual throat≥2.30mm;wear,hook retention and hot spring-force calibration are physical checks |
| Rear Q06 → shim →3/8bolt/nut face → stock clamp → tube | Calculated joint wrench and friction/preload sensitivity below;complete pad/bolt seats and socket path checked | Hanger axial rating is not a torsion/grip or boss-moment rating;installed proof required |
| Front Q03/Q05 jaws → two M4 bolts → old lower yoke leg → old tube screws | Same two-bolt jaw and complete nut/thread engagement;local jaw sensitivity retained but older187.5N example is not the new242N pivot maximum;the correlated jaw wrench and preload sensitivity below govern this review | Old casting/strip,contact friction,preload,prying and old tube-screw condition remain unqualified;do not remove either jaw bolt |
| Tube/yoke → existing swivel → carrier/frame;pulley → old screw/linkage → windows | Correct pivot topology and sampled site sweep retained | No old-metal section properties,thread lead/efficiency,window force or actual travel data establish strength. Preserve endpoint,current,time and thermal cutoffs;module release stops are not window travel limits |
| Cover → four screws/rim bosses | Self-weight and handling only;no mechanism torque or bracket-stiffness credit | Closing the channel improves shielding;it is not a sealed or thermally qualified enclosure |

## Actual section screens

| Part | Maximum K2 combined screen | Interpretation |
|---|---:|---|
'''+ '\n'.join(rows)+f'''

These use actual net section integrals,linear bending,direct shear and conservative rectangular torsion sensitivities. The housing torsion idealization uses verified parallel floor strips without credit for tall sidewalls or cover. The200MPa threshold is an engineering comparison value,not a certified70°C yield or a safety factor. These static screens do not predict fillet peaks,fatigue,assembly stiffness or machining forces. The low correlated root values versus the arbitrary-direction150N envelope result from actual vector correlations;they do not justify thinning the roots. The shorter circular rear transition increases that independent-direction screen from Q14's120.73to186.28MPa;front is100.59MPa. Both remain below the preselected200MPa comparison threshold,but Q15 is not claimed stronger than Q14. This tradeoff simplifies cutter geometry while retaining the thicker webs;physical fatigue remains unqualified.

## Joint grip and preload demands

With assumed friction0.2,the rear pad needs up to{rear['worst_no_lift']['no_lift_preload_bound_N']:.0f}N compression in a full-contact/no-lift sensitivity,and{rear['worst_friction']['combined_friction_preload_bound_N']:.0f}N in a combined sliding/twisting sensitivity. The front jaw total is{front['worst_no_lift']['no_lift_preload_bound_N']:.0f}N/no-lift and{front['worst_friction']['combined_friction_preload_bound_N']:.0f}N/friction. The first is an annular10/16mm pad idealization,the second a30x22mm jaw-contact idealization. They are separate worst cases,not additive bolt instructions. Full-contact is conservative;partial contact/prying would need a joint model. The output records full governing wrenches. No tightening torque is prescribed from these numbers:actual fastener grade,nut/boss strength,strip compliance,friction and allowable pressure have not been established.

Acceptance for these joints is therefore explicit:an inspected preload/torque method accepted for the actual clamp/old metal,and an installed reversible load test at the selected service/proof envelope with witness marks showing no rotation,sliding,pad lift or loosening. Proof does not establish fatigue life. The motor clamp,hub and coupling need equivalent torque holding/free-rotation checks,including hot repeat checks. Do not translate the hanger's180lbf support rating into these capacities.

## Simplification decisions

Implemented:remove the obsolete continuous lid channel;replace it with local front-pivot and rear screw-withdrawal openings. Replace the long elliptical root transitions with circularR6 rear/R3 front fillets. No new piece or fastener. These retain thicker webs and pass both independent-direction and correlated load screens;no measured machining-cost saving is claimed.

Retain both pivot stations:they react the wheel's overhung moment and prevent pitching. Retain both front jaw bolts:they clamp the strip and resist rocking. Retain the coupling:the independent stock motor and integral bearing axes need misalignment accommodation. Retain rear bearing float,precision fits,root haunches and sidewall/floor sections. Deleting these would exchange visible simplicity for an uncontrolled joint or worse shaft load.

The next useful manufacturing simplification is the four contoured spring seats. A stock wear sleeve or simpler pinned spring interface could remove small three-dimensional machining operations,but no compatible part or cheaper proven replacement is selected in this revision. A flat roof would simplify Q02 but needs a height/clearance redesign;the current17mm ramp remains for compactness. One combined motor/sensor cable might remove a gland but introduces new cable/EMI/thermal verification and is not adopted. These are ranked design options,not undocumented geometry changes. See SENDCUTSEND_FEASIBILITY.md for the recommended fabrication route.

Primary joint pages rechecked2026-10-15:[ServoCity coupling](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/),[37mm motor mount](https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/). Their public descriptions establish interfaces and intended use,not a numeric holding-torque guarantee. Axle,bearing,clamp and thermal primary evidence remains in the existing research audits. No physical testing or supplier acceptance is represented.
'''
(r/'LOAD_PATH_AUDIT.md').write_text(text)
text='''# SendCutSend feasibility — Q15,2026-10-15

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
'''
(r/'SENDCUTSEND_FEASIBILITY.md').write_text(text)
(r/'research/q15/SUPPLIER_QUESTIONS.md').write_text('''# Supplier review questions — draft,not sent

Please review the individual Q01_body,Q03_front_drop,Q06_rear_drop STEP files and Q15 interface specification before quoting.

1. Can your service finish and inspect19.010–19.021mm coaxial bearing seats,8H7 pivot housings,matched6mm shoulder registers and≤0.020mm paired-axis error? If not,will you quote deliberate undersize pilots for secondary precision finishing? The current files are not a complete near-net revision.
2. Can the two internal Q01 contoured spring bores be cut from both sides with the actual holder/fixture? State the proposed approach;2.00±0.05mm lips,R3.4 bore relief andR0.2rims matter for hook fit.
3. Will the current5mm/58.4mm tall tub walls remain dimensionally stable? What wall support or thickness change would reduce cost and scrap risk?
4. Can the frontR3 and rearR6 root fillets be produced with ordinary cutter paths?
5. Can you produceM12x1.5 cable-entry threads with≥6mm usable thread,plus specified blindM4/M5 depths? Do not substituteM12x1.75.
6. Quote Q02 thin stepped lid separately. Q05 keeper can be flat-cut. Q04 is a separate certified17-4PH H1025 precision axle;do not quote it in6061.

No upload,order or disclosure authorization is inferred from this draft.
''')
print('Wrote load-path and SendCutSend feasibility reports')
