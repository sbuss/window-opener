# Manual M1 primary sources

Checked 16 October 2026. Public supplier pages support the exact selections
and public prices, not a guaranteed checkout/delivered quote. Purchase URLs
and quantity breaks are in [the BOM](bom.json). No supplier was contacted.

| Subject | Primary source | Design consequence |
|---|---|---|
| Motor | [RobotShop / E-S exact motor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm), manufacturer's drawing archived in the existing research | Retain 12 V / 1.6 A stall basis. Do not infer a duty or ambient rating absent from the drawing. |
| Selector | [E-Switch 100 catalog drawing, pages 1–2 and solder-lug section](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf), linked by the [exact supplier part](https://www.digikey.com/en/products/detail/e-switch/100DP4T1B1M1QEH/378888) | DP4 is momentary at both ends, center off. Commons 2/5; end pairs 2–3+5–6 and 2–1+5–4. Silver 5 A / 28 VDC is a resistive rating, not DC motor-load life. |
| Limits | [Omron D2VW datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2vw.pdf), [exact D2VW-5L2-1MS listing](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/D2VW-5L2-1MS/277829) | 5 A / 30 VDC resistive; MS means prewired. Wiring diagram: black COM, red NC, blue NO. Ambient −40…85°C at ≤60% RH; 95% RH condition is only +5…35°C, no icing/condensation. IP67 switch construction is not an IP rating for the assembled opener. |
| Supply | [Mean Well GST25U specification](https://www.meanwell.com/Upload/PDF/GST25U/GST25U-SPEC.PDF) | GST25U12 is 12 V / 2.08 A. US fixed blades. P1J is nominal 5.5 OD × 2.1 ID × 11 mm center-positive. High-temperature derating applies; specify cool shaded placement ≤40°C. |
| Jack | [Switchcraft L721A drawing](https://www.switchcraft.com/assets/1/24/L721A_CD.PDF), [2.1 mm family specifications](https://www.switchcraft.com/dc-power-jack-0-084-2-1mm-pin-solder-lugs-termination/721a/), [exact long-bushing supplier listing](https://www.digikey.com/en/products/detail/switchcraft-inc/L721A/8571719) | Select 2.1 mm rather than 2.0 mm pin. L721A bushing is 8 mm; supplied nut/washer. Drawing identifies center/sleeve/shunt and 8.00 mm opening with flat. 5 A / 24 V family. Trial fit received connector and box. |
| Diodes | [Diodes Inc. SB560-T exact supplier listing](https://www.digikey.com/en/products/detail/diodes-incorporated/SB560-T/1934262) | Axial Schottky 5 A / 60 V. Headline current is conditional on thermal mounting, so use bypass briefly only. |
| TVS | [Vishay exact 1.5KE18CA-E3/54 listing](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1-5KE18CA-E3-54/2142788) | Bidirectional CA type compatible with reversing polarity; not an ordinary unidirectional flyback diode. |
| Capacitor | [KEMET exact C315C104K5R5TA listing](https://www.digikey.com/en/products/detail/kemet/C315C104K5R5TA/12701330) | 100 nF, 50 V X7R, −55…125°C radial. |
| Wire | [Alpha 3051 SL013 cut-length listing](https://www.digikey.com/en/products/detail/alpha-wire/3051-SL013/21412315) | 22 AWG stranded, 105°C. Order continuous Digi-Spool feet, not a 5,000 ft spool. 23 October price at75ft is $0.49220/ft,using the50ft price tier;buy continuous cut length. |
| Connectors | [WAGO 221-413 listing](https://www.digikey.com/en/products/detail/wago-corporation/221-413/13549610), [WAGO manufacturer](https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-413) | Three ports, copper wire size range covers 22 AWG; 85°C ambient. Solder pigtails on components before using wire ports. |
| Insulation | [Alpha 1/8 shrink](https://www.digikey.com/en/products/detail/alpha-wire/F221B1-8-BK100/281671), [Alpha 1/4 shrink](https://www.digikey.com/en/products/detail/alpha-wire/F221B1-4-BK100/281675) | Nonconductive polyolefin, −55…135°C; one 4 ft piece of each. |
| Box | [Hammond 1554E2GY exact listing](https://www.digikey.com/en/products/detail/hammond-manufacturing/1554E2GY/2359929) | Polycarbonate 90 × 90 × 60 mm. Drilled assembly/entries do not inherit unmodified-box ingress certification. |
| Fuse | [2 A 0287002.U](https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893), [FHAC0001ZXJ holder](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062) | Matching ATO/ATC family, not MINI. Fuse is above motor stall current, protects harness rather than stalled motor. Holder has 16 AWG leads. |
| Shipping | [DigiKey US delivery information](https://www.digikey.com/en/help-support/delivery-information/shipping-rates) | Consolidate DigiKey-fulfilled products. Posted small-order service prices are allowances; no ZIP-specific cart quote was obtained. |

Circuit behavior, diode orientation, installation approach and wire-drop
calculation are engineering deductions from these data, not quoted
manufacturer application approval. The route calculation uses a conservative engineering allowance of
0.060 Ω/m at 20°C for 22 AWG copper and coefficient 0.00393/K; use actual purchased-wire maximum resistance for a final
long-run budget. Physical switch/connector/limit and hot-operation tests
remain the commissioning steps in the guide.

23 October public DigiKey price/stock refresh is recorded in [current procurement evidence](../../procurement/2026-10-23/evidence/electronics_web.json). SW1 is now $6.25. The 20 ft wall route changes W1 to 75 ft total conductor; the circuit and electrical part numbers are unchanged.
