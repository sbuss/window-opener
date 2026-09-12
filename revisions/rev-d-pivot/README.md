# Rev D — corrected housing swivel

The user's marked photo identifies **A**, the short transverse pin behind the pulley on the capped-tube side, and **C**, the long output shaft on the crank side. The housing and pulley swivel about A. The output arm rotates about C. **B** is the separate pin connecting the screw to that arm.

The screw is a single straight sliding member coaxial with the housing. Rev C incorrectly held the housing fixed while drawing an angled screw from the pulley face to the crank pin. That produced the visible kink. Its fixed-carrier drive mount did not follow the pulley and is superseded. Rev C's static clearance result is not evidence for this corrected moving mechanism.

## Review the correction

- [Interactive motion model](output/motion_review.html), with A/B/C labels, crank-angle slider, animation and an optional translucent view of the rejected fixed mount.
- [Pivot diagram](output/kinematics.png) and [CAD overview](output/pivot_overview.png).
- [Native FreeCAD](cad/transom_pivot_rev_d.FCStd) and [STEP assembly](cad/transom_pivot_rev_d.step).
- [FreeCAD motion slider macro](cad/pose_in_freecad.FCMacro): opens the new file, applies colors and offers the same crank-angle control. Geometry updates in FreeCAD as the slider moves. Save at the desired pose; the STEP is the nominal 18° crank pose.

The FreeCAD model uses an analytic pose helper rather than an Assembly-workbench constraint graph. `MotionParameters` records the saved pose. Run the macro for interactive changes, or edit [parameters.json](cad/parameters.json) and regenerate. The slider's -68° to +48° range is illustrative, not a measured window opening range. Pulley spin and spring-arm release are not animated.

## Motor mounting consequence

The proposed drive follows the swiveling housing. Two removable split clamps on the non-spinning housing tube carry a side rail and connect to the drive spine. The layout keeps the old seized screws in place. The split clamps and rail are **a new mounting concept**, not a completed fabrication or strength design. Tube suitability, surface condition, clamp pressure, bolted connections and the extra load on A must be checked. The model does not establish that clamping this old housing is acceptable.

The side rail is routed outside the compact roller-arm profile. It is represented by joined stock-angle/plate envelopes; joints, hardware engagement, manufacturing bends and service release clearance still need detail. Small nip/coupling guards and final limit-switch brackets remain open. Earlier shopping totals do not price this changed mount.

A spring-loaded wheel on a fixed carrier can follow some radial displacement, but it does not by itself keep the roller shaft parallel to the swiveling pulley shaft. That is why the prior fixed bracket cannot simply be retained.

## Motion and validation

The solver computes B from the crank angle around C, then rotates the entire housing to place B on the housing's screw axis. It also supports a measured offset between A and the tube centerline; that offset is presently assumed zero. The pulley, motor, bearings and new adapter receive the same rigid rotation, preserving their relative alignment.

Recorded checks include 1,001 screw-axis closure samples and 30 CAD poses across the assumed crank range. Moving housing/drive/adapter geometry is checked against the fixed modeled structure; drive and adapter are also checked against the crank and screw. The co-moving roller maintains its nominal center distance and zero axial offset to the pulley in the solver. The saved native file and STEP geometry are checked separately.

These tests establish consistency of the model, not actual fit. Dimensions, endpoint angles, internal screw travel, whole-window motion, clamp grip, pivot loads, spring release, thermal behavior and guarding are unverified. Sampled collision checks do not prove continuous clearance between samples.

## Measurements still needed

The pivot **identities** are resolved by the user's circles. Measure the centers and offsets A–C, A–pulley, A relative to the tube centerline, and the crank radius C–B. Record the crank angle or screw extension at both real endpoints. Also measure housing diameter/free clamp lengths, carrier flange spacing and the nearest roof/frame clearances through the stroke. These values replace the estimates in `parameters.json`.

The original motor, independently supported roller and physical end-limit concept remain under review. End switches must sense actual output position, not a presumed number of pulley turns. The previous Home Assistant temperature-control template is unchanged and is not yet a commissioned controller.

## FreeCAD GUI status

Opening the motion controls encountered a FreeCAD crash in macOS `QMacAccessibilityElement` cleanup. The native file was subsequently reopened and validated; its nominal physical volume agrees with the STEP export. The exact callback used by the slider was also run in memory at four poses, and the actual tube/screw cylinder axes remained parallel. The browser slider and animation were inspected successfully. A stable FreeCAD GUI session with the dialog remains unverified.
