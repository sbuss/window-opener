# Site measurements received 23 October 2026

Applied in [T7 measured CAD](../../revisions/rev-t7-measured-fit/README.md). The calculations below preserve the measurement-stage comparison against T6.

| Dimension | New user measurement | Previous T6 geometry |
| --- | ---: | ---: |
| Vertical C-yoke lower-leg metal thickness | 4.48 mm | 4.00 mm assumed |
| Pulley overall width across outer lips | 23.62 mm | 22.225 mm from earlier tape reading |
| Clear pulley groove opening | 9.93 mm | Earlier approximate 1/4–3/8 inch |
| C-yoke strip width | 16.51 mm | 30 mm from earlier estimate |
| Outside envelope where yoke attaches to tube | 34.7 mm | Do not substitute this for bare tube OD |
| Bare rear tube diameter | 27 mm | 27.3747 mm inferred from circumference |
| Pulley edge to yoke center | 25 mm | Front capture station previously 31 mm from pulley midplane |
| Minimum gap above lower yoke leg for upper jaw | 5.34 mm | Previously unknown |
| Pulley outside diameter | 126 mm | 128.7324 mm inferred from circumference |
| Tube centerline to top of lower yoke leg | 26.85 mm | 26 mm assumed |
| Tube-side pulley lip to start of clear rear tube | 90 mm | Photo-estimated zone |
| Clear tube continuing beyond that start | Approximately 12 inches / 304.8 mm | Old cap position was estimated |

These measurements supersede the earlier reports. Original photo paths and hashes are in `measurements.json`; measurement resolution is not a statement of instrument accuracy. The user subsequently supplied the jaw gap and direct pulley OD as text readings.

The existing two 3.175 mm jaws accommodate 4.48 mm within the previously screened 3–5 mm range. With a 2.5 mm finish washer, 3.2 mm nut and M4×20 screw, nominal projection beyond the nut is 3.47 mm. Keepers/nuts must move 0.48 mm farther apart than in the nominal T6 visualization. This is a stack calculation, not a clamp-grip test.

The purchased tire's nominal 25.4 mm width still spans the two outer lips. Centered overhang drops from 1.5875 mm to **0.89 mm per side**. The tire does not enter the 9.93 mm groove. Actual tire width, edge shape, pulley wobble and centering must establish reliable contact; 0.89 mm is not a certified installation tolerance.

The new 16.51 mm strip width supersedes the earlier 30 mm estimate. The 34.7 mm dimension is treated as the local envelope over the attached yoke hardware, while the rear U-bolt must seat on the **27 mm bare tube**. Relative to the prior 27.9 mm minimum accepted U-bolt inside width, that leaves 0.9 mm nominal diametral clearance. This does not verify the actual U-bolt, available patch or clearance around nearby bolts. The bare-tube photo reads 27.01 mm; the user's reported 27 mm is retained without adding false precision.

Assuming the 25 mm station measurement begins at the **tube-side outer pulley face**, the yoke center is **25 + 23.62/2 = 36.81 mm behind the pulley midplane**, or Z = −36.81 mm. This is 5.81 mm farther toward the capped tube than T6's −31 mm front-capture reference. The datum interpretation is conditional; do not silently equate an edge measurement to a center-plane measurement. This shift is comparable to the 6 mm total spring-slot travel and cannot be declared accommodated by that slot; the complete front attachment geometry must be updated and checked when the datum and contact height are resolved.

The reported **5.34 mm gap** clears the 3.175 mm upper jaw by **2.165 mm**, or **1.165 mm beyond the 1 mm installation-clearance target**. The reported **126 mm pulley OD** is 2.7324 mm below the old estimate. At the retained 25.4 mm tire radius and 0.35 mm nominal compression, the roller center would be Y = **−88.05 mm**, 1.3662 mm closer to the pulley axis than T6. This is a dimensional target, not approval of the unchanged suspension or spring setting.

The user clarified the top-of-lower-leg height as **26.85 mm below the tube centerline**. With 4.48 mm leg thickness, the lower face is Y = −31.33 mm and the lower face of our 3.175 mm jaw would be Y = −34.505 mm. The earlier raw expression “61.7-8mm / 2” is retained as history rather than parsed independently.

The **90 mm** distance locates the **start of the clear rear tube**, continuing approximately **12 inches** farther. From the pulley midplane, the start is 101.81 mm behind; the existing T6 rear U-bolt station at 148.5 mm is **46.69 mm into this clear patch**. This supports retaining its longitudinal station subject to actual hardware footprint/tool access and the revised site model. The approximate 12-inch continuation differs from the old photo-estimated cap location; no precise cap or swivel station is inferred.

Still unverified: usable flat front contact length, pulley runout, the second perpendicular rear-tube diameter, real clamp grip, and swept frame/linkage clearances. Lengths use the outer flared tube-side rim as the conversation's reference; no separate flare-depth measurement is required. Complete mounting geometry, spring preload and release path need a fresh CAD revision and checks against these measured targets before new fabrication files are released.

The T6 native model, exports and saved supplier quote are preserved unchanged while these outstanding site dimensions are collected. They still contain the old nominal context dimensions and are not a release for the newly measured site. No stock replacement or supplier cart edit is made by this measurement-only milestone. Reproduce the arithmetic with `python3 research/site-measurements-2026-10-23/check_measurements.py`; see `fit_delta.json` for results. No geometry is regenerated and physical commissioning remains outstanding.
