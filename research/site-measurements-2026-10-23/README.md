# Site measurements received 23 October 2026

| Dimension | New user measurement | Previous T6 geometry |
| --- | ---: | ---: |
| Vertical C-yoke lower-leg metal thickness | 4.48 mm | 4.00 mm assumed |
| Pulley overall width across outer lips | 23.62 mm | 22.225 mm from earlier tape reading |
| Clear pulley groove opening | 9.93 mm | Earlier approximate 1/4–3/8 inch |
| C-yoke strip width | 16.51 mm | 30 mm from earlier estimate |
| Outside envelope where yoke attaches to tube | 34.7 mm | Do not substitute this for bare tube OD |
| Bare rear tube diameter | 27 mm | 27.3747 mm inferred from circumference |
| Pulley edge to yoke center | 25 mm | Front capture station previously 31 mm from pulley midplane |

These caliper measurements supersede the earlier reports. They do not measure pulley outside diameter or the separate gap between the yoke's lower leg and the dark collar. Original photo paths and hashes are in `measurements.json`; measurement resolution is not a statement of instrument accuracy.

The existing two 3.175 mm jaws accommodate 4.48 mm within the previously screened 3–5 mm range. With a 2.5 mm finish washer, 3.2 mm nut and M4×20 screw, nominal projection beyond the nut is 3.47 mm. Keepers/nuts must move 0.48 mm farther apart than in the nominal T6 visualization. This is a stack calculation, not a clamp-grip test.

The purchased tire's nominal 25.4 mm width still spans the two outer lips. Centered overhang drops from 1.5875 mm to **0.89 mm per side**. The tire does not enter the 9.93 mm groove. Actual tire width, edge shape, pulley wobble and centering must establish reliable contact; 0.89 mm is not a certified installation tolerance.

The new 16.51 mm strip width supersedes the earlier 30 mm estimate. The 34.7 mm dimension is treated as the local envelope over the attached yoke hardware, while the rear U-bolt must seat on the **27 mm bare tube**. Relative to the prior 27.9 mm minimum accepted U-bolt inside width, that leaves 0.9 mm nominal diametral clearance. This does not verify the actual U-bolt, available patch or clearance around nearby bolts. The bare-tube photo reads 27.01 mm; the user's reported 27 mm is retained without adding false precision.

Assuming the 25 mm station measurement begins at the **tube-side outer pulley face**, the yoke center is **25 + 23.62/2 = 36.81 mm behind the pulley midplane**, or Z = −36.81 mm. This is 5.81 mm farther toward the capped tube than T6's −31 mm front-capture reference. The datum interpretation is conditional; do not silently equate an edge measurement to a center-plane measurement. This shift is comparable to the 6 mm total spring-slot travel and cannot be declared accommodated by that slot; the complete front attachment geometry must be updated and checked when the datum and contact height are resolved.

Next critical front-fit measurement: the minimum clear opening between the **top of the yoke's lower leg and the dark collar**, across the jaw insertion path. The 3.175 mm upper jaw plus a 1 mm installation allowance targets at least 4.175 mm opening. Still needed: usable flat contact length, direct pulley OD/runout, the second perpendicular rear-tube diameter, clear mounting patch length and rear station, front contact height and swept frame/linkage clearances. Confirm which pulley face is the start of the 25 mm measurement.

The T6 native model, exports and saved supplier quote are preserved unchanged while these outstanding site dimensions are collected. They still contain the old nominal context dimensions and are not a release for the newly measured site. No stock replacement or supplier cart edit is made by this measurement-only milestone. Reproduce the arithmetic with `python3 research/site-measurements-2026-10-23/check_measurements.py`; see `fit_delta.json` for results. No geometry is regenerated and physical commissioning remains outstanding.
