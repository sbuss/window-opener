# Front yoke capture + one rear tube clamp — concept, 2026-10-15

Current Q7 implementation uses frontZ=-65/rearZ=-175,110mm span. See `front_capture_loads.json`; the earlier-35 example below is historical sensitivity. Q03 provides broad lower lands and side pillars; removable Q05 keeper closes the top on two stock spacers. Actual casting contour and co-swivel behavior remain measurement gates.

**Recommend a custom, two-piece captured saddle and keeper on the small external yoke immediately behind the pulley, with one stock Walraven tube clamp farther toward the cap.** This restores a long support span and avoids putting a circular clamp over the housing's bolt strips. It is a plausible mechanical concept, not a released fit or a proof that the existing casting can carry the new loads.

Here “forward C-clamp” means the old apparently cast, bolted C-shaped yoke that surrounds the dark collar behind the pulley. It does **not** mean the bent pulley guard, the fixed carrier channel, the swivel post, the dark collar itself, or the output lead-screw bar clamp. Confirm this interpretation against the actual installation before detailing the front attachment. The photographs do not prove which internal members rotate or exactly how the old yoke joins the tube.

## Why a stock beam clamp is not selected

A focused primary-source check found [Walraven Beam Clamp Model C, 6003208 / TKN8-M8](https://library.walraven.com/repository/rnd/documents/EN-INT/BIS%20Beam%20Clamp%20Model%20C%20-%20K%2020%2005%20%28EN-INT%29.pdf), edition04/2025. It has an M8 attachment, maximum18 mm jaw opening, and nominal38×35 mm B×H dimensions. It is intended for steel construction and uses a hardened screw with a cup-ring point. This exceeds the requested≤30 mm compact envelope and concentrates force at a screw point. Its rating for a steel beam flange cannot qualify an old irregular casting or its narrow edge. Merely covering that point with a loose pad would not establish retention or load distribution. No current compact stock clamp meeting the broad-pad/geometry requirement was established in this focused check; no purchase is recommended from it.

## Concrete captured-saddle arrangement

1. **Broad saddle shoe:** the new bridge terminates in a small split saddle that contacts accessible, broad external yoke surfaces near the roots of the cast arms/strips. Use two separated bearing lands where possible, rather than squeezing one thin tip. The shoe should register against exterior side faces/shoulders as well as the load-bearing face so drive reaction torque cannot simply roll the assembly around a circular tube.
2. **Positive return hooks and keeper:** shallow return features wrap accessible free outer edges of the yoke. A separate keeper closes the entry so the assembly cannot peel off when the contact load reverses. New bolts connect shoe to keeper; they do not enter, replace, loosen or borrow the old housing bolts. Make the keeper removable from the room side so installation does not require axial sliding past the seized bolt heads or removing the pulley.
3. **Spread seating force:** use broad fitted faces and a controlled spacer/stop stack between the new shoe and keeper. Tightening the new bolts should seat the assembly and remove play without bending the old arms together. A thin protective shim may protect a surface but must not be the sole frictional retention or assumed structural bedding. Do not use a set screw, tooth or hook tip to indent the casting. The material and brittleness of the old yoke have not been established.
4. **Adjust to the measured casting:** derive throat, hook return, land spacing, bolt-head pockets and keeper offset from a physical contour/template or measured sample. For concept CAD, keep these explicitly adjustable parameters; do not declare a3–8 mm jaw thickness to be measured. Separate mounting-height adjustment from hook-throat adjustment so fitting the bridge cannot pry on the old yoke.
5. **Rear support:** use one Walraven CR3379028 on an inspected bare circular tube section near **Z=-175 mm**, provisionally. Its20 mm band then occupies[-185,-165], with more room at the cap and swivel than the two-clamp arrangement. Actual clamp closure, boss, fastener insertion and all-around clearance remain inspection items from the clamp audit.

The saddle must capture accessible exterior edges without intruding into the narrow pulley-to-yoke gap. Keep it behind the relevant original yoke face and outside the pulley, cord and tire swept volumes. If positive capture requires a return hook inside a moving gap, or no broad opposing face is accessible without dismantling the old assembly, this particular saddle arrangement is not feasible; use a measured split enclosing bracket around the fixed yoke body or another qualified support rather than forcing a beam clamp onto a thin edge.

This is an added attachment to the old yoke. It does not call for replacing that yoke or removing its seized fasteners.

## Motion and antirotation

- The captured yoke and rear tube clamp must attach to members that **move together through the original housing swivel motion**. Do not tie the new bridge to both the tube/yoke and a fixed carrier or roof member unless the joint is redesigned for that motion.
- The dark collar may be a bearing, worm/hub or rotating member; do not bear on it or assume it is a stationary attachment surface. Verify by slow manual operation while observing the old yoke, collar, pulley and tube.
- The front saddle's side shoulders/paired lands should provide a geometric antiroll reaction. A single hook on one edge plus one rubber-lined rear clamp is still vulnerable to twisting/peel; do not label it positively located unless opposing retention and torque-bearing faces are actually present.
- Carry reversals, tire preload, motor torque, bridge weight and installation loads through the retained front capture. A keeper must resist pull-away load as well as stop a loose saddle from falling.

## Support-span benefit and remaining structural limit

The front contact station is not measured. For sensitivity only, use frontZ=-35 and rearZ=-175:140 mm span. An idealized transverse forceF at pulleyZ=0 gives front reaction+1.25F and rear reaction-0.25F. This is much lower than the opposing+6.17F/-5.17F reactions calculated for two rear clamps at-155/-185. It also shortens the drive's unsupported reach. A front station between-20 and-50 with rear-175 gives approximately+1.13F to+1.40F at the front and-0.13F to-0.40F at the rear.

These are geometry comparisons, not stress, grip or fatigue qualification. The front force now enters the old yoke, whose wall thickness, casting material, cracks, arm roots, bolt retention and existing connection to the tube remain unknown. Do not infer capacity from the old mechanism surviving manual use. Broad contact reduces local pressure but cannot certify the casting. A complete calculation/test must also cover motor torque about the tube, eccentric saddle loading, new keeper/bolt strength, old housing distortion and bearing clearance.

## Measurements needed to make the concept reviewable

Use the new reverse photo and the close ruler photos as geometry references, then record:

- Which exact yoke surfaces remain stationary relative to the tube and which move relative to the pulley/collar.
- Front capture station relative to pulleyZ0; accessible strip/arm width and thickness; root radii; complete outer contour; bolt-head/nut projections; free edge and underside access.
- Available broad bearing areas and their orientation; any cracks, heavy section loss or unsupported slender tips. Do not propose a numerical land footprint before those areas are known.
- Clearance to the rotating pulley, cord, tire path, guard, carrier and swivel through the complete window motion, including keeper installation/removal access.
- Rear bare-tube location/roundness, clamp envelope and stud/bolt insertion.

The next concrete model should show the custom front saddle, keeper and new retention bolts, plus one rear stock clamp. A generic beam-clamp solid on a guessed flat flange would hide the main fit and load-path uncertainties.

No CAD, BOM, source generator or Git history was changed in this task.
