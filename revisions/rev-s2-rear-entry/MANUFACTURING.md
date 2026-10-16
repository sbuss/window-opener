# S2 assembly and fabrication

S2 returns the single conduit entry to the rear hinge end. The stock fitting seats in the metal flange, while a27mm ASA opening clears the body. S1 spring adjustment is retained. This revision uses a formed aluminum load base and two ASA prints. Zero custom CNC parts. Motor,bearing,hinge and spring reactions stay in metal. Four sheet-metal pieces remain:base,rear hanger,and two front jaws. Existing stock axle/clamps/drivetrain and shaded wall controls are retained. New supplier pricing has not been quoted.

The user-reported R2 housing quote is $760. S removes that machining
operation; it does not claim a new supplier price or total project cost.
Native SHA256: 11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41. S1 and R2 are retained unchanged.

## SendCutSend files

Use the four individual STEP files in `sendcutsend/` for a sheet-metal
quote. Select the material/thickness/process in `sendcutsend/UPLOAD_GUIDE.md`.
These are individual fabricated parts,not the full assembly. Do not select
billet CNC machining. DXFs are matching flat references. Confirm the bend
preview before ordering;the platform/supplier has not accepted this model.

S01 is0.187-inch5052-H32,4.7498mm,with FOUR90-degree bends:two low side
flanges,one rear hinge flange and one local inward spring return. Inside
radius6.35mm,K=.43 follows SCS's published0.187-inch5052 table. Ordinary
clearance holes locate purchased mounts;there are no bearing fits,tapped
bosses,undercuts or machined pedestal pads. Nominal outside width76mm.
The local return must be formed before it obstructs access for the side
bend. The supplier's actual tooling/sequence still needs preflight.

S02 is0.125-inch304,3.175mm,with ONE93-degree bend (87-degree included).
Its inside radius is3.81mm,K=.38,updated to SCS's0.125-inch304 table.
The fixed hinge remains tilted3degrees. Do not use R2's provisional blank.
S03/S04 are flat0.125-inch6061-T6 jaws;S03's draw-bolt hole moved fromX=-25
toX=-18. Mixing old and new front jaws would move the spring off its seat.
Deburr all cut edges and holes. Supplier dimensional/bend acceptance is
separate from digital geometry validity.

## Load path and assembly

1. Inspect the old vertical C-yoke and tube. User measurements:86mm tube
   circumference,30mm yoke width,22.225mm pulley width. Accept3–5mm old
   strap thickness at the front jaw. Other site dimensions are photo-derived.
2. With the metal base on the bench and motor absent,fit the ASA shell
   around it. Two M4x14 screws capture it with3mm metal spacers,0.8mm
   washers and2.2mm thin nuts. The2.5mm plastic web floats with0.5mm axial
   allowance;do not remove the limiters or tighten directly onto plastic.
   Slide four ordinary M3nuts into the inward lid pockets;leave lid off.
3. Install the stock M16 conduit fitting through the metal rear flange
   atX=-16,Y=-94,Z=-165.5. Seat the1.5mm seal against metal;use the defined
   3.5mm locknut inside.11mm thread leaves1.2502mm nominal projection
   beyond the nut. The27mm ASA opening clears the24mm fitting body;
   plastic is not a second mounting layer. Feed the wires before installing
   the motor. Route a bundle at most7mm diameter around its left rear
   corner with the checked R21 internal S-bend,then beside it. The exact
   guide points are inoutput/rear_entry_checks.json. This is a wire-bundle
   route,not the external13mm conduit's bend radius.
4. Motor feet use10mm stock spacers,M4x20 screws and0.8mm washers;
   bearing clamp uses3mm spacers,M4x14 and0.8mm washers. Both bolt to
   the metal floor. Keep the purchased coupling,cartridge,stock shaft and
   Nub. Align the relaxed coupling before tightening and check free
   rotation. Accept0.10–0.30mm cold shaft endfloat. Tie wires to the metal
   motor mount using heat-rated ties;keep them out of coupling and tire.
5. Install rear U-bolt/bent hanger and stock GN237 hinge. All four hinge
   screws use M6x16 DIN7991 and DIN439 M6 thin3.2mm nuts:two through
   fixed leaf/hanger,and two through moving leaf/4.7498mm rear flange.
   No printed hinge ears. Maintain the external flexible conduit service
   loop beside this hinge,away from the old screw and window travel.
6. Fit front jaws and stock M5x70 draw-bolt atX=-18,Z=-59 to-53.
   Jaw slot5.5x11.5mm;base shelf8.5x14.5mm;lid9.5x15.5mm. Put one
   5.3x10x1mm washer above and below the jaw,then M5 DIN439 thin jam
   nut below. Support and unload before sliding;hold bolt head while
   locking the jam nut. The lower spring nut independently sets preload.
   Set coil length22.5mm initially with the20mm stop sleeve. Upper15mm
   washer bears on the metal shelf atY=-64. Recheck all release travel.
7. Attach printed lid with four M3x10 screws using light hand tightening.
   Controller stays in the shaded wall box fromcontrols/rev-c. Commission
   actual travel,grip,traction,limits,jam cutoff and hot reversing operation.

The drive/spring load path is metal shelf ->side flange/floor ->stock
bearing/wheel;rear hinge loads go through the metal rear flange. The new
rear port removes metal locally;its two remaining ligaments are included
in the net-section load screen. Plastic carries no drive or suspension load.

For shell service,remove the lid,support the conduit,undo the M16 locknut
and withdraw the fitting outward from the metal flange with wiring slack
before releasing the two shell screws. Do not force the closed rear hole
past the fitted connector. Restore the metal seal/nut seat and wire routing
on reassembly. No disconnection or soldering is intended if sufficient
service slack is installed. This sequence needs physical commissioning;
CAD collision sampling is not a demonstrated maintenance procedure.

The ASA shell is open underneath around the metal base;metal floor and
overlapping skirt provide coverage. Thermal slots in the two shell webs allow expansion along the base.
Two shell fastener tips remain visible
below. This is a dust/sun guard,not a claimed waterproof or IP-rated enclosure.
The lid and shell may be removed without releasing the metal spring seat.
The shell requires withdrawing the rear conduit fitting as described above.

## Heat and physical limits

Design target:150°F /65.56°C. Use a light-colored ASA formulation with
published heat/UV data. HDT is not a continuous-load guarantee;no drive,
spring or bearing alignment relies on printed material. Stock metal
compression limiters keep shell screw preload out of ASA. Captive-nut lid
bosses support only the cover;do not overtighten. Allow shell thermal
expansion and measure real clearances after printing.

The20/50/65.56/70°C screens inload_checks.json are dimensional/static
screens,not a hot-service rating for the motor,grease,stock hinge or printed
part. A printed shell also dissipates heat differently from an aluminum
box. The existing motor-case sensor and thermal cutoff remain necessary;
the earlier enclosure thermal resistance cannot be reused as proven.
Motor case/heating,conduit restoring force,print quality,old clamp grip,
tire traction/runout and real endpoint mounting require commissioning.
The separately documented controls are not a fabricated or commissioned PCB.
