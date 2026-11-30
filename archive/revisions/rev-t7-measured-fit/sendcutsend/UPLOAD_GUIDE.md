# T7 measured fit — supplier upload guide

Use these four STEP files, quantity one each. Do not upload both STEP and DXF for the same part. DXFs are alternate flat cutting files and require the bend dimensions in the manifest; prefer the formed STEP for the two bent parts.

| File | Material | Operations |
| --- | --- | --- |
| S01_base.step | 0.187 inch 5052 H32 aluminum | Five 90 degree bends, four underside M4 countersinks, two M4×0.7 cover taps |
| S02_rear_hanger.step | 0.125 inch 304 stainless steel | One 93 degree bend from flat, no taps or countersinks |
| S03_front_plate.step | 0.125 inch 6061 T6 aluminum | Flat cut, no taps or countersinks |
| S04_keeper.step | 0.125 inch 6061 T6 aluminum | Flat cut, no taps or countersinks |

Base countersinks: configure 90 degrees, 0.315 inch major / 0.164 inch minor, entry from the underside of the floor. Upload geometry has minor bores only; the assembly and finished reference show the final countersinks. Base tapping: select only the two 3.41 mm prep holes in the return ledges, M4×0.7. Do not tap the four 4.8×6.8 mm hinge slots, spring slot, or drive holes. The small parts use stock finishing washers and nuts.

T7 shifts the spring slot 5.81 mm along the return and changes rear-hanger development for the measured 27 mm tube and raised drive. S03/S04 retain their cutting profiles but have corrected assembly positions. New matching printed covers are in the ASA print ZIP. These files supersede the T6 package and saved cart CM08B333; its price is historical and is not a quote for T7.

Manufacturing preflight: confirm bend radii and direction, access for all five base bends, hole processing and preview dimensions before ordering. Existing site/frame/linkage and physical fit remain subject to the accompanying clearance report; digital checks are not installed proof.
