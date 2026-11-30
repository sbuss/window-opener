# T12 — clamp-on endpoint switches

[Interactive model](output/motion_review.html) · [FreeCAD](cad/transom_endpoint_t12.FCStd) · [Assembly STEP](cad/transom_endpoint_t12.step) · [Carrier STL](print/Shared_limit_carrier.stl) · [Mount BOM](mount_bom.csv)

The interactive and static review pages now use a locally bundled Three.js GPU renderer. All CAD meshes and motion equations are retained; camera movement no longer rebuilds the triangles. See [renderer validation and performance evidence](viewer/README.md). This is a preview update, with no mechanical or manufacturing change.

One **stock McMaster 88715T713 metal beam/edge clamp** grips the free edge of the existing 5 mm flange. Its included set screw closes against the opposite face. One keyed ASA carrier supports both limit switches from the clamp's factory 1/4-20 attachment hole. The existing flange has **no new mounting holes and no wire pass-through**. The existing rod/shaft opening remains context geometry, not a request to drill or enlarge it. T11 is preserved separately.

The two switches change to **Omron D2HW-C222M**, sealed gold-contact normally closed switches with 20 mm straight hinge levers and downward molded leads. The old 33 mm D2VW axial arrangement left its wire exit against the cover; merely removing that hole would pinch the leads. The smaller cases and downward exits avoid that issue. No added rotating collar/tab is used: the existing arm presses the factory levers. These are straight-lever switches, not roller switches.

Each case uses its factory M3 mounting ear and molded locating post. Matching slots in the carrier permit **±2 mm independent adjustment toward/away from the arm**. Both cases remain wholly inside the measured 37 mm axial gap at the modeled setting. Slots are for endpoint fine adjustment, not proof that the inherited illustrative angles match the site. If actual endpoint angles fall outside this adjustment range, set the generator's endpoint angles and reprint the carrier; do not force a switch beyond its allowed travel.

The included clamp body and closure screw are imported from the supplier's STEP, without machining or reshaping. The screw is translated along its factory axis to close on the 5 mm plate. Seating uses the cast jaw's full-width ridges rather than its recessed center face. The set screw and fixed jaw are checked for contact with the cover. The gripped-flange force loop is entirely metal; the print carries only switch reaction and its small payload.

## Wires

Two NC leads per switch route around the existing free edge. The upper bundle follows open printed guides behind the carrier, then runs behind the fixed cover. The lower bundle turns just below the clamp. The black paths are flexible-wire routing envelopes, **not rigid J fittings**. No new cable gland is added. Use the actual OEM lead slack to make smooth bends rather than reproducing the drawing's polyline corners; do not tension the molded exits or leave leads able to reach the arm/screw. Secure the tails to stationary field wiring and protect any contact with existing metal edges. Both routes are checked clear at the modeled position; final bend dressing, strain relief and actual cable diameter are installation checks.

## Electrical compatibility and purchasing

The existing M5 controller uses two separate two-wire NC loops. D2HW-C222M has the same required gold-contact, normally closed function: **black COM and red NC**, opening at its endpoint. No blue NO lead is used or required. Its 5 V / 1 mA minimum-applicable-load reference matches the old gold-contact switch; the retained 5 V / 3.9 kΩ loop is nominally 1.282 mA. No PCB, firmware, driver or motor change is required. Its catalog ambient range is -40 to +85°C, with manufacturer humidity/condensation conditions; IP67 on the molded-lead model does not qualify the whole installation for outdoor service.

