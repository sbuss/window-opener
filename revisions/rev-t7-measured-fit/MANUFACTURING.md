# T7 assembly and fabrication

Use [this revision's upload guide](sendcutsend/UPLOAD_GUIDE.md) and matching [STEP/DXF ZIP](output/sendcutsend_rev_t7.zip). T6's old supplier cart is not updated and must not be used as a T7 order.

## Custom metal

S01: 0.187 inch 5052-H32, five 90° bends, R6.35 mm, K0.43. Four underside drive countersinks use the 0.315/0.164 inch, 90° preset; only the two 3.41 mm prep holes in the top returns are M4×0.7 tapped. Quote STEP contains minor bores; finished reference and native include countersinks. The spring slot center is Z = −61.81 mm, with ±3 mm adjustment. The hinge slots stay 4.8×6.8 mm, along X.

S02: 0.125 inch 304 stainless, one 93° bend from flat, R3.81 mm, K0.38. New developed blank is about 66×57.6571 mm; follow the exact files and manifest. Tube contact plane is Y = −13.5 mm. Hinge axis is Y = −51.1338 mm, Z = −165.2 mm. Stock National N222-422 U-bolt and supplied nuts remain. Verify actual seating and tightening on the 27 mm bare tube, not the 34.7 mm hardware region.

S03/S04: 0.125 inch 6061-T6 flat cut, respectively 66×45 mm and 56×22 mm. No taps or countersinks. Flat profiles are unchanged from T6, but their assembly positions follow the measured lower leg and front station. The files are re-exported from T7. Keep their stock finishing washers and M4 nuts.

## Screws and drive

Retain eight M4×20 DIN7991 screws (two motor, two jaws, four hinge), four M4×12 (two bearing mount, two top cover) and one M5×70 spring adjuster. Flat-head overall length includes its head. Stock OEM wheel/clamp screws remain as supplied. Do not change head standard/envelope without checking seats; do not countersink plastic.

Motor feet use 10 mm metal spacers; stock bearing clamp uses 3 mm spacers. Both reference the same flat floor. Shaft center is 27 mm above that floor and Y = −88.05 mm relative to the pulley. Nominal purchased thread engagement is 5.2507 mm at the motor and 4.2507 mm at the bearing mount. Preserve the 60 mm D shaft, 12.5/11 mm coupling engagement, 1.5 mm shaft-end gap and 0.10–0.30 mm cold axle endplay. Dry-fit without side-forcing the shafts; shim only after recalculating screw engagement. No bearing adhesive.

Front jaw/keeper grip the 4.48 mm lower yoke leg. Upper keeper face is Y = −26.85 mm; lower jaw bottom is Y = −34.505 mm. Two M4×20 screws use WFNSH4SS finishing washers below the plate and DIN934 nuts above the keeper; nominal projection past the nut is 3.47 mm. Minimum modeled collar/keeper clearance is 2.165 mm.

## Spring and hinge

The M5×70 adjuster and its stock WFNSH5SS top finishing washer move to X = −18, Z = −61.81. Head face is Y = −28.33 mm, tip Y = −98.33 mm. Retain the two M5 all-metal locking nuts and three M5 flat washers. Initial coil length remains 22.5 mm; the 20 mm McMaster 92871A063 internal stop remains. Support/unload before adjustment. The spring bears on metal, not ASA.

The exact GN237-AL-30-30-A-EL hinge, factory pin and four M4 screws/nuts/WF4SS backing washers remain. Translate both hinge leaves together ±1 mm along X for setup; do not shift the drive sideways by opposing the leaves. Tighten all setup joints before operation. Independent checks cover all nine combinations of hinge and spring-slot adjustment extremes. Release travel remains −0.2° to +1.1°.

## Covers and service

Use the newly exported ASA halves. The spring opening has moved and the old hole is closed. Two top M4×12 screws, finish washers and 5 mm metal sleeves retain the overlapping halves; metal carries screw preload and the bottom remains solid. Support the assembly, remove these screws/washers and lift out the two loose sleeves, then separate halves laterally. The nominal removal path and short 2.5 mm hex L-key access are checked. Do not trap wires or force distorted prints. Allow the conduit service loop to follow the existing housing swivel and release movement.

## Site and commissioning

Centered tire overhang is only 0.89 mm per side; check actual centering, wobble and traction. Supplier bend sequence and preview hole operations still need normal quote preflight. Existing carrier/roof/swivel/linkage dimensions and endpoints are not fully measured; sampled CAD motion does not certify real clearance. Confirm window travel, clamp slip, current and temperature on the actual installation. Use the unchanged M1 attended hold-to-run circuit and its actual-linkage end switches. No automatic jam/thermal cutoff is added by this mechanical revision.
