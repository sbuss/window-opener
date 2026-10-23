# Manual M1 electrical buying list

Checked 2026-10-23; delivery ZIP **94131**. All listed purchase links are DigiKey; select DigiKey fulfillment and cut tape/bulk/cut-length quantities, not reels or marketplace sellers. Prices are public USD listings, subject to cart confirmation.

| Ref | Item / exact manufacturer part | Buy quantity | Unit price | Line total |
|---|---|---:|---:|---:|
| PS1 | [12 V / 2.08 A wall supply — GST25U12-P1J](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST25U12-P1J/7703675) | 1 each | $14.30 | $14.30 |
| SW1 | [Momentary DPDT (ON)-OFF-(ON) toggle — 100DP4T1B1M1QEH](https://www.digikey.com/en/products/detail/e-switch/100DP4T1B1M1QEH/378888) | 1 each | $6.25 | $6.25 |
| LO,LC | [Sealed roller-lever power limit switches — D2VW-5L2-1MS](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/D2VW-5L2-1MS/277829) | 2 each | $10.02 | $20.04 |
| DO,DC | [5 A / 60 V Schottky bypass diodes — SB560-T](https://www.digikey.com/en/products/detail/diodes-incorporated/SB560-T/1934262) | 2 each, cut tape | $0.93 | $1.86 |
| TVS1 | [Bidirectional motor transient suppressor — 1.5KE18CA-E3/54](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1-5KE18CA-E3-54/2142788) | 1 each, cut tape | $1.41 | $1.41 |
| C1 | [100 nF 50 V X7R radial ceramic — C315C104K5R5TA](https://www.digikey.com/en/products/detail/kemet/C315C104K5R5TA/12701330) | 1 each | $0.79 | $0.79 |
| FH1 | [Inline ATO/ATC fuse holder — FHAC0001ZXJ](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062) | 1 each | $7.37 | $7.37 |
| F1+spare | [2 A 32 V ATO/ATC blade fuse — 0287002.U](https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893) | 2 each | $0.47 | $0.94 |
| J1 | [2.1 mm panel DC input jack, long bushing — L721A](https://www.digikey.com/en/products/detail/switchcraft-inc/L721A/8571719) | 1 each | $6.28 | $6.28 |
| W1 | [22 AWG stranded 105 C hookup wire — 3051 SL013, Digi-Spool cut length](https://www.digikey.com/en/products/detail/alpha-wire/3051-SL013/21412315) | 75 foot, single conductor | $0.49220 | $36.92 |
| HS1 | [Nonconductive 1/8 inch heat shrink — F221B1/8 BK100](https://www.digikey.com/en/products/detail/alpha-wire/F221B1-8-BK100/281671) | 1 4 foot piece | $3.16 | $3.16 |
| HS2 | [Nonconductive 1/4 inch heat shrink — F221B1/4 BK100](https://www.digikey.com/en/products/detail/alpha-wire/F221B1-4-BK100/281675) | 1 4 foot piece | $4.49 | $4.49 |
| JX,JP,JQ,JY | [Three-port lever wire connectors — 221-413](https://www.digikey.com/en/products/detail/wago-corporation/221-413/13549610) | 4 each | $0.76 | $3.04 |
| BOX1 | [90 x 90 x 60 mm polycarbonate wall box — 1554E2GY](https://www.digikey.com/en/products/detail/hammond-manufacturing/1554E2GY/2359929) | 1 each | $21.95 | $21.95 |

**Starter kit subtotal: $128.80 before shipping/tax.**
Without the optional purchased wall box: **$106.85**. Reuse an already-owned suitable 12 V adapter to subtract another $14.30; the prior GST60A12-P1J supply remains usable with its proper AC cord in a cool location.

Circuit parts excluding box, hookup wire and heat shrink: **$62.28**. Do not add this manual kit on top of all the deferred electronics in the older $603.06 list. Mechanical purchases remain in the [current consolidated buying list](../../procurement/2026-10-23/BUYING_LIST.md).

The existing motor is **D01, E-S 37SG-3530-270K-EN12V**, separately listed at $15.58 through [RobotShop / E-S Motor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm). Do not buy a second motor if already ordered. Its encoder is unused in M1.

Shipping: consolidate this entire electrical basket into one DigiKey order. Published US small-order options include $4.99 USPS Ground Advantage when eligible and $8.49 ground service; this is not a prepared cart quote to 94131. Actual cut-wire/package eligibility, tax and delivery date are confirmed at checkout. Avoid a separate vendor order to save pennies on a diode. [DigiKey delivery information](https://www.digikey.com/en/help-support/delivery-information/shipping-rates).

The total includes one spare fuse, 75 ft **total conductor** and two 4 ft pieces of shrink. The current consolidated list adds the matching conduit/fittings and stock M3 limit fixings. Wall anchors,installation tools and the actual limit mounting positions depend on the site. No custom logic board is required. No purchases have been made.

## Selection notes

- **PS1:** US fixed mains blades; no AC cord. Keep cool and shaded. Reuse existing suitable 12 V supply instead if already purchased.
- **SW1:** EG2419-ND; solder lugs, silver contacts; 5 A at 28 VDC resistive. Both directions spring return.
- **LO,LC:** SW438-ND; prewired 300 mm leads; 5 A at 30 VDC resistive. Black COM / red NC / blue NO unused. Replaces old signal limits.
- **DO,DC:** SB560-TDICT-ND. Both banded cathodes face switch outputs X/Y. Solder insulated wire pigtails; do not rely on component leads as connector wire.
- **TVS1:** CA bidirectional type; across motor terminals, short leads. Do not substitute unidirectional A.
- **C1:** 399-C315C104K5R5TA-ND; nonpolarized, directly across motor terminals.
- **FH1:** 16 AWG leads; positive supply path, close to jack. Solder/shrink transitions to 22 AWG.
- **F1+spare:** One installed and one spare. Wiring protection; 2 A is above 1.6 A motor stall and is not motor overload protection.
- **J1:** SC3511-ND; 5.5/2.1 mm, 5 A family, 8 mm bushing; matches P1J nominal size. Use center pin and sleeve, insulate unused shunt. Nut/washer included.
- **W1:** 216-3051SL013-DS-ND;75ft total single conductor. Allows20ft wall route,up to4ft to each limit,internal wiring and cutting/slack margin. Run inside the selected flexible conduit;label X/Y/limit leads at both ends. Do not order a whole bulk spool.
- **HS1:** A018B-4-ND; small wire/lead joints; -55 to 135 C. Not conductive EMI heat shrink.
- **HS2:** A014B-4-ND; diode bodies and larger splices. Use smaller tubing on individual leads first; inspect complete coverage.
- **JX,JP,JQ,JY:** 2946-221-413-ND; one connector per X/P/Q/Y node. One copper wire per port; use soldered pigtails on diodes.
- **BOX1:** HM1792-ND. Optional purchase if suitable insulating box already owned; included in total. Field drill switch/jack holes; mount to wall with appropriate wall fasteners.

## Buy later

ESP/Google Home interface, buck regulator, DRV8871 board, current sensor, logic ICs, temperature probes, PCB/passives and the former four logic pushbuttons are **not required for M1**. The old SS-01GL2 signal limits are replaced by the two power limits above. Retain the prior smart design in Git rather than buying its incomplete controller BOM.

[Build and test instructions](README.md) · [Sources](SOURCES.md) · [Machine-readable BOM](bom.csv)
