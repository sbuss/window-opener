"""Human-readable Q17 delivery notes. Values come from current checked artifacts."""
def write_notes(R,metrics,load):
 docs={
 'README.md':f'''# Q17 — stock bearings and clearance pivots

[Interactive Q16/Q17 comparison](http://127.0.0.1:8775/output/comparison.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Interfaces](Q17_INTERFACE_CONTROL.md)

A stock dual-bearing cartridge and mounting clamp replace the integral bearing saddle. Plain 9.2 mm pivot holes, stock 8 mm shoulder screws and selected shims replace the pressed bushes and matched registers. The housing remains 71 × 192.5 mm. Finished custom aluminum changes from {metrics['old_custom_mass_g']:.3f} to {metrics['new_custom_mass_g']:.3f} g. Six custom pieces remain, including the separate certified axle.

[Fit and clearance checks](output/stock_interface_checks.json) · [Motion and exports](output/verification.json) · [Load paths](LOAD_PATH_AUDIT.md) · [Machining feasibility](SENDCUTSEND_FEASIBILITY.md) · [Delivery checks](output/delivery_checks.json).

This is a digital prototype. Installed loads, grip, wear and hot operation remain unqualified. The axle and spring seats still require their specified manufacturing route. Wall and lid machining also need process review. The current [unified system design](../../controls/rev-c/SYSTEM_DESIGN.md) puts the controller at the wall and uses one flexible conduit. Current calculations are in controls/rev-c/sizing_results.json.
''',
 'PARTS_CHANGES.md':'''# Q17 changes from Q16

- Close both outer sidewalls. R12 exterior corners and corner-following internal blind bracket pockets preserve the existing moving interface;the opposite wall is uncut. Pocket bottoms rise14mm;the right outer skin is2mm minimum nominal locally.
- Replace both motor-housingLAPP glands with oneHG13-S-M16 conduit fitting and definednut/seal. One16.5mm smoothhole and30mm internalcounterbore replace the twoM12x1.5housingthreads.
- Put the controller and wallbuttons together in the shadedplasticbox;keep onlymotorandmotor-caseprotection sensing at the moving head. A fixedpassivejunction branches the physicallimits.
- Retain drivetrain,stockbearingmount,loosepivots,roots,springs and stops. Restoredwallmaterialincreasesaluminum slightly;this is a cleaner shell,not a mass-savingclaim.
- Q16native,mesh,BOMandZIP are preserved inreference/q16* andtagrev-q16-stock-bearings-v2.

See ../../controls/rev-c/SYSTEM_DESIGN.md andQ17_INTERFACE_CONTROL.md.
''',
 'LOAD_PATH_AUDIT.md':f'''# Q17 load paths

The current model passes the gross-section comparison in {load['case_count']:,} correlated static cases. The calculation includes wheel, spring, gravity and stop loads with asymmetric support sharing. Force residuals are below 1e-8 N and moment residuals below 1e-7 N mm. The 200 MPa comparison threshold is an engineering screening value, not a certified hot allowable or safety factor.

Wheel loads pass through the axle, the two cartridge bearings, cartridge housing, stock mounting clamp, floor screws and pads, enclosure floor and walls, pivot/stop/spring attachments, front jaw and rear pipe clamp, then the existing tube, yoke, swivel and frame. Motor torque enters through its stock clamp and two floor screws. No stiffness credit is assigned to the cover.

Bearing centers are at Z = −35.2 and −24.2 mm. A 150 N radial wheel load produces a maximum bearing reaction of {load['maximum_bearing_N']:.1f} N. The previous SMB bearing rating does not apply to these purchased bearings. Their load, grease and hot-service ratings are not published on the supplier product page.

Worst gross-section screens with the stated K = 2 allowance are {load['section_screens']['Machined_rear_drop']['worst']['K2_screen_MPa']:.2f} MPa at the rear root, {load['section_screens']['Machined_front_drop']['worst']['K2_screen_MPa']:.2f} MPa at the front root and {load['section_screens']['Machined_body']['worst']['K2_screen_MPa']:.2f} MPa in the body. Floor strips exclude the new mounting holes. Peak pivot demand is {max(load['max_pivot_N']):.2f} N and individual stop demand is {max(load['max_stop_N']):.2f} N.

The independent 150 N root-direction sensitivity is retained in [root section checks](output/root_section_checks.json). Plain-hole pressure and unsupported M6 screw bending are checked separately in [stock interfaces](output/stock_interface_checks.json). None of these establishes wear life, fatigue, joint preload or an installation torque.

Clamp grip, old-metal condition, actual preload and traction, hub/coupling grip, corrosion and fatigue still require physical acceptance. The stronger Q04 axle specification is retained.

[Calculated cases](output/load_path_checks.json) · [Fastener budgets](output/tolerance_checks.json).
''',
 'SENDCUTSEND_FEASIBILITY.md':'''# Q17 SendCutSend feasibility

**The enclosure no longer needs precision bearing seats or press-fit pivot holes. The complete package is still not released as an as-finished SendCutSend order.**

The public [CNC guidelines](https://sendcutsend.com/guidelines/cnc-machining/) checked October 15, 2026 specify ±0.127 mm size and position tolerance, no custom tolerances, 6061-T6 milling and one solid per STEP file. This is our comparison with those rules, not a supplier quote or acceptance.

| Feature | Q17 disposition |
|---|---|
| Wheel-bearing seats | Resolved by the stock cartridge. Its mounting clamp bolts through ordinary 5 mm floor holes. |
| Pivot bushes and registers | Replaced by 9.2 mm plain holes, stock shoulder bolts and selected shims. The clearance calculation includes position, axis and thermal effects. |
| Other fastener stacks | Revised arithmetic accepts ±0.127 mm machined dimensions, with stated purchased-thread inspection. |
| Q04 axle | Still a separate certified 17-4PH H1025 precision part. It cannot be ordered through the current 6061 milling service. |
| Spring seats | The 2.00 ±0.05 mm lips, shaped bores, small rim blends and reverse-face access remain process constraints. |
| Cable entries | Resolved: one 16.5mm clearance hole, internal30mm counterbore and stockM16 fitting/nut/seal replace both tapped gland entries. |
| Tall walls | The 5 mm tall walls and local2mm pocket skin need process review;the tall walls are thinner than the recommended height/8 proportion. This is guidance requiring process review, not an automatic service rejection. |
| Stepped cover | Local thickness is 3 mm, but overall height is 20 mm, so it meets the overall size minimum. Thin-section workholding and machining still need review. |
| Q05 keeper | Use the flat-cut DXF for the 56 × 22 × 4 mm plate. Its 4 mm overall thickness is below the CNC milling minimum. |

R3/R6 root fillets and R12 pocket corners remain. Native CAD, STEP exports and the machining manifest are synchronized. Valid geometry does not prove tool or fixture access. No upload, quote, order or supplier confirmation has occurred.

[Interfaces](Q17_INTERFACE_CONTROL.md) · [Pivot clearance budget](output/stock_interface_checks.json) · [Other fastener budgets](output/tolerance_checks.json).
''',
 'MANUFACTURING.md':'''# Q17 machining review — not released

Use the six separate STEP files listed in machining/manifest.json, not the assembly STEP. Files use millimeters and contain one solid each. Threads are not modeled. Quotation and finished references now have the same 9.2 mm pivot holes; there are no 8H7 pilots or integral wheel-bearing seats.

Q01, Q02, Q03, Q05 and Q06 are 6061-T6. Q04 requires certified 17-4PH H1025 and its separate journal specification. Ordinary enclosure fit budgets use ±0.127 mm. The axle journals and contoured spring seats remain exceptions; see Q17_INTERFACE_CONTROL.md and SENDCUTSEND_FEASIBILITY.md.

M6 × 1 through threads replace the old pivot M5 threads and matched registers. Preserve the flat annular shoulder seats. The shoulder screws must seat without bottoming or pinching the moving ears. Select stock shims for 0.5–0.8 mm actual cold endplay. Remove spring load and shims before withdrawing the pins 21 mm.

Fit the stock cartridge in its stock 32 mm clamp. Align it with the motor while the mounting screws are loose and check free rotation after tightening. Set 0.10–0.30 mm rear inner-ring spacer separation. Only the front inner journal may use retaining compound; leave the rear inner journal free to slide. Do not bond the cartridge outer rings.

Retain at least 9.5 mm usable M4 cover thread. The cable entry is a plain16.5mm hole with a30mm internal pocket leaving a3mm land;no housing tap. Install fitting/nut before motor. Q05 uses a 4 mm flat-cut DXF. Check the actual front lower-leg gap, old strip thickness and rear clamp mounting zone before ordering site-dependent parts.

Load capacity, fastener preload, hot operation, corrosion and wear require physical acceptance. CAD and export checks establish geometry and the stated calculation envelopes only.
''',
 'audit/FIT_AUDIT.md':'''# Q17 fit audit

Current evidence: [stock interfaces](../output/stock_interface_checks.json), [ordinary tolerances](../output/tolerance_checks.json), [support contacts](../output/support_checks.json), [motion and exports](../output/verification.json), [site envelopes](../output/interface_envelopes.json) and [load paths](../output/load_path_checks.json). Current reports identify the native file fingerprint.

Removed requirements: the precision enclosure bearing bore, 8H7 press-bush holes, matched shoulder registers and 0.020 mm paired-axis inspection. Bearing precision resides in the purchased cartridge and separate shaft. The pivots use 9.2 mm clearance holes and selected stock shims.

Remaining physical acceptance covers shaft material and journal fit; purchased bearing fit and load/grease/temperature limits; mount thread depths; pivot seating, endplay and wear; clamp depth and grip; site dimensions; actual travel, preload and traction; hot operation, corrosion and fatigue. Spring-seat geometry and supplier process constraints remain explicit in Q17_INTERFACE_CONTROL.md.
'''
 }
 for name,text in docs.items():(R/name).write_text(text)
