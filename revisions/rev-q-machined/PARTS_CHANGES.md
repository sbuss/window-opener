# Changes from preserved Q4

- Two purchased bearing-post assemblies become two sealed F626-2RS bearings seated directly in Q01. Remove all four M4 bearing screws and four integral mounting pedestals.
- Both bearings are behind the wheel; the outer bearing support is gone. Their centres are 12 mm apart and the wheel centre overhang is 24.7 mm. This increases bending and bearing reaction loads; see the conditional calculations.
- Stock shaft changes 80 → 60 mm. Remove the front shaft collar and its included screw. The existing wheel hub provides one axial stop; coupling provides the other. Add one 2 mm inner-ring spacer from the existing four-pack.
- Two 20 mm shoulder screws become 10 mm shoulder screws, inserted from the wheel side into threaded fixed-bridge bosses. Remove two 8 mm spacers, two shims, two washers, two nyloc nuts and two fixed-side bushings. Moving-side bushings remain.
- Add one stock nylon access plug. It covers the straight tool-access bore in the nose; no fourth custom machined part.
- Q6 relative to Q5: tap/relocate the motor cable entry, remove its internal gland nut, add the previously omitted gland envelope, and extend contact-side stop travel2degrees. See audit/FIT_AUDIT.md.
- Three custom machined parts remain. Native component groups fall 105 → 93. This counts modeled subassemblies, not individual bearing balls/seals or every hidden vendor component.

Q4 is preserved in reference/q4.FCStd, reference/q4_model_data.json, reference/q4_bom.json and Git tag rev-q4-compact-drivetrain. No prior milestone is overwritten in Git.
