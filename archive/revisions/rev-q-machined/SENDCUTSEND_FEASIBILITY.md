# Q17 SendCutSend feasibility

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
