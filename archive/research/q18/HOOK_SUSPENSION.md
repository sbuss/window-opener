# Rear hook and single front spring — suspension assessment

The proposed arrangement can eliminate the two internal pivot stations and
their cover openings. The rear attachment must be a **broad, captive hanger**,
rather than a single freely swivelling point hook. It can have ordinary
clearance and rock slightly; it does not need a precision bearing.

This is a completed architecture/load assessment, **not a new dimensional CAD
or fabrication release**. The Q17 native, STEP, manufacturing archive and BOM
remain unchanged. No unmodeled hanger has been substituted into their render.

## Proposed load path

- Rear pipe clamp → fixed metal clamp body/attachment → broad captured hanger
  → enclosure rear wall/floor. The hanger provides two separated bearing
  contacts, positive side/end location and a load-bearing keeper.
- Existing front C-yoke/collar → one tension spring → front of enclosure.
- Enclosure floor → purchased motor/bearing mounts → axle/tire → pulley lips.

The hanger allows a small fore/aft rocking movement about a transverse axis.
It restrains sideways roll, yaw and displacement along the pulley axis. Those
restraints cannot all come from one freely swivelling point hook. Do not use
the purchased clamp's release latch or rubber liner as an assumed structural
crossbar. The detailed hanger-to-clamp interface must use its fixed metal body
or a separately specified attachment.

The cover has no suspension load and needs no pivot-pin access openings. The
wheel mouth and any actual spring passage remain functional openings. The
single flexible conduit and shaded wall controller from Q17 are retained.

## Calculated reactions

`check_hook_suspension.py` balances all six rigid-body force/moment equations.
It reuses Q17's front spring/contact coordinates and assumes a new rear seat
at X=0,Y=-45,Z=-155 mm. The assumed moving mass is1.2–1.6kg;CG bounds and gravity
orientation sensitivities are recorded in the JSON report. The 44–52mm rear
seat width is a study parameter, **not a verified supplier interface**.

At the illustrative90N tire normal force,1.6kg mass and centralCG, the spring
needs116.51N (26.19lbf). The net rear vertical reaction is **10.20N downward**:
the spring can lift the rear, even before drive reversal is considered.
Therefore the rear keeper is a working load path, not merely an anti-drop
accessory. A hook that supports only downward hanging weight is insufficient.

For the user's approximate5lbf pull, the two motor directions require rear
moments of3.58 and5.45Nm in this example. Across44mm contact spacing, one rear
contact needs54.83–74.05N downward reaction. A broad rear seat can react the
couple; an ideal single point hook cannot. Side cheeks must also carry the
horizontal reaction without relying on friction or the conduit.

Across1,728 correlated static cases, required spring force is68.33–158.67N;
maximum individual rear-contact resultant255.83N;maximum keeper downforce
119.51N;maximum rear moment10.78Nm. These are **demands**, not demonstrated
capacities. All force residuals are below2.1e-14N and moment residuals below
3.8e-12Nmm. An algebraic equilibrium solution does not prove a real contact
geometry, clamp grip, section strength, wear life or installed stability.

At90N normal force,22.24N tangential demand needs friction coefficient0.247.
The1.35Nm motor-torque sensitivity needs0.591. The actual tire/lip coefficient
is not known; neither number is a guaranteed traction margin. A150N normal
limit was not silently imported from Q17 as the force achieved by this spring.

## Alignment and motion

This changes the suspension's compliant axis. The old two-station Z-axis
release animation must not be reused as proof of the new transverse rocking
motion. Nominal axle alignment must be adjusted at assembly;large rocking
angles would tilt the tire relative to the pulley.

A first-order155mm-lever sensitivity gives:

| Wheel vertical movement | Pitch | Height difference across22.225mm pulley |
|---|---|---|
|0.5mm|0.185°|0.072mm|
|1mm|0.370°|0.143mm|
|2mm|0.739°|0.287mm|
|3mm|1.109°|0.430mm|

The25.4mm tire is only3.175mm wider than the22.225mm pulley. Full-width tire
coverage allows1.5875mm axial error each side before tolerances, float and
tilt. Positive axial location is therefore necessary. Tire compression and
loaded contact on both lips remain unmeasured;they cannot be assumed to
accommodate the pitch sensitivity. A free-hanging cable or single round eye
provides no adequate axial/sideways location by itself.

## Spring options and simplification

The old21N springs cannot simply be reduced to one:the lever and restraint
scheme have changed. There are stock stainless springs in the required force
range, so this need not become a custom spring project:

- [McMaster8464N326](https://www.mcmaster.com/8464N326/):catalog10mm OD,
  2mm wire,61.6mm free overall length,76.3mm maximum extended length,
  13.61lbf initial tension,2.4lbf/mm reference rate and41.2lbf maximum load.
- [Century80896SCS](https://www.centuryspring.com/shop/80896scs):catalog
  302/304 stainless,19.05mm OD,50.8mm free overall length,13.66N/mm rate,
  5lbf initial tension and40lbf suggested maximum load.

Sources checked2026-10-15. These are **catalog candidates, not authorized
substitutions in the existing BOM**. End-loop geometry, seat span, adjustment,
release travel, supplier force tolerances and hot-service evidence must be
resolved in the detailed new suspension before selection. In particular,
free overall spring length is not the distance between its mounting pins.
Do not stretch/reform a tempered hook to make it fit a thick enclosure wall.
Purchased smooth spring pins/eyes can avoid the previous contoured aluminum
spring-seat machining;their actual dimensions must be represented.

The resulting detail design should delete both old drop brackets, internal
pivot ears, shoulder screws/shims, arc stops and their clearance pockets. It
should use one rear captured hanger, one front spring attachment, and an
ordinary mechanical travel limit if required. Eliminating these features can
reduce machining complexity, but no cost saving or smaller envelope is
claimed until the hanger, spring, assembly sequence and matching CAD exist.

## Verification boundary

The native Q17 SHA256 remains
`489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d`.
The assessment source, inputs and generated results are version controlled.
No geometry was regenerated, so no new export verification is represented.
Existing Q17 verification applies to Q17 only. Neither SendCutSend acceptance
nor physical traction, clamp grip, fit, fatigue or heat qualification has been
obtained for this proposed suspension.
