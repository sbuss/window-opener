# Rev Q3 machining comparison — not an order release

This study compares a machined housing with the preserved Rev P3 flat-panel design. No supplier upload, quote, order, tolerance approval or physical test has occurred. Units are millimeters. Material is 6061-T6 aluminum, uncoated for the dimensional study.

## Files and operations

| Part | Quantity | Quote geometry | Additional work |
|---|---:|---|---|
| Q01 moving tub | 1 | `machining/Q01_body.step` | Four M4×0.7 cover taps, 8 mm thread depth; finish two 7.8 mm pivot pilots to 8 H7 |
| Q02 stepped service cover | 1 | `machining/Q02_cover.step` | Four modeled 90° countersinks; check flatness and seating |
| Q03 fixed bridge | 1 | `machining/Q03_bridge.step` | Finish two 7.8 mm pivot pilots to 8 H7 |

The separate `*_finished_reference.step` files show the intended finished pivot bores. The assembly uses those finished bores. Do not order both variants. The quote ZIP contains only the three pilot-bearing parts, manifest and these instructions; the assembly STEP is for review, not a single machined part. Taps are modeled at major diameter and must be selected explicitly in the supplier's ordering interface. The manifest records their positions and axes.

SendCutSend currently offers CNC machining in 6061, but its standard tolerance is ±0.005 inch (±0.127 mm), not a suitable assumption for an 8 H7 press-fit bushing seat. A local machine shop may quote the finished-reference parts with the required bore fit instead of leaving pilots. Reaming access, alignment and fixturing must be planned before ordering. Do not force bushings into unqualified as-machined holes.

