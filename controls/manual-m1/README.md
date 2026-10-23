# Manual M1 — hold Open / hold Close / release to stop

Current electrical purchasing update, 23 October 2026. User-selected behavior:
**hold either direction to move; releasing returns the switch to Off.**

Use a spring-return DPDT switch to reverse the existing 12 V motor. Two
normally closed power limit switches interrupt their respective directions.
A diode across each limit lets the motor reverse away from that end. This
needs no ESP, motor-driver board, regulator, firmware or custom PCB.

- [Exact parts, prices and purchase links](PARTS.md) — **$128.80** starter allowance.
- [Wiring drawing](wiring.svg) and [connection-by-connection wiring list](wiring.csv).
- [Interactive circuit review](review.html) — test Open, Close and either limit.
- [Supplier sources and rating distinctions](SOURCES.md).
- [Reproducible circuit/document checks](verification.json).

This revision delivers the attended manual circuit. It supersedes the earlier
manual H-bridge circuit for this phase; [smart Rev C](../rev-c/SYSTEM_DESIGN.md)
is retained as a future design. **Normal endpoint stopping is automatic. A
mid-travel jam is not: release immediately if the motor stalls or the tire slips.**
The 2 A fuse protects the wiring; the published 1.6 A motor stall is below it.
There is no automatic jam detector, travel timeout, thermal cutoff, active
braking or power-return interlock in M1. Do not use a latching switch or add
timers/remote relays to run it unattended.

## Circuit and terminal assignments

![Manual reversing circuit with directional limits](wiring.svg)

The drawing is an electrical schematic, not a view of the switch's underside.
Use the manufacturer's terminal diagram and an **unpowered continuity test**
to identify the lugs. The E-Switch 100 DP4 drawing gives commons **2 and 5**;
one held position closes **2–3 and 5–6**, the other **2–1 and 5–4**. Center
opens both poles. Label the former position Open after commissioning motor
direction. Do not infer terminal numbers from the position of the toggle handle.

| SW1 lug | Connect to |
|---|---|
| 1 | Supply 0 V (J1 sleeve) |
| 2 | X, wire to OPEN-limit branch |
| 3 | Fused +12 V |
| 4 | Fused +12 V, jumper from 3 |
| 5 | Y, wire to CLOSE-limit branch |
| 6 | Supply 0 V, jumper from 1 |

**J1:** use the center-pin lug for positive and the actual sleeve lug for 0 V.
Its third lug is a sleeve shunt; leave it insulated and unused. Confirm sleeve
continuity with the plug inserted. Supply output is nominally 5.5/2.1 mm,
center positive; L721A is the matching nominal 5.5/2.1 mm size with a long
bushing. Verify the received connector's seating and polarity before powering.

**Limits LO and LC:** black is COM, red is NC, blue is NO on the selected
prewired D2VW-5L2-1MS. Use black and red; insulate each blue lead separately.
The old SS-01GL2 gold signal switches are unsuitable here. Do not substitute
them into this motor-current circuit.

**Diodes:** DO anode → P, banded cathode → X. DC anode → Q, banded cathode → Y.
Both bands face the switch side. Solder short insulated copper pigtails to the
diodes, insulate the joints, and connect the pigtails to the WAGOs. Do not
insert component leads into wire connectors as though they were qualified wire.

| Junction | Three wires, one per port |
|---|---|
| JX | SW1 lug 2; LO black; DO cathode pigtail |
| JP | LO red; DO anode pigtail; motor P |
| JY | SW1 lug 5; LC black; DC cathode pigtail |
| JQ | LC red; DC anode pigtail; motor Q |

Motor P/Q names are assigned by the required rotation; they are not assumed
factory wire colors. Identify the **two motor-power leads** using the existing
motor drawing; the encoder wires are unused and individually insulated. If
Open turns the wrong way, unplug power and swap only the two motor leads at
P/Q; keep the limit/diode assignments intact.

C1 is a nonpolarized 100 nF ceramic directly across the motor terminals. TVS1
is the **bidirectional CA** part, also across those terminals, with short leads.
Insulate these soldered joints. Do not put an ordinary flyback diode or a
polarized electrolytic across a reversing motor. Never solder while plugged in.

## What happens at each end

