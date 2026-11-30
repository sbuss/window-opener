# S1 assembly and fabrication

S1 adds a 6mm longitudinal spring adjustment slot, locked by two stock washers and one jam nut. S uses a formed aluminum load base and two ASA prints. Zero custom CNC parts. Motor,bearing,hinge and spring reactions stay in metal. Four sheet-metal pieces remain:base,rear hanger,and two front jaws. Existing stock axle/clamps/drivetrain and shaded wall controls are retained. New supplier pricing has not been quoted.

The user-reported R2 housing quote is $760. S removes that machining
operation; it does not claim a new supplier price or total project cost.
Native SHA256: ce977b6e3023adc5a27a7de9fa0727e3467c3ae0a5fd59e579bea64ced73ea71. R2 is retained unchanged.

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
   circumference,30mm yoke width,22.225mm pulley width. Accept3–5mm existing
   strap thickness in the front jaw. Other structure is photo-derived.
2. Install the rear U-bolt/bent hanger and stock GN237 hinge. Fixed leaf
   uses M6x16 + DIN439 thin nuts. Moving leaf also uses M6x16,now through
   the metal rear flange plus DIN439 thin nuts. No printed hinge ears.
3. Motor feet:10mm stock spacers + M4x20 screws +0.8mm washers. Bearing
   clamp:3mm stock spacers + M4x14 +0.8mm washers. Both fasten to the
   metal floor. Keep the original purchased coupling/cartridge/shaft/Nub.
   Align the relaxed coupling before tightening;measure free rotation.
   Accept0.10–0.30mm cold shaft endfloat. No custom shaft or bearing bond.
4. Fit the front jaws and M5x70 draw-bolt atX=-18,Z=-59 to-53.
   S03 slot:5.5x11.5mm;S01 clearance:8.5x14.5mm;lid:9.5x15.5mm.
   Put one5.3x10x1mm washer above and one below S03,then DIN439
   M5 thin jam nut below. Support/unload assembly before sliding.
   Hold bolt head and tighten jam nut to lock the chosen location;
   recheck full release travel. Keep10mm OD washers to fit plate edge.
   The lower spring nut adjusts preload independently of this lock.
   Spring lower washer/nut now sit6mm lower. The upper washer bears
   directly on the underside of S01's metal shelf atY=-64. Install the
   20mm stop sleeve and set actual coil length22.5mm initially.
5. The spring pushes through metal shelf ->metal side flange/floor ->stock
   bearing/wheel;rear hinge reactions pass through the metal rear flange.
   Plastic is absent from both drive and suspension load paths. Hold the
   mechanism while adjusting/unloading the spring. Commission traction,
   grip,travel and hot reversing operation with limits/jam protection.
6. Print S05/S06 in ASA. Install four M3nuts through the inward pockets.
   Slide the shell upward around the metal base. Two M4x14 screws capture
   it using3mm metal spacers,0.8mm washers and2.2mm thin nuts. The2.5mm
   plastic web has0.5mm total axial allowance:do not remove the limiter
   and tighten directly onto plastic. The base remains structural when
   the shell is removed. Four M3x10 screws attach only the lid.
7. One M16 conduit fitting is installed in the low front printed wall,
   below the tire. Maintain3mm land,stock seal and defined3.5mm locknut.
   This avoids a large hole weakening the metal rear hinge flange. Route
   the flexible service loop away from tire,old screw and window travel.
   The controller remains in the shaded wall box fromcontrols/rev-c.

The ASA shell is open underneath around the metal base;metal floor and
overlapping skirt provide coverage. Thermal slots in the two shell webs allow expansion along the base.
Two shell fastener tips remain visible
below. This is a dust/sun guard,not a claimed waterproof or IP-rated enclosure.
The lid and shell may be removed without releasing the metal spring seat.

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
