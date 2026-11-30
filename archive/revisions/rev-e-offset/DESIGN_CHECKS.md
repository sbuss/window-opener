# Stiffness screen and transmission assumptions

## Old bent supports

Use a hypothetical 30 N transverse force, shared equally for a simple first screen. Each strap carries 15 N. For a 67 mm cantilever, 12 mm width and 3 mm thickness loaded across its thin direction:

- I = b t³ / 12 = 27 mm⁴.
- Assume E = 68,950 N/mm² (10,000 ksi), consistent with the [OnlineMetals 6061 reference](https://www.onlinemetals.com/en/product-guide/alloy/6061).
- Tip displacement δ = F L³ / (3 E I) = 0.808 mm.

This is larger than the model's 0.25 mm nominal tire compression. The quantities are illustrative assumptions, so that comparison flags sensitivity; it does not predict whether the real wheel would lose contact. Real bracket reactions include the motor weight, wheel-normal force, reversing tangential force, rail torsion, offset arms and clamp/joint compliance. Unequal reactions from the front overhang can make one support load exceed half the total. No finite-element or physical stiffness test was performed.

Rev E changes the load path to paired triangular webs and a closed square rail. The new mount remains an unrated fabricated joint concept. Final fasteners/welds and old-housing strength can dominate its stiffness even if the webs are stiff.

## Belt layout

Two equal 20-tooth pulleys at 3 mm pitch have pitch diameter 20 × 3 / π = 19.099 mm. An open belt gives 180° wrap, or 10 engaged teeth, on each pulley. With equal pulleys:

L = 2 C + π D = 2 × 45 + 60 = 150 mm.

The nominal motor torque used in prior revisions is 0.847 N·m. At a 9.549 mm pitch radius, this implies tight-side minus slack-side tension of about **88.7 N**, before start/jam loads and any service factor. Total bearing side load also includes belt pretension. That is why the input pulley is on a two-bearing shaft and the belt width/rating remains conditional. Ten engaged teeth and a matching pitch do not prove adequate torque capacity.

[SDP/SI's belt design guidance](https://www.sdp-si.com/resources/beltdesignoperations.php) discusses low-speed/high-torque belt selection and tooth engagement. A supplier rating at the actual torque/speed, pretension and duty is still required. The pulley shape shown is a smooth dimensional envelope; no accurate tooth form, set screws or commercial hub fit is asserted.

The equal-pulley ratio retains the existing drive speed and torque ratio, less belt/coupling losses. Motor reversal reverses the roller. The physical end switches remain authoritative because friction slip makes motor turns an unreliable window-position reference.

## What fits versus what is unfinished

Passed checks concern the nominal solid envelopes and sampled movement. They do not validate clamp friction, bolt preload, material fatigue, the housing's condition, local bearing fits, belt tension adjustment, motor heating or jam protection. The upper bearing cartridge needs a common adjustable mounting arrangement so both bearing axes and the motor stay aligned during belt tensioning; it is shown only at its nominal position here.

The release angle is an illustrative service pose. Spring compression geometry is not regenerated, and the spring coil is excluded from release overlap checks. Tire compression and intentional pivot/bearing contacts are also treated separately. The base crank/screw model still omits actual thread geometry and internal travel limits.
