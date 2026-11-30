# T5 supplier configuration status

## Corrected locally

The original T3 quote produced two `Relief Insufficient` warnings on the long floor-to-side bends. Its earlier checker incorrectly credited an along-bend gap instead of measuring the relief normal to the bend. T5 cuts rounded notches into both adjoining faces. An independent exact-solid check detects the old failure and measures12.0914mm normal relief depth on T5,above11.6078mm required.

The four base drive seats now use the live configurator's M4 preset0.315 /0.164 /90degrees. Two4.8mm hinge holes remain plain;two3.41mm cover holes are tappedM4×0.7. Screw sizes,stock parts,other three metal parts,printed covers and all mounting hardpoints remain unchanged.

The net rear bend width44.3004mm is used conservatively throughout the gross rear bend screen;maximum comparison stress120.36MPa versus the inherited150MPa screen. This is a gross static demand comparison,not supplier hot yield,fatigue or physical proof. Same150°F/65.56°C design target and prior thermal limitations remain.

## Live cart validation — passed2026-10-16

Corrected upload `S01_base_T5.step` was processed as sheet cutting in0.187-inch5052-H32. All five bend entries show90degrees with no relief warnings;advancing did not require a deformation waiver. Four floor-only countersinks use0.315 /0.164 /90degrees with the **down/underside** direction selected. The inside-floor view shows small minor mouths;temporarily comparing the opposite direction enlarged the inside openings,then underside was restored and its active UI class checked. Two cover holes are tappedM4×0.7;the two hinge holes remain plain. Deburring is included;no protective coating.

The corrected base was added successfully at$69.60. Existing rear hanger$21.39,front plate$5.29 andkeeper$3.08 remain quantity1 each. Cart subtotal$99.36;free shipping currently displayed. Tax/final shipping eligibility depend on completed checkout address. Nothing purchased.

Saved cart: **Transom opener T5 - corrected base**,reference **C9756329**,under [Saved Carts](https://app.sendcutsend.com/customer#/carts). Live cart left open. Do not re-add this saved cart to the existing four-item cart or quantities will duplicate.

Evidence:[five warning-free bends](output/supplier-bends.png),[countersink preset and final underside direction](output/supplier-countersinks.png),[inside minor mouths](output/supplier-inside-minor-holes.png),[temporary opposite-face comparison—not the ordered setting](output/supplier-opposite-face-comparison.png),[final cart](output/supplier-cart.png).

The [versioned upload copy](output/S01_base_T5.step) matches [the packaged base](sendcutsend/S01_base.step) byte for byte. T5 contains the corrected base and matching native/STEP/DXF files. Other three metal part profiles and printed geometry are unchanged. Online configuration acceptance is not final supplier manufacturing review or physical mechanism qualification.
