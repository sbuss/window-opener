# Independent shaft procurement and strength audit — 2026-10-15

## Recommendation

Replace ServoCity 2101-0006-0060 with a specified shop-made axle, Q04: wrought ASTM A564 Type 630 / UNS S17400 stainless, H1025, material/heat-treatment certificates required. Do not infer strength from the words “stainless steel” or a hardness alone. This adds one machined component and retains the present 60 mm axial envelope, two SMB F626-2RS bearings, am-4308 D-bore wheel Nub and motor coupling. A material source plus a machining/heat-treatment order is the procurement path; no exact finished catalog shaft with all required alloy, strength and fit evidence was found.

The proposed axle passes a **conditional 150 N radial / 1.35 N·m static screen** with a minimum calculated ratio of **2.18** to a stipulated 900 MPa design yield allowance. That allowance is 90% of the manufacturer’s 1000 MPa room-temperature minimum for H1025 bar; the 10% reduction is an engineering assumption, not a guaranteed 70°C property. The calculation includes the D section and explicit K=2 bending/torsion allowances. These allowances need review against the actual machined runouts. **Fatigue life is not qualified.** 100 N is a qualification/sensitivity load, not a demonstrated continuous-duty envelope.

## Geometry and assembly requirements

Use shaft Z coordinates from Q6, with wheel load centered at Z=0:

| Feature | Proposed requirement |
|---|---|
| Overall length / location | 60.00 mm, nominal Z=-52.85..+7.15; shop drawing must set length tolerance and datum |
| Body / both bearing journals | Ø5.985±0.002 mm after all heat treatment and finishing; fully round at rear bearing Z=-39.7..-33.7 and front bearing Z=-27.7..-21.7 |
| Forward D flat | Across flat 5.450±0.025 mm, fully developed by Z=-19.7, continues through +7.15 so the D Nub can slide on from the front |
| Forward flat runout | Smooth tangent transition over Z=-21.2..-19.7, nominal longitudinal radius 2 mm; no square transverse milling notch. A 3 mm-long runout ending at -19.7 would cut the front journal and is unacceptable. Keep ≥0.2 mm full-round clearance to the front inner ring at both endplay extremes, including manufacturing position error |
| Rear coupling end | Round Ø5.985±0.002 is acceptable in principle for a nominal 6 mm round clamping coupling; actual supplier grip acceptance is required. A rear D flat is optional, only if selected to retain current coupling profile; fully developed over its 11 mm engagement, runout outside rear journal |
| Finish / geometry | Suggested Ra≤0.4 µm at journals and tangent runouts, Ra≤0.8 µm on flat; common journal axis, roundness and straightness to be controlled and inspected, suggested cylindricity≤0.003 mm and journal runout≤0.01 mm. No plating/paint over journals. These are drawing requirements, not existing supplier capabilities |

The entire body should remain at the reduced diameter. A separate 6.000 mm hub band could block assembly through a bearing whose mean bore is 5.992 mm. A D flat only in the last 10 mm of the axle would miss the Nub, which spans Z=-19.7..-9.7. A local D band under the Nub with a full-round larger front tip would also prevent sliding the Nub into place.

The AndyMark drawing gives a 6.05..6.15 mm circular D-bore size and 5.50..5.60 mm across the flat. The proposed shaft flat fits that nominal drawing; inspect the actual Nub and preserve its supplied set screw contact and wheel pilot/bolt pattern. The present model’s hub and coupler torque capability remains an assembly test item.

## Bearing fit disposition

Ø5.983..5.987 against a **confirmed** normal mean bore Ø5.992..6.000 yields 0.005..0.017 mm diametral clearance at 20°C. Confirm the selected bearing’s tolerance class and individual bore variation; mean-bore limits alone do not guarantee every local measured diameter. This is an intentionally sliding, bonded journal, **not** an h6, g6 or k5 claim. Such ISO shaft labels alone would not establish a controlled grip with a rotating inner ring.

LOCTITE 641 is an appropriate candidate for circumferential creep retention in a bearing-to-shaft slip joint. Henkel expressly lists that application. It is not credited with transmitting the motor’s 1.35 N·m through the bearing: the motor-to-shaft-to-Nub path does that. Specify a metered film, cleaned/dry metal, and SF 7471 or SF 7649 activation on the inactive stainless surface; allow full cure and verify a witness coupon/assembly. Mask bearing seals and grease paths. Neither cleaner nor activator should contact the seals without compatibility confirmation from the bearing supplier. The adhesive’s published temperature range does not establish minimum hot bond strength in this joint.

Do not bond both outer rings automatically. Bonding both inner rings fixes their axial spacing on the shaft; bonding/capturing both outer rings rigidly can then create thermal preload despite a free 0.15 mm gap at a shaft end stop. The existing estimate is ~0.0087 mm differential axial expansion over a 15 mm aluminum seat from 20 to 70°C. Deliberately provide one locating bearing and an axial float/gap at the other outer ring, or obtain the bearing supplier’s acceptance of the complete stack and residual internal clearance. Opposed flanges and a shaft end gap do not alone close this thermal condition.

Henkel’s technical disassembly instruction calls for localized 250°C heat. That exceeds the expected seal/grease operating temperature. Plan bearing replacement if that removal process is needed; do not describe the bonded assembly as freely serviceable without considering seal damage.

## Loads and results

The native model has bearing centers -36.7 and -24.7 mm: span 12 mm and wheel overhang 24.7 mm. For combined wheel radial load F, front reaction is 3.0583F and rear reaction is 2.0583F in the opposite direction. The front bearing’s 89 kgf static rating is 872.79 N; its rating/reaction ratio is **not a system safety factor**.

