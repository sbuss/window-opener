# T8.1 dimensional and torque audit — 24 October 2026

**Disposition:** keep the 437 RPM motor for the attended, short-stroke prototype. The 26% reference running reserve is useful; it is not automatically inadequate. It becomes about 9% with 10% more running force and 5% external drive loss. Whole-stroke load and hot operation remain commissioning checks. No motor, stock SKU, price or custom fabrication profile change was required by this audit.

[Drive, margin and heat analysis](DRIVE_AUDIT.md) · [Measured native faces and prior-geometry comparison](output/measurement_trace_checks.json) · [Current delivery checks](output/delivery_checks.json)

## Measured interfaces

The audit reads actual native-model faces after reversing the assembly's nominal swivel placement. It also compares current custom STEP solids to the previous Git milestone by solid difference, rather than comparing STEP timestamps.

| Feature | Native / supplied measurement | Result |
|---|---|---|
| Pulley outside diameter | 126 mm | Matches |
| Pulley overall width / clear groove mouth | 23.62 / 9.93 mm | Matches |
| Clear tube diameter | 27 mm | Matches reported value; photo reads 27.01 mm |
| Bottom C-yoke strip width / thickness | 16.51 / 4.48 mm | Matches |
| Bottom leg top below tube axis | 26.85 mm | Matches corrected user datum |
| Straight bottom-leg land | 28 mm | 22 mm keeper leaves 1 mm rear and 5 mm front margins |
| Collar-to-leg gap | 5.34 mm | 3.175 mm keeper leaves 2.165 mm nominal collar clearance |
| Front yoke station from tube-side flared pulley lip | 25 mm | Uses the flared lip face as datum, not flat pulley disk |
| Start of clear rear tube from same lip | 90 mm | Rear U-bolt center lies 61.69 mm into that clear region |
| Rear attachment region | Measured 34.7 mm | Retained obstacle proxy is 35.78 mm, 1.08 mm larger |
| Clear tube continuation | Approximately 12 inches | Not treated as a precise cap location; tube display is cropped |

The tire is 50.8 mm diameter × 25.4 mm wide. It spans both pulley lips, overhanging 0.89 mm per side when centered. It does not fit inside the 9.93 mm groove. The modeled 0.35 mm tire compression is an assumption; it does not prove tire stiffness, grip or loaded rolling radius. Upper-yoke, groove-root, roof, frame, linkage and swivel endpoints remain photo-derived context. Digital agreement with a measured input does not establish the measurement's uncertainty or actual site sweep.

## Purchased drive interfaces

Both purchased 32 mm clamps sit on 3 mm spacers: nominal axes are 27 mm above the common floor. The bearing axis does not depend on bend angle. Stock 60 mm / 6 mm D axle and 25 mm / 6-to-6 mm coupler are retained.

The manufacturer motor drawing gives **19.2±0.5 mm tip projection from the gearbox face**, a 3 mm boss, **16.2 mm exposed shaft** and **12 mm-long flat**. Previous CAD extended the flat and visible shaft too far. The corrected native now matches those features; shaft tip, motor placement, coupling and wheel placement remain unchanged. The flat reaches the modeled coupling set-screw region.

Nominal motor insertion is 12.5 mm, axle insertion 11 mm and shaft-end gap 1.5 mm. Motor boss-to-coupler gap is 3.7 mm. On assembly, use the motor's axial adjustment in the stock clamp to set the shaft-end gap near 1.5 mm, then check **at least 0.5 mm remains through actual endplay**. Confirm both coupler clamps grip fully and neither shaft bottoms. Published motor endplay is 0.3 mm; axle endfloat target is 0.10–0.30 mm. These are dry-fit instructions, not a fabricated claim that unpublished purchased-part tolerances are known.

Rear terminals have 11.10 mm nominal clearance to the inner metal wall; motor can-to-floor clearance is 8 mm. Route soldered leads sideways and inspect their actual bend/strain relief. There is no invented full harness model proving every wire clearance. The motor supplier's operating ambient limit is 60°C; storage temperature is not an operating rating.

## Calculation corrections

The bucket baseline cancels. At 63 mm pulley radius and 25.4 mm tire radius, the independent results are:

- Opening breakaway: **1.853 N·m at the pulley / 0.747 N·m at the motor**.
- Clear closing breakaway: **1.668 / 0.673 N·m**.
- 1 L running reference: **0.618 / 0.249 N·m**; actual running reading was slightly higher.
- Rated continuous motor torque: **0.314 N·m**. Reserve at the reference: **26.0%**.

The rope acts inside the rim, so using the outer radius overstates demand. Its actual effective radius remains unknown. Existing mechanism friction is already present in the bucket test and must not be applied again as a separate worm-efficiency penalty.

Corrected speed/voltage modeling and explicit installation resistance give approximately **19–25 seconds across the stated steady-speed sensitivities**, versus the previous nominal 18.77 seconds. Neither is a full-travel guarantee. The cross-bound startup-current sensitivity is corrected from 7.45 to **7.27 A**, with local interpolation **4.04 A**; these remain approximate catalog-based estimates.

Structural screens now use the actual 12 mm hinge-knuckle center span rather than inherited 40 mm, actual rear-bend location, and 52.4 mm wheel-contact height above the floor. Corrected rear-bend gross stress is **129.1 MPa**, bearing-bolt uplift demand **554 N**. Hinge guide forces do not certify combined hinge moment. Load results state this limitation explicitly; no invented pin-strength approval is attached to a successful arithmetic check.

Heat is now based on electrical input minus shaft output. Prior winding-only heat must not be interpreted as whole-motor heat. The modeled 30-second cases give about **342–840 J**, with assumed 211 g uniform bulk rises **3.6–8.8°C**. These are sensitivities, not winding-hotspot bounds. Hot-soak and real-cycle measurements remain necessary; 140°F room air already equals the motor's maximum published ambient.

## Files and validation scope

Native CAD, assembly STEP, model viewer data, reports and matching manufacturing/print packages are regenerated together. All four custom cut profiles are byte-identical to the prior T8 milestone; all corresponding quote and finished STEP solids have unchanged geometry. The only intended solid change is the purchased motor's shaft profile. Prices and purchased components remain unchanged.

Checks establish native geometry, sampled clearance, screw stacks, numeric load equilibrium, arithmetic and package consistency. They do not establish rim friction, full-stroke load, hinge/clamp endurance, actual motor heat, stopping margin or SendCutSend bend-tool approval. Those are specifically identified assembly/commissioning and supplier-preflight actions, not additional hidden caliper measurements.

Primary sources: [motor manufacturer drawing](https://www.servocity.com/content/spec_sheets/638282_437_rpm_hd_precision_planetary_gearmotor_-_specifications.pdf), [coupler](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/), [GN237 hinge](https://www.jwwinco.com/en-us/products/3.3-Hinging-latching-locking-of-doors-and-covers/Hinges/GN-237-Zinc-Die-Cast-or-Aluminum-Hinges-Countersunk-Thru-Holes-or-Threaded-Stud-Type), [hinge load guide](https://live-catalog.jwwinco.com/pdf/winco/us/scharniere_metall.pdf?dispositiontype=attachment), [supply specification](https://www.meanwell.com/Upload/PDF/GST120A/GST120A-SPEC.PDF). Motor and supply PDFs are archived locally; spring sizing retains the previously recorded configured McMaster observation rather than claiming fresh catalog confirmation.
