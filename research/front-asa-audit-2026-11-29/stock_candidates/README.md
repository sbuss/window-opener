# Stock bearing-mounted spring-anchor candidates

Research only; the current assembly and print files are unchanged.

The selected goBILDA 1614-0016-0006 dual-bearing cartridge is already a stock
aluminum housing with threaded and clearance face holes on the 16 mm pattern.
Supplier price checked 2026-11-29: $9.99. A bracket could attach to these face
holes, retaining the current cartridge and floor clamp. The holes face along
the axle, so a right-angle bracket is needed for the vertical spring tie.
The front face is close to rotating wheel hardware; accessibility is not a
clearance approval.

https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/
https://www.gobilda.com/content/spec_sheets/1614-0016-0006_spec-sheet.pdf

The 1401-0043-0032, $8.99, is a compatible 32 mm bore clamp with four threaded
side holes and four face clearance holes. Its listed price matches the current
1400-0032-0032 clamp ($8.99). Manufacturer lists both clamps as related to the
same cartridge. Unlike the current one-sided mount, the 1401 permits a metal
spring bracket to attach on the opposite side from its floor attachment.

https://www.gobilda.com/1401-series-2-side-2-post-clamping-mount-43mm-width-32mm-bore/
https://www.gobilda.com/content/spec_sheets/1401-0043-0032_spec_sheet.pdf
https://www.gobilda.com/content/step_files/1401-0043-0032.zip
https://www.gobilda.com/1400-series-1-side-2-post-clamping-mount-32mm-bore/

Read-only inspection of the supplier STEP confirms an 8 mm thick clamp and
32 mm spacing between the side-thread positions. The supplier file's bore axis
is Y, and its side holes run along X. Orienting supplier X vertically gives
threaded pairs above and below the bearing, each 21.5 mm from the bore axis.
With the current axle centre at Y=-88.05 mm, the bottom surface would be
Y=-109.55 mm: 5.5 mm above the current floor, versus the current 3 mm spacer.
Thus this is a candidate replacement, not a drop-in verified assembly.

Small stock bracket example: 1216-0001-0001 steel 90 degree bracket, $3.99 per
four-pack, M4 clearance holes. It establishes availability of compact stock
angle hardware; it is NOT yet selected as a verified spring anchor.
https://www.gobilda.com/steel-90-degree-angle-bracket-1-1-4-pack/

Recommended architecture: keep the dual-bearing cartridge, mount a centered
metal spring anchor with two attachment points to the bearing assembly, and
remove the two tall ASA spring posts. Check hole alignment, anti-rotation,
fastener depth, bearing distortion, spring preload, tire/coupler clearance and
lid service path before updating the CAD/BOM/print ZIP. No supplier spring-load
or hot-load rating for this proposed joint was found or inferred.