| Radial load | Front / rear bearing load | Round-body nominal VM | D/runout screened VM | Ratio to assumed 900 MPa yield | C0 / front reaction |
|---:|---:|---:|---:|---:|---:|
| 50 N | 152.9 / 102.9 N | 80.88 MPa | 240.02 MPa | 3.75 | 5.71 |
| 100 N | 305.8 / 205.8 N | 129.97 MPa | 315.72 MPa | 2.85 | 2.85 |
| 150 N | 458.8 / 308.8 N | 184.78 MPa | 412.06 MPa | 2.18 | 1.90 |

All rows use 1.35 N·m independently of F. The round-body column uses Ø5.983 and no K multiplier. The final D/runout screen uses exact centroidal bending geometry at minimum flat 5.425 mm, a deliberately conservative 21.2 mm load arm through the entire runout, Kb=2, and a conservative 4.85 mm circular torsion core with Kt=2. The exact D section has area 26.793625 mm², centroid offset 0.131047 mm, principal second moments 53.075946 and 62.080669 mm⁴, and minimum rotating-direction section modulus 17.902507 mm³. It is materially stronger in bending than replacing the whole section with a 5 mm circle. See the reproducible calculation.

The idealized 5 lbf / μ=0.4 case is 22.24 N tangential, 55.60 N normal, 59.89 N combined radial and 0.565 N·m wheel torque. Actual preload/reversal geometry can increase that load: earlier Rev I work gave 54..71 N normal across directions at the same pull. Grease, spring overshoot, pulley geometry and travel can increase it further. Establish the actual force before adopting 60 N as a normal-duty load.

## Fatigue and design-envelope interpretation

The manufacturer’s rotating-beam H1025 results (538 MPa at 100 million cycles) are **typical polished specimens**, not a warranted axle property. A sensitivity using 50% of that result, 269 MPa, is intentionally explicit about its uncertainty. With K=2 and 1.35 N·m as mean torque, Goodman ratios are approximately 1.38 at 60 N, 0.93 at 100 N and 0.66 at 150 N. A fully reversing 1.35 N·m torsion bound is more severe. At the idealized 5 lbf traction torque, the 60 N Goodman ratio is ~1.64. These are illustrative ratios, not a purchased-part life rating or a certified endurance limit.

Accordingly use **150 N as the static calculation envelope**, ~60 N only as an initial normal-load estimate, and 100 N as a cyclic qualification/sensitivity point. Do not label the entire mechanism or 100 N continuous operation qualified on the basis of this calculation. Required validation is measured preload, actual load/current/travel, hot ring creep/endplay, representative reversing cycles and a life/duty target. A proof test cannot replace a fatigue test.

If measured duty needs 100..150 N repeatedly, first reduce uncertainty in the runout concentration and installed forces. A round 6 mm axle with the stock round-bore am-4309 Nub removes the D flat/runout but changes torque transfer to its set screw and needs a holding test. An 8 mm axle improves bending stress by (6/8)^3≈0.422 and elastic deflection by (6/8)^4≈0.316; it requires a larger bearing bore, coupling and hub/interface changes. Simply moving the existing front bearing forward is limited by the current 2 mm spacer and 10 mm Nub; it cannot achieve a major overhang reduction without reworking the hub/support layout.

## Procurement and primary sources

- [ServoCity current shaft](https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/): nominal part being replaced; alloy, heat treatment, yield and diameter tolerance remain unestablished.
- [ARMCO / Cleveland-Cliffs 17-4 PH manufacturer bulletin](https://www.aksteel.nl/files/downloads/clf_datasheet_armco_17-4_ph_pdb_euro_102022_89.pdf): bar minimums H1025 Sy1000/Sut1070 MPa, heat-treatment condition and typical fatigue data. Require actual certificates for Q04; this publication is not a lot certificate.
- [Rolled Alloys round-bar supply guide](https://www.rolledalloys.com/wp-content/uploads/Round-Bar-Line-Card.pdf): direct supplier route for Condition A 17-4 stock. Have the machinist procure oversize certified stock, rough machine, obtain certified H1025 treatment, and finish grind/inspect. Do not substitute advertised Condition A or H900 strength for the specified finished state.
- [AndyMark am-4308 primary layout](https://s3.amazonaws.com/docusync-files/d22955c1de20f0ab172154b41a87020359e1bdd71470099ce162fdca11842f9c/am-4308%206mm%20D%20Bore%20Single%20Boss%20HD%20Nub.PDF) and [HD Nub purchase/configuration](https://andymark.com/products/hd-nubs): retained 6 mm D single-boss hub and optional round-bore am-4309.
- [SMB F626-2RS drawing](https://www.smbbearings.com/firebrick/ckeditor/plugins/upload/Uploads/Documents/bearingpdfs/F626-2RS-flanged-miniature-bearing-6x19x6mm.pdf), [fit guidance](https://www.smbbearings.com/technical/bearing-shaft-housing-fit.html) and [tolerance explanation](https://www.smbbearings.com/technical/bearing-tolerances.html): confirm the order’s actual bore/radial-play class before freezing fit acceptance.
- [Henkel LOCTITE 641 product and purchase routing](https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-641/BP000000153498.html), US IDH231121, and [manufacturer TDS](https://datasheets.tdx.henkel.com/LOCTITE-641-en_GL.pdf): nominal 0.15 mm gap capacity, -55..150°C range and activation/cure directions. No price/order or hot joint guarantee is represented.

No CAD, BOM or Git history changed in this independent audit.