[Omron datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2hw.pdf) · [DigiKey switch](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/D2HW-C222M/1811914) · [McMaster clamp](https://www.mcmaster.com/88715T713/)

Observed reference merchandise prices: two switches at $10.29 = **$20.58**, plus one clamp at **$2.70**, subtotal **$23.28 for those three items**. Small fasteners, printing, shipping and tax are additional. The clamp joins the existing McMaster order; M3 hardware and the carrier washer join BelMetric. One ordinary 1/4-20 × 5/8 inch button screw can be picked up locally with the previously planned Home Depot materials, avoiding a new parcel order or a 50-screw McMaster pack. No checkout quote or purchase is claimed. See the complete supplement before ordering; the old $418.08 subtotal is historical and is not a refreshed delivered total.

## Printing and assembly

Print **one** `Shared_limit_carrier.stl`, millimetres, 100% scale, in its supplied orientation on the broad clamp-attachment foot. Its supplied bounds are 52.0 × 91.5 × 54.92 mm, fitting the requested 200 × 200 mm bed. Use **ASA** for installation; PLA is only for a cool, unpowered fit check. Starting settings: 0.4 mm nozzle, 0.2 mm layers, 4–5 walls, 5 solid top/bottom layers, 40% infill, 5 mm brim. This three-dimensional carrier **requires supports under its arms and switch seats**; inspect every layer in the slicer. Leave the wire grooves and adjustment slots clear. Settings have not been sliced or printed on the friend's unknown printer.

1. Slide the stock clamp over the free flange edge; the model uses the existing edge below the rod. Confirm the actual edge is unobstructed and that both jaws bear on sound metal, not a seam or loose paint. The flange must not be distorted by over-tightening. The beam-clamp capacity rating is not a rating for this existing window cover.
2. Secure the keyed carrier to the clamp's factory attachment thread with the listed 1/4-inch button screw and washer. Apply a tiny amount of the already-listed removable low-strength threadlocker to the female metal attachment thread, keep it off the ASA, and allow its specified cure. The shoulders prevent free rotation around that bolt. Snug the print without crushing it; mark the bolt position and inspect retention during commissioning. The carrier bolt does not establish the clamp's flange-grip force.
3. Fit each factory locating post into its carrier slot and its M3 ear to the adjacent slot, with the listed washers and locking nut. The case uses one screw and one locating post, not a screw through the molded post. Do not modify the purchased switches.
4. Manually turn the mechanism unpowered. Adjust each switch so it trips before the real end stop, remains actuated at that endpoint, and releases on reversal. OPEN must stop before the known metal contact; CLOSE must not force the sash. The CAD A/B labels are not assigned OPEN/CLOSE until the real direction is established.
5. Dress and retain the leads. With low-risk initial powered tests and STOP available, measure coast/overtravel, repeatability and hot behavior. Inspect carrier flex/creep, clamp grip, print cracks and fastener loosening before relying on automatic travel.

The modeled endpoint position is approximately 8 mm above the switch's mounting reference: below the 8.5 mm lowest operating-position tolerance and 1 mm above the 7 mm maximum total-travel position. Those margins are geometric targets, not measured motor stopping distance. There is no new hard stop on the switch.

## Verification scope

The generator samples the inherited -68°..48° linkage sweep at 117 positions, 1° apart. It checks new static assemblies against both cheeks, pin, lead screw, inherited moving drive and corrected fixed context; checks new static assemblies against each other; checks contact-adjusted levers against the arm; and checks clamp/cover seating. All 52 independent export checks pass. Independent verification checks native/STEP fidelity, closed print geometry/rotation, unchanged clamp supplier volume, unchanged cover topology, all 118 inherited drive-component shapes/poses and source hashes.

The switch body/lead models are conservative dimensional envelopes from the manufacturer drawing, not vendor internal-motion CAD. Actual flange outline/rod station, arm profile/radius/thickness, OPEN/CLOSE angles, paint grip, wrench access, molded-lead diameter/bending and printer tolerances still need physical fit checks. Adjustment-extreme powered sweeps are not claimed validated. Installed ASA at approximately 140°F, switch repeatability, lead retention and stopping allowance require hot commissioning. A valid CAD/export set is not a physically proven mechanism or fabrication approval.

T9 SendCutSend files, the disposable metal-base fit-print package, encoder and controller manufacturing files remain unchanged. No supplier upload, order or remote push.

Mobile preview update: the model appears above controls at phone widths. The
review HTML embeds its scripts and meshes, with an actual CAD image fallback
when interactive graphics are unavailable. See [mobile preview checks](../../research/viewer_runtime/mobile_browser_checks.json).