| OPEN limit | CLOSE limit | Hold Open | Hold Close | Release |
|---|---|---|---|---|
| Released, NC closed | Released, NC closed | Open | Close | Power off |
| Actuated, NC open | Released, NC closed | Stopped | Back away via DO | Power off |
| Released, NC closed | Actuated, NC open | Back away via DC | Stopped | Power off |
| Actuated, NC open | Actuated, NC open | Stopped | Stopped | Power off |

With a limit held open, its diode conducts only while backing away. The flag
must release the switch promptly so the NC contact takes over. Do not route a
full travel cycle continuously through a bypass diode. Off disconnects both
motor-power legs; any residual coasting must be included in endpoint placement.
Pause in Off before reversing. If power is restored while the switch is held,
motion can resume: let it return to center before plugging in.

## Box, single entry and wire lengths

Put the 12 V supply, fuse and wall switch in a cool, shaded location. Bring only
low-voltage wiring toward the window. No mains wiring is required inside either
the wall box or opener housing. Unplugging the adapter is the master isolation;
keep it accessible. Do not mix this circuit into a mains switch box.

The listed 90 × 90 × 60 mm box has ample gross room for the approximately
13 × 9 mm switch body and 23 mm long jack, with solder-lug/wire clearance.
Mount them apart (at least 30 mm center spacing) with at least 20 mm clearance
from their bodies to other terminals; keep the inline fuse accessible. This
is an electrical layout allowance, not a new modeled enclosure. Use the
manufacturer's panel holes: switch nominal 6.35 mm bushing; jack recommended
8.00 mm opening with 7.37 mm antirotation flat. Trial fit supplied washers/nuts
and the actual wall thickness before drilling the final box; no precision CNC
work is needed. Use appropriate wall fixings for the wall substrate.

Keep the four window junctions and bypass diodes insulated, retained and clear
of the tire/springs inside the printed guard, or an existing suitable junction
box. Do not leave live parts loose against the metal base. This circuit does
not require a second housing entry: X/Y and the four limit wires can share the
**single rear entry/conduit** already planned, branching at a fixed junction.
Provide a slack service loop for the housing's real swivel and the friction
drive's release motion; the wiring must never act as a restraint. Do not run
rigid conduit directly between fixed structure and the moving housing.

The current kit includes **75 ft total single-conductor wire** for the user's
20 ft wall route, including its service loop. Two conductors consume 40 ft on
that main run. The wire allowance also covers up to 4 ft per limit branch,
about 1 m of internal wiring and 20% cutting/slack margin. Label both ends of
every gray conductor before pulling it through.

The selected **25 ft flexible UV-resistant nylon conduit** covers the 20 ft
main route plus 5 ft reserve. Matching M16 fittings and locknuts are in the
current buying list. That reserve does not cover two additional 4 ft conduit
branches: use protected factory leads/local sleeving or measure extra branch
conduit if needed. Fixed rigid wall conduit can instead be picked up at Home
Depot; the current continuous flexible run avoids transition fittings. Keep the
moving loop free and support the fixed run using fixings suited to the wall.
Wall substrate, support spacing and actual limit mounting positions require
installation inspection; no guessed wall-anchor kit is included.

`total conductor metres ≈ 1.2 × (2 × wall-to-window route + 2 × OPEN-limit route + 2 × CLOSE-limit route + 1 m internal wiring)`

For the 20 ft main route and assumed 4 ft branches to each limit, the electrical
loop is about 18.07 m including 1 m internal wiring. A conservative 22 AWG
allowance of 0.060 Ω/m at 20°C, adjusted to 65.6°C, gives about **1.28 Ω**.
At the published 0.48 A load point that is approximately **0.61 V drop**; at
1.6 A stall it is **2.05 V** and **3.27 W** distributed through the wire.
These estimates exclude switch/contact and diode losses and are not measured
performance. Check voltage at the motor under real load; shorten the wiring or
increase conductor size if needed. Do not raise the supply above 12 V. Release
the switch promptly if motion jams; the 2 A fuse is not a motor stall cutout.

## Heat and component ratings

150°F = **65.6°C**. This circuit removes the ESP/driver/regulator heat sources
from phase 1. It does not establish a 150°F motor/gearbox/tire rating.

