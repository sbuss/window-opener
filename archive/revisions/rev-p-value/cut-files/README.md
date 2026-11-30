# SendCutSend instructions — Rev P

**P3 audit: NOT RELEASED for full fabrication.** These are retained prototype cutting masters. Select the stock replacement for discontinued C01 and resolve the pivot retention and bearing bolt-depth issues before a full order. No custom precision clamp is required. Successful upload is not physical design validation. Coupon checks of bushing/captured-nut fits still apply.

Upload the individual DXF files after unzipping. Each file represents ONE part, drawn1:1 in **millimeters**. Set the quantity from the manifest; duplicates are not nested in the file. Check displayed bounding dimensions against `order_manifest.csv` before ordering. No text, construction lines, bend lines, dimensions or kerf compensation are in the cutting files.

| Profiles | Material / thickness | Qty |
|---|---|---:|
| P01_backbone | 6061-T6 aluminum,0.125in (3.175mm) |1|
| P02_fixed_ear | same |2|
| P03_cradle | same |1|
| P04_moving_rib | same |2|
| P05_side_skin | 5052-H32 aluminum,0.063in (1.6002mm) |2|
| P06_rear | 6061-T6 aluminum,0.125in |1|
| P07_front | same |1|
| P08_nose_roof | 5052-H32 aluminum,0.063in |1|
| P09_fit_coupon | 6061-T6 aluminum,0.125in |1 optional first order|

**Services:** laser cutting only. No bends, taps, countersinks, welding or powder coating. Deburr by hand; some small parts may be below supplier deburring-service minimum dimensions. Bare aluminum for first fit. Do not round away tab edges or enlarge nut pockets while deburring.

**Secondary operation NOT performed by a standard laser-cut order:** P02 and P04 each have one7.8mm pilot. Finish each to8 H7 (8.000–8.015mm) for the QFM-0608-03 housing fit. Four finished holes total. Use the coupon to establish the process and verify the manufacturer's current housing-fit recommendation. A drill alone does not guarantee the precision fit. Ream perpendicular in a fixture; do not force a bushing into an undersize or rough laser hole.

P02 has a round fixed spring-anchor hole. P04's straight slot adjusts the moving spring anchor; its separate arcuate slot is the release stop. Both are through-cuts, not engraving. Open T-shaped perimeter slots retain plain M4 hex nuts. The step in a side-skin outline is deliberate.

Critical fit checks:3.175mm sheet in3.675mm nominal locating slots;7mm AF x3.2mm plain M4 nut in7.5 x3.6mm pockets;8H7 finished bearing hole;10mm clamp-bolt clearance. Supplier cut tolerance and actual stock thickness affect clearance. STEP flat solids are supplied in the project for reference; choose the DXF as the cutting master and do not upload the full assembly STEP as a single part.

References: [file checklist](https://sendcutsend.com/faq/do-you-have-a-file-setup-checklist/), [6061 material](https://sendcutsend.com/materials/6061-aluminum/), [kerf guidance](https://sendcutsend.com/faq/what-is-the-size-of-your-laser-kerf/). Supplier preflight/quote has not been run.

Rev P changes P02 and P04 geometry. Other profiles are retained and renamed for a coherent package; do not mix P02/P04 with Rev O spring hardware. No folding savings are assumed.