Sources checked 2026-10-14: [CNC service](https://sendcutsend.com/services/cnc-machining/) and [CNC design guidelines](https://sendcutsend.com/guidelines/cnc-machining/). The detailed guidelines and service FAQ disagree about minimum overall part dimensions (0.5 versus 1 inch). The stepped cover is 20 mm tall; confirm its acceptance in preflight. STEP validity is not supplier acceptance.

## Tooling and geometry decisions

Q1 exterior finish: Q01 has a modeled R2 mm fillet around the outside bottom perimeter; Q02 has R0.5 mm along its exposed upper outside perimeter; Q03 has R1 mm along the top and bottom outside perimeter of its main slab. These supplement the existing plan-view corner radii. The cover radius is deliberately small to retain clearance to nearby countersinks. The internal wall-to-floor junctions remain 90 degrees. Mounting seats, cover underside, pivot lands and functional bores are unchanged. Deburr remaining cut edges; do not round precision fits or seating surfaces indiscriminately. The prior Q geometry is retained at Git tag `rev-q-machined-study`.

The 8 mm floor and walls surround an open pocket with R12 inside plan corners. The deep pocket, transverse pivot features and lower counterbores require multiple tool directions/setups. The compact side-wall pivot ears include local 3.175 mm bearing lands to retain the existing bushing/hinge stack; their radiused roots join the 8 mm right wall. Separate low tabs join the left wall and floor and retain the adjustable spring slots. The two full-width internal moving webs are removed; the fixed bridge ears are retained. Functional reliefs clear the bushing flanges, stop sweeps and spring anchors. These lands are not established as fatigue- or overload-qualified merely because the CAD is connected.

A machinist must review cutter reach, pocket aspect ratios, local internal radii, the narrow web reliefs, workholding and deburring. The model has no modeled cutting tools or proven CAM sequence. The thin stepped cover may need special fixturing to control distortion; a formed sheet cover is a sensible later cost comparison. The present cover is intentionally machined to make this a complete three-part comparison.

The motor and roller bearings remain purchased clamping/bearing blocks. This avoids transferring their alignment and bearing fits directly to a general-tolerance housing. Integral pedestals replace six loose spacers. Motor bolts are M4×20 with 6 mm floor grip plus 10 mm pedestal, giving 4 mm nominal engagement. Bearing bolts are M4×12 with 5 mm floor grip plus 3 mm pedestal, also giving 4 mm engagement. Actual thread runout, bolt tolerance and clamp seating must still be checked during assembly.

The bridge uses 22 mm underside counterbores and a conservative 17 mm diameter × 7 mm head envelope. [Atlanta Rod's hex-bolt dimensions](https://atlrod.com/references/technical-information/finished-hex-bolt-dimensions/) list a 3/8-inch head up to 0.650 inch across corners and 0.268 inch high (16.51 × 6.807 mm). This corrects the earlier simplified 14 × 5 mm head. The recess is open at the front edge; actual socket and installation access still require review. The counterbores preserve the previous 3.175 mm pipe-clamp bolt grip. They do not validate the old clamp choice. CADDY 454005 is discontinued; its modeled mounting boss remains a placeholder pending a purchasable stock fitting with a documented connection. A change to M8/M10 hardware requires revising the bridge holes and bolt stack.

Q2 changes the load path from broad transverse webs to localized right-wall ears and left-wall spring tabs. Pivot locations, bushing/stop/anchor hardware and adjustment range are retained. Digital material-continuity checks do not qualify bending stiffness or strength of these ears, the wall, or their roots. Review local wall bending and out-of-plane ear loading before manufacture; no FEA or physical load test has been performed.

Q3 shortens the body/cover rear by12 mm (nominal length230 mm). The rear spring shifts25.175 mm toward the wheel and uses the same stock anchor layout as the front: fixed M4×30/11 mm spacer, moving M4×20/5 mm spacer, with existing nuts/washers. A local bridge underside pocket clears the upper washers. Pivot axis, spring X/Y geometry and spring operating length are retained. The rear wall stays8 mm nominal; actual gland nut, cable bend and tool access are still unmodeled. Confirm those physical envelopes before ordering.

## Assembly and service

1. Qualify the stock pipe clamps and finish the pivot bores before treating the bridge geometry as released. Deburr and verify the cover taps.
2. On the bench, install the retained motor clamp, motor, coupling, bearing posts, shaft, hub and tire on the integrated pedestals. Confirm shaft alignment and free rotation before tightening.
3. Route the motor cable through the rear 12.5 mm gland opening. The new wall is 8 mm thick: the existing 15 mm gland thread has only 2 mm nominal reserve after an approximately 5 mm locknut, before seals/runout. Detailed gland-body, nut/tool and cable-bend clearance are not modeled and remain a release condition.
4. Fit the cover with four M4×10 flat-head screws. Nominal engagement is 7 mm into 8 mm threaded depth; verify purchased head geometry and screw-length tolerance. The candidate DIN 7991 screws are black oxide; choose a documented corrosion-resistant finish before the humid installation.
5. Support the module while installing the pivots and spring connections. The inherited pivot nut/thread stack remains on hold: its 6 mm threaded section has no protrusion beyond a 1 mm washer plus 5 mm nyloc. Resolve that retention stack before operation.
6. For servicing, power off, support the module, unload/remove the springs and remove pivot retention. Withdraw the pins toward negative Z through the access slots. Detach the moving module and remove its four cover screws on the bench. The cover is not claimed removable straight upward while trapped under the fixed bridge.

Saved checks sample pin withdrawal against the three new machined parts and cover lifting against the moving assembly after detachment. They do not establish hand/wrench clearance, removal of every individual motor fastener, or every continuous assembly path.

## Loads and environment

The wheel reaction passes through the two purchased bearing posts into the tub floor and integral side-wall pivot supports. The motor torque reacts through its purchased clamp into the same floor. Hinge and spring forces pass through the fixed bridge into two stock housing clamps; the original housing swivel still carries the complete assembly. The cover is not relied on as the primary motor support. Integral walls remove the former panel-joint slip interfaces, but the openings and removable cover prevent assuming an ideal closed torsion box. No numerical stiffness improvement is claimed without a structural analysis and a load case for the old housing.

The mass calculation uses CAD solid volume and nominal density, not a scale measurement. The conditional spring calculation adds the changed parts' gravity moment to the prior design's assumptions. Its approximately 21.2 N per spring target is not a verified force at the modeled spring length. Friction, 5 lbf operating effort, housing strength, total moving mass/CG, spring fatigue and grip still require testing. No FEA or load rating is supplied.

This is a partial dust/sun guard with openings around the tire, springs and pivots. It is not sealed or IP-rated. Aluminum conductivity alone does not prove acceptable motor temperature in direct sun. Keep controls separate and shaded, retain service access, and test temperatures and cable motion. End limits and a latched jam/runtime cutoff are still required; the inherited electronics are not a commissioned protection system.
