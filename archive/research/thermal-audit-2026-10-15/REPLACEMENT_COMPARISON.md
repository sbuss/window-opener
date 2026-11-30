# Thermal replacement comparison — 2026-10-15

Research comparison only. **No new motor or wheel is selected by this report.** Their integration would change the mechanical interfaces and, for the motors, electrical fault behavior. Existing release holds in `controls/rev-b/THERMAL_AUDIT.md` remain. Nothing here represents physical testing, an order, a vendor quotation, or verified stock reservation.

## Wheel candidate: Meridian MET-260-D, ML6 55A configuration

The [manufacturer's standard roller table](https://www.meridianlab.com/products/ml6-stock-sizesdrive-rollers/) supplies this configuration:

| Feature | Published nominal value |
|---|---:|
| Tread outside diameter OD | 50 mm |
| Tread width WD | 24 mm |
| Through bore ID | 10 mm |
| Core diameter CD | 43.65 mm |
| Hub projection HW, beyond one tread face | 10 mm |
| Hub diameter HD | 30 mm |
| Set screws | Two M5 |

The table explicitly says metric dimensions are approximate. Its exact row is **MET-260-D**, with durometer specified in place of D. “MET-260-55” is an inferred expanded designation, not a separately verified seller SKU; specify the catalog row and **55 Shore A** together when ordering. The [primary dimension diagram](https://www.meridianlab.com/wp-content/uploads/2021/12/ML6_HubbedRollers_LINEAR_NEW.png), archived alongside this report, shows that WD excludes the hub. Overall nominal length is therefore **34 mm**, and nominal polyurethane radial thickness is 3.175 mm. This is a cylindrical coated tread with a one-sided protruding hub, rather than the original molded Stealth wheel profile.

The [manufacturer FAQ](https://www.meridianlab.com/ml6-precision-polyurethane/help-support/) rates ML6's effective operating range at −20 to 200°F (**−28.9 to 93.3°C**), giving **23.3 K temperature-only margin at 70°C**. It supports one-piece orders. The 55A material table reports 5% compression set after 22 hours at 158°F/70°C. That material test does not predict this mechanism's parked indentation, contact friction, UV life, or permissible preload.

Fit consequences calculated in `calculate_replacements.py`:

- A 24 mm tread nominally covers the design's 22.225 mm combined rim width with **0.8875 mm** centering allowance per side; the original 25.4 mm wheel provides 1.5875 mm. Purchased tolerances, rim alignment, axial float, and actual contact edges consume this allowance.
- Radius is 0.4 mm smaller. Contact-center distance, spring preload, travel stops, and the guard require revision. The original motor's rated 1.3533 Nm corresponds to 54.13 N tangential force at the new 25 mm radius. Illustratively, assumed friction 0.5 requires 108.27 N normal force; friction 0.5 is not measured or guaranteed.
- A new 10 mm wheel seat is necessary; 6 mm existing shaft, spacers and coupling cannot simply be replaced with 10 mm parts. A stepped custom axle may preserve 6 mm bearings and coupling, but needs shaft/shoulder tolerances, bending/fatigue and assembly checks. Point both hub screws at suitable shaft flats only after specifying the fasteners and their tightening limits.
- Hub-forward orientation keeps the additional 10 mm projection away from rear bearings, but requires nose/plug clearance and hex-key access. Bore tolerance, hub/screw positions, screw length, thread engagement and holding capacity are not provided by the generic drawing. A guessed friction calculation is not a supplier holding-torque rating.

**Purchase evidence:** the [manufacturer purchase directory](https://www.meridianlab.com/ml6-precision-polyurethane/where-to-purchase-ml6/) links direct quotation, MISUMI and Amazon. Direct single-piece quotation is supported; **price, exact expanded SKU, lead time and live checkout stock for this metric configuration were not verified**. The linked MISUMI page only returned a loading shell and Amazon returned an access error. No quote was submitted and no vendor was contacted. This is a documented standard-size candidate, with procurement and interface release gates still open.

McMaster catalog alternatives were less direct: 2474K63 neoprene hubbed roller nominal 2 inch OD ×29/32 inch tread needs a 5/8 inch shaft and leaves only 0.3969 mm per-side rim coverage; 60885K142 urethane nominal 2 inch ×1 inch needs a 5/8 inch shaft. Their catalog temperature limits cover 70°C, but both require a custom hub/shaft interface and exact material variant verification. No cost or availability claim is made. See [neoprene roller catalog](https://www.mcmaster.com/products/neoprene-drive-rollers/) and [urethane roller catalog](https://www.mcmaster.com/products/urethane-drive-rollers/). These seller catalog candidates are not evidence for the Meridian part's dimensions or ratings.

## Motor alternatives with primary temperature sheets

The following exact ServoCity sheets publish −10 to +60°C operating conditions and horizontal test position. This is stronger thermal evidence than the selected ES motor's missing operating limit, but **a 60°C operating limit does not allow 70°C surroundings**, and it is not a motor-can trip setting.

| Exact candidate | Primary rated operating point at 12 V | Calculated motor + gearbox heat at rated point | Published stall current | Verified listed price |
|---|---|---:|---:|---:|
| ServoCity 638264 | 21 kgf·cm =2.0594 Nm; 15.6±2 rpm; 0.9 A | 7.436 W | 20 A | $39.99 on product page |
| ServoCity 638266 | 21 kgf·cm =2.0594 Nm; 22±2 rpm; 1.2 A | 9.655 W | 20 A | Not recorded |

Primary sources: [638264 product/purchase page](https://www.servocity.com/16-rpm-hd-premium-planetary-gear-motor/), [638264 specification PDF](https://www.servocity.com/content/spec_sheets/638264_16_rpm_hd_precision_planetary_gearmotor_-_specifications.pdf), [638266 product page](https://www.servocity.com/23-rpm-hd-premium-planetary-gear-motor/), [638266 specification PDF](https://www.servocity.com/content/spec_sheets/638266_23_rpm_hd_precision_planetary_gearmotor_-_specifications.pdf). PDFs archived locally. Listed price is a page observation, excluding tax/shipping; no inventory reservation or order occurred.

Both use a 32 mm planetary body and 6 mm D shaft. The 638264 sheet shows 98.9±0.5 mm body length and four M3 holes on 26 mm pitch circle, changing the current 37 mm motor's mounting and length envelope. Its sheet lists 0.54 A maximum no-load current, 22 kgf·cm rated gearbox torque tolerance and 44 kgf·cm momentary tolerance. Product gear-material text differs from the sheet's generic “metal”; do not infer a lubricant or winding temperature class. No encoder is included in this comparison.

Actual heat check: using the existing conservative Hammond1554V2GY enclosure and board assumptions, continuous 0.9 A gives internal air **70.3°C at 50°C surroundings**, with driver junction screening **151.2 / 191.6°C** at assumed 80 /120 K/W board-to-air resistance. At 1.2 A the corresponding values are **76.1°C air** and **212.4 /280.6°C driver**. The first already exceeds the driver's 150°C absolute maximum in the lower-resistance screening case. These are failed heat budgets, not predicted temperatures after shutdown. Duty limitation, better heat removal or another driver would require new design and validation; it cannot be assumed to resolve the failure.

The 20 A stall datum also changes the fault-energy envelope to 240 W at 12 V before current limitation. The present driver, current thresholds, fuse, connectors, cable and supply need coordinated fault checks, including the driver's configured current limit and source-limited current. Existing thresholds cannot simply be retained. Neither candidate is selected.

The superficially closer [638222 20 rpm spur motor](https://www.servocity.com/20-rpm-precision-spur-gear-motor/) has no operating-temperature entry or linked temperature sheet on its primary page. A reseller's −10 to +60°C entry is insufficient for the requested primary evidence. Its 20 kgf·cm stall torque also puts the existing motor's rated torque at 69% of stall; a crude linear estimate gives about 0.922 A and 6.2 rpm, not equivalent service. The [lower-current 638242 22 mm planetary example](https://www.servocity.com/content/spec_sheets/638242_26_rpm_precision_planetary_gearmotor_-_specifications.pdf) has only 6 kgf·cm rated gearbox torque tolerance, below the current 13.8 kgf·cm reference. No practical same-envelope, same-electrical-budget thermally documented substitute was established.

## Reproduction and evidence limits

Run `python3 research/thermal-audit-2026-10-15/calculate_replacements.py`; it writes `replacement_results.json`. Heat is `12*I − torque*2π*rpm/60`; enclosure screening uses the explicit assumptions from `calculate.py` (50°C external air, shaded box, 0.25 A total 5 V load, 85% converter efficiency, hot H-bridge path 1.10Ω, 0.12 W driver supply loss, 0.1Ω shunt, 0.10 W reserve, 7.6289 K/W box resistance). These are analytical calculations, not physical data or guaranteed module thermal impedances.

The archived generic roller drawing supports the dimensional interpretation. It is **not a part-specific manufacturing drawing or CAD model**. No MET-260-specific tolerances, set-screw holding capacity, pricing or in-stock checkout result was found. The wheel material temperature gap has a plausible documented solution, but substitution is not closed until procurement, geometry and contact qualification are completed. The motor thermal gap remains a failure for the current selected motor; alternatives above require substantial integration and also cannot operate in 70°C air.
