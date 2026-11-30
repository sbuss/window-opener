# Stock metal pin supports — 2026-11-04

Both printed ASA pin holders are replaced with **two WDS611-2005 steel swing
bolts**. Their closed metal eyes carry the cross-pin;their M5 stems pass through
the thick printed lower plate. One recessed15OD×1.2mm washer and M5 plain nut per
eye spread the load into10.8mm of remaining ASA. No printed pin bore or thin
plastic hook remains. The housing/lower plate still carry load: this change
moves the pin bearing/contact surfaces into bought steel.

Use the exact [WDS611-2005 small-eye part](https://www.wdscomponents.com/en-us/m5-x-25-x-5-swing-bolt-steel):
M5,25mm eye-center-to-tip,14mm threaded length,5mm bore,10mm eye OD and5mm eye
thickness. It is high-tensile606M36T steel with a chemical black finish. A generic
DIN444 substitute with12OD×6mm eyes is larger and is **not an approved fit**.
The manufacturer's US page lists$11.12 each ($22.24 for two) before destination
shipping/tax,with stock shown as fewer than50. This is a page price,not a
delivered checkout quote.

The eyes sit atX=±14mm,Y=-24.35,Z=-45.31. Their outside bearing faces span33mm.
The shortened [McMaster92981A911 shoulder screw](https://www.mcmaster.com/92981A911/)
has a5mm×35mm smooth shoulder,M4×0.7×5mm threaded end,9OD×4mm head and2.5mm
hex drive. Its minimum catalog shoulder diameter is4.928mm;the catalog strength
is140,000psi tensile. One M4 plain nut seats on the metal shoulder and leaves
1.8mm nominal thread beyond it. The35mm shoulder provides2mm total lateral
freedom around the33mm eyes. Threads stay outside the load-bearing span.

The pin contacts the top of the existing4.48mm steel yoke leg. Its5mm diameter
leaves0.34mm nominal clearance in the5.34mm gap. It occupies5mm of the28mm flat
length,with1mm nominal rear margin. The lower printed heel contacts the
underside of the leg. The eyes clear the yoke strip laterally by3.245mm per
side;the simplified existing casting has about1mm radial clearance at the eye.
The actual rusty casting/flat surfaces still need a physical trial.

Eye stems have5.6mm running holes and6.5mm neck relief extending toY=-36.33.
The supplier eye shape is represented by its main dimensions plus a conservative
5.5OD×11mm neck envelope;this is not a downloaded exact supplier model. The M5
nuts occupyY=-47.33..-43.33,leaving2.02mm of threaded tip beyond each nut.
Blind roof pockets clear the nuts/tips while the housing rocks. A broad8mm-deep
front underside rib restores the spring bridge section lost to those pockets;
a9.6mm-radius relief clears the18OD spring washer. The spring seat,21mm installed
spring length and drivetrain coordinates are unchanged.

## Load checks

At209N spring load,the pin reaction is435N and the underside heel reaction226N.
The fore/aft and transverse contact couple balances the eccentric drawbolt.
For the metal eyes and their washers,the screen deliberately puts the complete
pin reaction on one eye: about17.4MPa metal net/bearing stress,30.7MPa M5 thread
tension,2.81MPa ASA washer pressure and0.86MPa ASA punching shear.

These eye values are nominal section/bearing/thread screens;they do not
establish peak curved-eye/neck stress or a supplier working-load rating.

The pin calculation uses the **33mm outside-face span**,not the shorter28mm
center span,and the minimum4.928mm shoulder diameter. Calculated bending is
306MPa at maximum spring load and458MPa for the313.6N brief sensitivity. Both
are below the retained half-published-tensile screen of483MPa. This assumed
screen does not establish yield,fatigue or a catalog working-load rating.

Net-section properties come from actual native CAD,including stem holes,nut
recesses,drawbolt slot,roof pockets,rib and washer relief. At209N,the jaw's sum
of separate bending maxima is3.73MPa. The roof's conservative central-load
bound is5.02MPa;the actual eccentric-load calculation is3.80MPa. Both pass the
assumed6MPa hot-ASA screen;the brief sensitivity passes the assumed10MPa screen.
These are hand-calculation screens,not FEA or printer-specific creep validation.

Reprint **02_roof.stl and04_front_jaw.stl**. All other supplied STLs are unchanged
from milestone`c51a6d4`. Remove/unload the spring and remove the roof before eye
nut adjustment. Align both metal eyes and test the pin insertion by hand,then
seat the lower jaw squarely under the yoke with both M5 nuts. Apply a little
medium-strength threadlocker on the three metal retaining nuts,kept off ASA.
Snug without crushing the washer seats;do not use a metal-joint torque value.
Check that the pin nut reaches its shoulder,and that warm cycling does not
loosen the eyes or indent the printed plate. The prior printed-cheek version is
preserved in Git.
