# Rev T front bearing mount: fabrication hold

Reviewed 2026-10-16. **Do not order the Rev T base as drawn.** Its new bearing
flange has not been justified across standard bending tolerances. Native CAD
and geometry exports remain unchanged; this corrects their validation status.

The stock goBILDA 1614 cartridge contains the precision bearing seats. The
10 mm sheet opening only clears the shaft/spacer. Sheet cutting is not being
asked to produce a bearing press fit. However, the cartridge face follows the
front flange angle while the motor clamp sits on the base floor. That makes
bend angle part of drivetrain alignment.

[SendCutSend](https://sendcutsend.com/services/cnc-bending/) publishes ±1° for
these short sheet-metal bends and ±0.015 inch (±0.381 mm) bend-to-edge tolerance.
The latter is a process allowance, not a complete hole-to-floor tolerance
allocation for this part. Do not sum every unrelated base bend into this datum
path, or substitute laser-cut tolerance for formed alignment.

The reproducible [angle-only calculation](check_bend_alignment.py) rotates the
bearing face/axis about the modeled bend center, keeping the motor nominal.
At ±1°, the bearing shaft line differs in height by up to 0.353 mm at the rear
of the 25 mm coupling, and slopes 0.436 mm over its length. These are geometric
line offsets, not a coupling stress calculation or a full tolerance envelope.
Bend location, stock mount heights, sheet flatness/thickness and hole/countersink
errors would also need allocation. See [numeric results](output/bend_alignment_audit.json).

The [exact goBILDA 4002 coupling page](https://www.gobilda.com/4002-series-flexible-clamping-shaft-coupler-6mm-round-bore-to-6mm-round-bore/)
does not state numerical angular/parallel misalignment limits. Its description
as flexible does not establish acceptance of this installation. The countersunk
cartridge screws self-center; the round floor holes allow no controlled motor
height or pitch adjustment. Slots in the floor alone would not solve that.

Nominal clearance, static load, export and bend-tool checks remain valid within
their documented scope. They did not include this alignment stack. A perfect
CAD assembly is not evidence that production parts will align within a coupling's
allowable error. This audit also does not prove the coupling must fail.

Recommended correction: restore a stock bearing floor clamp, with the motor and
bearing supported from the same flat floor, while retaining the useful hardware
standardization elsewhere. This removes the new bend-angle dependency; verify
stock center heights and assembly adjustment in that revision. The preserved
S2 clamp layout is the starting point, not permission to mix S2 and T parts.
No revised geometry or replacement manufacturing release is claimed here.
