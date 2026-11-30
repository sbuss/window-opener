# Q4 compact drivetrain selection — 2026-10-14

The implemented solution compresses the **coupling + collar + clear gap** stack; the coupling itself remains25mm long. Both wheel bearings are retained at48mm spacing. Replacing their posts with direct bearing seats was rejected for this revision because precision bearing fits/retention add machining requirements and do not have a demonstrated cost advantage.

## Supplier checks

- [ServoCity80mm6mm D shaft](https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-80mm-length/),2101-0006-0080:80mm, stainless steel,17g,$3.79. Implemented. The CAD uses the preserved100mm supplier shaft profile shortened parametrically to80mm; this is a representation of the purchased80mm part, not an instruction to cut100mm stock. Shaft straightness, tolerance and alloy strength remain unqualified.
- [Preserved100mm shaft](https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-100mm-length/),2101-0006-0100:$4.29.
- [6mm shaft collar](https://www.servocity.com/2910-series-aluminum-clamping-collar-6mm-id-x-19mm-od-9mm-length/),2910-0919-0006:$4.49 each. Quantity falls2→1; its included clamp screw disappears with it.
- [M4×18 socket screws](https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-18mm-length-25-pack/),2800-0004-0018:$3.89/25pack. Two replace Q3's20mm motor screws to suit the new floor. The20mm-pack price delta is not included in savings.
- [Retained flexible coupling](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/),4002-0006-0006:$6.99. Supplier page describes misalignment accommodation; supplier STEP supplies the25mm geometry. No torque/axial holding rating was found on the page. Using the wheel-side hub as an axial stop is an engineering design choice, not a supplier-approved application. The stop's grip and free-running endplay must be checked physically; no bearing/flexure preload is intended.
- [Rigid clamp alternative](https://www.servocity.com/6mm-to-6mm-clamping-shaft-coupler/),625090:$4.99. Rejected as a direct substitution: loses flexible alignment accommodation. Its exact CAD length was not confirmed and is not claimed as a saving.
- [NBK MSTS-16 flexible alternative](https://www.nbk1560.com/en-US/products/coupling/couplicon/slit_type/MSTS/MSTS-16/?SelectedLanguage=en-US):23mm long, rated0.5Nm, listed$77.24. Rejected: capacity below the retained motor's1.35Nm rated torque and substantial cost increase.
- [Stock bearing posts](https://www.servocity.com/1602-series-1-side-2-post-pillow-block-6mm-bore/),1602-0032-0006: retained. Existing vendor STEP establishes asymmetric inner-ring projection. Rotating the front block180° about its vertical axis puts that projection toward the front collar and permits the existing2mm spacer to move to the rear. CAD face contacts are checked explicitly.

Shaft/collar subset saving:($4.29-$3.79)+$4.49 = **$4.99**, before taxes/freight, excluding screw-pack differences. No whole-project delivered saving is claimed. Prices observed from supplier pages during this turn; no checkout/cart or supplier quote.

## Load path and size decision

Tire load → two stock bearing posts → integral pedestals → tub floor/walls → sidewall pivots/springs → fixed bridge → stock housing clamps. Motor torque → motor clamp → floor. The flexible coupling transfers drive torque; it is not substituted for either radial wheel bearing. Light axial shaft location is opposed by its wheel-side hub/rear spacer and the remaining front collar. Clamp grip is not rated by the geometry check.

The rear clamp stays at its old position. A trial14.5mm forward clamp relocation would overlap the modeled housing swivel bosses, so Q4 moves the rear pivot and spring while providing bolt-head/socket relief in the bridge and moving ear. Housing measurements are still approximate, as in Q3.

The floor and side walls become5mm, with8mm nominal end walls and unchanged internal pocket width. Local mounting pedestals and pivot lands remain. A simple floor bending screen is stored in `output/drivetrain_checks.json`: it uses stated assumed elastic properties and150N load. It does not qualify local notches, fatigue, the shaft's strength or the old operator hardware. A reduced CAD volume is not proof of a cheaper CNC quote: setup, stock increments, tooling and finishing must be quoted.
