# T7 fit and clearance report

Native SHA256: `bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc`. This is a measured digital prototype. The previous 44 native files remain unchanged. No installed mechanism, supplier production or hot-duty test is implied.

## Applied measurements and interface results

| Interface | Measured or checked result |
| --- | --- |
| Existing pulley | 126 mm outside diameter; 23.62 mm overall width; 9.93 mm groove mouth |
| Existing lower C-yoke leg | 4.48 mm thickness; 16.51 mm strip width; top 26.85 mm below tube center |
| Jaw insertion | 5.34 mm measured gap minus 3.175 mm upper keeper = 2.165 mm nominal clearance, confirmed by native keeper-to-collar distance |
| Front clamp station | 25 mm behind tube-side flared rim = 36.81 mm behind pulley midpoint |
| Front screw/nut stack | 3.47 mm nominal full projection beyond nut for both M4×20 screws; finishing washers included |
| Rear tube | 27 mm bare diameter; 34.7 mm local attached-hardware envelope kept separate |
| Rear clamp station | Clear tube starts 101.81 mm behind midpoint; clamp center 148.5 mm behind midpoint, or 46.69 mm into clear section |
| U-bolt and hanger | Exact native U-bolt crown/tube contact; hanger top meets tube at Y = −13.5 mm |
| Drive | Center Y = −88.05 mm; floor and stock motor/bearing spacers stay coaxial and fully supported |
| Tire contact | 0.35 mm nominal compression; only 0.89 mm centered overhang past each outer pulley lip |
| Spring | Slot moved 5.81 mm rearward; nominal coil length remains 22.5 mm; 20 mm internal stop retained |
| Covers | Old spring opening closed; new opening, solid floor, top-only retention and lateral removal paths checked |

## Checks completed

Exact-solid pairwise collision screens pass at all **nine** combinations of hinge setup −1/0/+1 mm and spring-slot setup −3/0/+3 mm. Across those configurations, **63 release poses** and **180 window/site poses** pass without unintended intersections above the 0.05 mm³ screen. Intentional shaft/bore, threaded fastener and loaded-contact interfaces use separate seat/bore witnesses rather than blanket collision exemptions.

Stock shaft/bearing/motor axes, spacer foot seating, countersunk head/finishing washer seats, thread-core reserve, hinge slot/washer support, printed half-lap retention, cover removal and short L-key access are independently checked. Load and thermal dimensional sensitivities were rerun with the new spring station. Native/assembly STEP/custom STEP/flat DXF/closed print STL integrity passes through the repository export checker.

The sheet-metal die-edge clearances, minimum flange dimensions and corner reliefs continue to pass the retained supplier rule screen. This is not a new online supplier acceptance: the previous T6 cart is superseded and a new quote/preview is needed.

The interactive single-model viewer was inspected at both window endpoints with structure and covers toggled; it is left in nominal cutaway. See `output/browser_checks.json` for the UI observations, including an unattributed host console error.

## Physical and context limits

The 0.89 mm tire overhang leaves little allowance for actual centering error and wobble; real traction and edge contact must be tested. Purchased part fit/grip, clamp torque, native fastener engagement and actual cold shaft endplay need normal dry assembly. The 150°F target remains unqualified for motor/tire/grease and long-term ASA creep; dimensional checks do not establish a whole-device temperature rating.

Existing carrier, roof, swivel and linkage/endpoints still include photo-derived estimates. The older swivel-pad proxy lies partly in the newly reported clear-tube interval; it is retained conservatively as an obstacle, and the new rear clamp is beyond it. Neither its exact station nor the approximate 12 inch tube continuation is presented as a precise site measurement. Tube display is cropped at Z = −210, cap omitted. Upper-yoke symmetry and groove-root shape remain proxies; the measured lower-leg and outer-lip interfaces control our attachment.

Actual open/closed swept clearances, tire runout, front surface condition/grip and end-switch placement remain site/commissioning checks. Manual M1 remains attended hold-to-run; this revision adds no automatic thermal or jam protection.

## Purchasing update P1 — 23 October

The user confirmed 28 mm usable straight length on the lower C-yoke leg, matching
the existing model. The 22 mm keeper has 6 mm total spare length, with modeled
end margins of 1 mm and 5 mm. Its contact area is nominally 363.22 mm². Surface
condition and real clamp slip still require inspection. The simple attachment
plates are retained with the user's approval.

The [purchase-interface audit](../../procurement/2026-10-23/purchase_fit_checks.json)
checks the stock McMaster 8896T104 U-bolt and 6963T93 M16 conduit fitting with
7877N128 locknut against unchanged native geometry. The selected 6959T25 nylon
conduit fits that fitting. The native retains the previous larger conduit display
proxy; the replacement's body, nut and thread envelopes are checked separately.
Native CAD and SendCutSend/print geometry are unchanged by purchasing P1.