| Item | Documented selection / design use |
|---|---|
| Wall supply GST25U12 | 12 V, 2.08 A; manufacturer's high-temperature derating applies. Locate in cool shade, design ambient ≤40°C. No 2.08 A at 70°C claim. |
| SW1 | 5 A at 28 VDC **resistive**; manufacturer −40…85°C. Mount in cool wall box. |
| LO / LC | 5 A at 30 VDC **resistive**, −40…85°C under catalog humidity conditions; see sources. Protect from direct sun and condensation. |
| Wiring / shrink / WAGO | 105°C wire, 135°C shrink, 85°C connector ambient ranges; secure away from motor hot spots. |
| C1 | X7R, 50 V, −55…125°C. |
| Bypass diodes | 5 A headline rating is conditional on lead/thermal test conditions; use only briefly when releasing a limit, then NC contact carries current. |
| Motor and tire | Prior heat audit still lacks exact motor duty/allowable temperature and grade-specific tire hot-life data. No blanket 150°F qualification. |

The 2.08 A supply covers the published 1.6 A stationary motor current at the
specified cool location. The 5 A switch ratings provide current headroom but
are **not a manufacturer-rated 5 A DC motor-load life guarantee**. The capacitor
and bidirectional TVS suppress motor transients; contact life/transients remain
bench checks. A hot motor can still generate roughly 19.2 W at stationary
12 V / 1.6 A input. Attended release stops that input; the fuse need not open.
Begin at room temperature, do not deliberately hold a stall, and do not infer
hot-room approval from a successful short bench test. Preserve the existing
[heat audit](../rev-b/THERMAL_AUDIT.md) for hot-operation qualification.

## Build and commissioning sequence

Tools: soldering iron/solder, insulated wire stripper/cutter, heat-shrink tool,
multimeter with continuity/diode modes, drill and appropriate box/wall tools.
No programming tools are needed.

1. **Power unplugged, motor disengaged from pulley.** Identify SW1 contacts with
   continuity: both poles open in center; only the specified pair closes at
   each held position; both sides spring back. Verify limit black/red closed
   when released and open when actuated. Verify each diode with diode mode
   before installing; a contact closed across it otherwise masks the test.
2. Fit/label the switch and jack; wire the fuse and crossover jumpers first.
   Verify no sustained short between J1 center and sleeve in any switch
   position with motor disconnected. Check band direction and joint insulation.
   Put shrink onto wires before soldering; insulate unused shunt/NO/encoder leads.
3. With SW1 centered, measure adapter output: approximately 12 V, center
   positive. Unplug, insert the 2 A fuse and connect the short bench harness.
   Keep the adapter plug accessible. Do not attach the tire to the pulley yet.
4. Connect motor, plug in, briefly hold Open; release must stop power. Confirm
   rotation and assign P/Q. Test Close and release. Correct motor leads with
   power unplugged if required. Pause in center before reversal.
5. Hold Open while manually actuating LO: motor must stop. Keep LO actuated
   and hold Close: it must run away; release LO. Repeat with LC/Close/Open.
   Both limits actuated must inhibit both directions. Repeat after final wiring.
6. Power unplugged, mount the limits on **actual window/linkage position** so
   flags trip before mechanical end contact. Motor rotation/time alone is not
   position because a friction wheel can slip. Provide overtravel allowance
   within the exact switch's catalog geometry, and a flag that releases on
   backing away. Bracket locations are site-fit items, not established by M1.
7. Verify all service loops and the guard with the housing swiveling and drive
   released. Engage at minimum useful traction; make short attended moves,
   then complete each direction while ready to release. Set limits early and
   approach the desired endpoint incrementally. Record travel time/current,
   coasting distance, contact behavior and motor/tire heating. Avoid stall tests.
8. Stop using it if a limit fails, contacts stick, wiring heats, a diode remains
   in conduction through long travel, or the tire slips/stalls; unplug before
   adjustment. Log results before treating this as a working installed opener.

The supplied verifier checks every selector/limit state, polarity and modeled
direct supply shorts, and demonstrates that diode faults can defeat stopping.
It is a DC connectivity check, not a physical test, transient simulation or
single-fault safety certification. The native FreeCAD model and exports are
unchanged; larger power-limit switch mounting has not been added to CAD.

## Adding smart control later

Keep motor/supply/limits/suppression and labeled X/Y/P/Q wiring. The unused
encoder is available for a later design. Future automation needs a controller
with current/time/thermal/position handling and a suitable DC motor driver.
The wall switch can then become a command input after an appropriate interface
and contact-wetting review. **Never parallel the DPDT motor-power outputs with
an H-bridge.** The switch must be disconnected from motor power and rewired as
part of that upgrade. Google Home/Home Assistant, schedules and temperature
sensors are deferred; M1 does not require buying any of them now.
