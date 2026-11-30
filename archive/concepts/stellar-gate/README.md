# Solar neighborhood gate — concepts A through R

The user confirmed the official marriage time as **5:38 p.m. PDT on
27 April 2024 in San Francisco**. The current playground, clock anchor
and return button use that time. Earlier named studies below retain their
original approximately 6 p.m. reference and remain in the design history.

## Current playground

Open **`gate-playground.html`**. The already-open
`finite-wedding-rays-fixed.html` is an identical alias, so refreshing that
local-file URL now loads the unified playground. Both are complete offline
HTML pages, with no external script, font or data requests.

The controls include retained rays, stars punched out of solid steel, or
rays and their terminal stars punched out of solid steel;
wedding-sky or historical nearby-system data; all eight framing/projection
options; star count; pattern zoom from the handle; independent ray width
and marker/hole size; separate per-style handle guards; and review highlights.
**Fan spread** adjusts the selected angular range in 0.1° steps.
**Fit both ends vertically** spreads it over exactly 180°: first ray up,
last ray down. This remaps angular spacing and changes constellation shapes
slightly, while preserving each star's distance from the handle. The fit
recalculates when the selected map or star count changes. It applies to all
three steel patterns and is saved with the other controls. **Original spacing**
restores the catalog projection. An optional rotation offset remains under
Metal and star details; the fit button resets it to zero. Old saved rotations
from the superseded one-edge alignment control are cleared on migration.
The initial view is 1,000 wedding-window stars at 1.45× zoom and 5:38 p.m.
432 centerlines reach the 40 mm frame and 568 end inside. At 1× none reach
the frame; at 3×, 882 do. The page reports the changing geometric count as
the slider moves. Named 6 p.m. comparisons retain their earlier counts.

In the original chart geometry, a ray ends at its transformed star when that point is in the panel. When
zoom moves its star outside, the same finite segment is clipped to the
outer gate rectangle, joining the perimeter band on its way there. It is
never lengthened past an in-panel star. Clipping is computed explicitly;
stars are not moved independently. Ray widths and physical marker sizes do
not scale with zoom. Punched stars use the same positions but negative
openings, clipped to the interior to preserve the outer frame.
Punched rays use the same finite segments and width control, with negative
openings clipped at the solid frame and adjustable handle guard. Their
boundary count describes cutouts meeting the frame, not steel connections.
This style can leave narrow webs or isolated pieces that require fabrication
review. Its matching material export is `playground-ray-cutouts.svg/.png`.
`playground-rays-vertical.svg/.png` shows the default star selection with
its first ray aligned by rotation (the earlier concept I study).
`playground-rays-spread.svg/.png` shows both ends aligned vertically by
spreading, with zero rotation. Other named reviews retain original spacing.

"Save preview SVG" downloads the current material illustration, with review
highlights removed. It is not a laser toolpath or structural approval.
Frame counts describe the underlying chart's centerline intersections;
merged rays may share the same connection. With reinforcement off, interior
tips can remain unsupported at every zoom. Supports change the actual cut
outline and interrupt openings as necessary.

## Constellation connection cutouts

**Constellation connection cutouts** makes conventional figures from actual
holes or rounded dash apertures. They have the same open appearance as the
star holes, with no colored overlay. **Constellation to show** selects all visible figures or
one named constellation. This applies to all four Wedding sky maps and
all three steel patterns; it is hidden for nearby-system comparisons.
Connections use the actual selected stars after time, zoom, spread and
rotation, with clearance around each star and clipping inside the frame.
Missing endpoints are omitted, so cropped or sparse figures stay partial.

At the current wedding-time crop (2,000 stars, 1.1× zoom, 180° spread),
15 figures have drawable connections. This differs from the 20 catalog
constellations represented by stars: a single star is not a drawable figure.
The toggle and selection persist. Under **Connection size**, starting
dimensions are 4 mm cut width, 8 mm total dash length and 12 mm steel gap.
Set dash length to zero for round holes; effective cut length is at least
the width. Width, length and gap stay fixed in millimetres as the sky zooms.
The cutouts enter the steel polygon pass, support cache and both SVG exports.
The live mask updates during dragging; support cleanup waits for release
and may alter fine connections. The frame and solid handle guard remain.
Reviews: `playground-constellations-all.svg/.png`,
`playground-constellations-orion.svg/.png`, and
`playground-constellations-supported.svg/.png` with a matching cut outline.

`data/constellation-guides.json` contains 88 figures and 695 HIP-to-HIP
segments from the [Stellarium team's Modern sky culture](https://github.com/Stellarium/stellarium/blob/daace2add6a1bf886e8ee1934f51e9c69f818d18/skycultures/modern/index.json),
pinned to the recorded commit and source digest. These are conventional
figure connections, not IAU region boundaries. Only identifiers, names
and segments are retained; no illustrations. Text/data license: CC BY-SA 4.0.
To regenerate the normalized subset, download that pinned JSON and run
`python3 concepts/stellar-gate/prepare_constellations.py /path/to/index.json`
before rebuilding the playground data and HTML.

## Wedding clock

Drag the **Wedding clock** dial forward or backward from 5:38 p.m. PDT on
27 April 2024. One turn is 24 hours, covering 5:38 a.m. that day through
5:38 a.m. on April 28. The gold marker is wedding time. A minute-resolution
slider, ±15-minute buttons and **Back to wedding time** provide precise
and keyboard-accessible control. The date readout follows San Francisco
time across midnight. The time offset persists with the design and is
included in export filenames and cut-outline state metadata.

All four Wedding sky maps recalculate projected positions and filter the
geometric horizon. The fixed local viewing direction advances relative
to the stars using [USNO mean sidereal time](https://aa.usno.navy.mil/faq/GAST).
Stars rise/set and the Milky Way moves with the same sky, rather than
rotating the finished gate drawing. At nonzero offsets, the brightest
available catalog records refill the selected window/hemisphere, up to
the map's original count limit. Background density remains decorative.
Nearby-system comparison maps retain their historical fixed selections.

`data/gate-time.json` contains 53,449 foreground candidates through V 8.5
and 20,683 faint Galactic-plane candidates, including stars below the
original horizon. Mean equatorial directions include wedding-date proper
motion and precession, held fixed over the 24-hour span. The model omits
refraction, nutation, aberration, venue skyline and weather. Daylight does
not hide chart stars. Returning to zero on the visible slider restores
the official 5:38 p.m. sky. For compatibility, source `timeOffset` remains
minutes from the retained 6 p.m. astrometry reference: wedding time is −22.
`weddingTimeUtc` and `timeReferenceUtc` identify both epochs in saved/exported
states. Existing saved selections keep their absolute time when reloaded.

The raw pattern changes live while dragging either time control. Support
work waits for release, stale results are cancelled, and cut export waits
for the new outline. Saved comparisons are `playground-clock-before.svg/.png`
and `playground-clock-midnight.svg/.png`, with a matching midnight cut
outline. These use 2,000 foreground stars, 1.1× zoom, 180° spread, 0.7×
foreground size and 60% background; the supported midnight study uses
7 mm bridges and 60 mm rib spacing.

## Brightness-sized punched stars

In **Stars punched out of solid steel**, all four Wedding sky maps size
apertures from the HYG `mag` field: apparent visual magnitude, as documented
in the [catalog schema](https://github.com/astronexus/HYG-Database/blob/main/hyg/README.md).
Brighter stars get larger holes. Unlike the earlier capped marker sizes,
fainter stars continue to vary instead of reaching one common size.

At 1×, radius in mm is `sqrt(1.5² + 8² × 10^(-0.2 × magnitude))`.
Area above the 1.5 mm radius floor is proportional to the square root of
apparent flux, compressing the dynamic range for a readable/cuttable design.
The standard [magnitude/flux relation](https://www.astronomy.ohio-state.edu/ryden.1/ast292_1.html)
is `flux ∝ 10^(-0.4 × magnitude)`. This is a visual size mapping, not a
calibrated light-transmission reproduction. It uses catalog magnitudes,
without ceremony-specific atmospheric, daylight or variability corrections.

**Star-hole size** scales every radius, including the floor. At 1×,
magnitudes 0, 3 and 6 give diameters of approximately 16.3, 8.6 and 5.0 mm.
Zoom changes positions, not diameters. The preview reports on-panel sizes
before support cleanup; fabrication can further alter apertures. Entries
without a magnitude retain their original marker size. Ray styles and
nearby-system maps retain their existing sizing. Live-drag behavior stays
unchanged. Matching supported review: `playground-brightness-holes.svg/.png`
and `playground-brightness-holes-cut-outline.svg`.

## Milky Way background

All four Wedding sky maps offer **Show Milky Way background** in the
punched-star style. **Background density** adjusts smaller perforations
behind the brightness-sized foreground stars. It starts at 60%, targeting
1,200 additional holes, with up to 2,000 at 100%. Fewer may fit after
zooming, clipping and clearance checks. Foreground count and sizing are
independent. Background holes have a fixed nominal 3 mm diameter;
zoom changes their positions, not their size.

These are HYG catalog positions, apparent magnitude 7–10.5, within 12°
of the Galactic plane and above San Francisco's geometric horizon at
6 p.m. PDT on 27 April 2024. Proper motion and precession use the existing
wedding-date pipeline. Both layers share the same projection, spread,
rotation and zoom. Weighted selection emphasizes the midplane; this is
decorative density, not a photographic dust or surface-brightness model
or a claim of daylight visibility. The J2000 Galactic pole follows the
[Astropy Galactic frame definition](https://github.com/astropy/astropy/blob/main/astropy/coordinates/builtin_frames/galactic.py).

The normalized source has 6,557 unique stars across three projection
layers of 4,000 candidates each. Background holes skip the frame, handle
guard and neighboring apertures, with at least the selected minimum-web
gap (and a 2 mm floor). They enter the same sheet-support cleanup and
cut-outline export as foreground holes. Dragging updates the raw preview
immediately; support processing still starts only on release. Reviews:
`playground-milky-way.svg/.png`, `playground-milky-way-raw.svg/.png`, and
`playground-milky-way-cut-outline.svg`. The 3 mm hole size remains a
fabrication assumption.

## Sheet supports

**Reinforce for sheet cutting** is enabled by default. Editable starting
guesses are 3 mm sheet, 10 mm bridges, 120 mm radial rib spacing and a
3 mm minimum steel web. Thickness is an assumption, not a strength input.
Curved ribs and local stencil tabs join the surviving material. Fragile
slivers are opened up, and retained rays narrower than the minimum web
plus a 2 mm allowance are widened. Some fine star apertures merge or
disappear. Toggle supports off to compare with the original chart.

The polygon pass adds ribs, erodes by half the minimum web plus a 0.5 mm
allowance, joins core islands with tabs, and reconstructs the sheet. Both
the final steel and its minimum-width core must be connected. All actual
steel islands count, including solids nested inside holes. Coordinates
are quantized to 0.01 mm and circle sagitta is at most 0.12 mm. Only the
width-core audit simplifies numerical specks below 0.0144 mm²; actual
steel-piece counting does not ignore small islands. These are design
tolerances, not kerf allowances or structural validation.

The current 818-star view (1.15× zoom, 184.8° fan, 2 mm ray cuts, 1.5×
star holes) has 430 original steel components. The supported outline has
one component and one minimum-web core, with 46 local tabs and eight ribs.
Source state: `data/gate-sheet-user-view.json`. Matching reviews:
`playground-supported-current.svg/.png` and
`playground-supported-current-cut-outline.svg`. The 1,000-star retained-ray
and 484-star punched-ray supported comparisons are also saved.

**Save cut-outline SVG** exports closed boundaries at 900 × 1800 mm,
without review colors. Export is enabled only after the current support
check passes. While a slider is held, the unfiltered star/ray pattern
updates immediately at full opacity. No support work is scheduled during
the drag, including pauses with the mouse still held. Release starts one
background calculation for the final value; the live pattern remains
visible until its supported outline is ready. Keyboard/accessibility range
changes also commit. Starting another drag cancels stale work immediately.
Support highlights are amber; they are removed from exports.

These contours require actual dimensions, lock/hinge mounting details,
kerf, minimum cut slots, final thickness, mass, stiffness, deflection,
impact and reach-through review before cutting. Rib spacing is radial
spacing, not a verified maximum unsupported span. The offline polygon
library and its licenses are documented in `vendor/README.md`.

The two dense wedding maps each support up to 2,000 stars. Other views keep
their original sample sizes: 100/101 bright-star alternatives and 23/49/61/100
nearby-system alternatives. Bright and faint catalog samples are not a claim
of actual visibility in daylight or from a particular San Francisco venue.
For distance-based nearby fans, the zoom control also reports millimeters
per light-year; for sky maps it scales the projection uniformly.

Rebuild:

```sh
python3 concepts/stellar-gate/prepare_milky_way.py /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/prepare_gate_time.py /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/prepare_playground.py /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/build_playground.py
python3 research/verify_exports.py --gate-concept concepts/stellar-gate
```

The prior `build_finite_rays.py` now owns only the legacy
`finite-wedding-rays.html`; it does not overwrite the current-page alias.
Sources: `gate-playground-template.html.in`, `gate-playground-model.js`,
`gate-playground.js`, and normalized `data/gate-playground.json`. Review
exports: `playground-rays.svg/.png`, `playground-punched.svg/.png` and
`playground-rays-unclipped.svg/.png`. The browser's downloaded SVG is
retained as `playground-browser-export.svg`; desktop, punched and mobile
browser screenshots are saved as final review artifacts.

Validation includes eight maps × five zooms × two styles, exact source-star
or frame-boundary line termination, monotonic frame contact as zoom grows,
boundary-touch cases, fixed metal dimensions, native range-clamping when
switching catalog sizes, guards, masks, state and reset. Browser checks cover
all 16 map/style pairs, actual zoom and mode interaction, SVG download,
zero console errors, and no horizontal overflow at 390 px or 320 px.
Browser testing uses a loopback-only local server because automated browser
navigation does not support the local `file:` URL. The delivered HTML works
without that server. Site dimensions, thickness, joints, stiffness, finish,
hinges/mass and security performance remain unresolved.

A front elevation of a single flat steel gate infill. The Sun is at the
handle. Dark material remains steel; the spaces between the radial beams
are cut away. A continuous solid semicircle surrounds the handle and joins
the solid latch stile. All beams run to the perimeter frame. Circular star
nodes touch their own beams; they are retained material, not holes.

This is a visual study, not a CAD or fabrication release. The SVGs use a
mask to depict retained steel. They are **not laser toolpaths**. No native
FreeCAD file, STEP or DXF was created or regenerated. No previous
window-opener model was changed.

## Original two projections

The main view projects 100 nearby-system representatives from 3D onto a
plane through the Sun, then keeps the inward-facing 180-degree half plane.
We search 39,600 orientations adjacent to pairs of great-circle boundaries;
the maximum searched hemisphere contains **61 of the 100** systems. We then
choose a plane roll that separates more projected rays. All 61 centerlines
retain their actual orthographic projected direction. Orthographic
projection itself does not preserve all 3D angular separations.

The alternate view takes all 100 signed plane azimuths in [-180, +180]
degrees and divides them by two. It maps the full circle into [-90, +90]
degrees, preserving order but halving plane angular separations. This
creates the denser all-system fan without pretending that all 100 systems
occupy one actual hemisphere. The seam is discontinuous and follows the
main orientation; it was not separately optimized.

Circular nodes use the catalog's 3D distance at 30 mm per light-year along
their ray; the ray continues beyond the node to the frame. Thus the nodes
encode distance, while the silhouette beams provide the visual connection.
Some near-origin or overlapping nodes merge into the retained steel.

## Third idea: your wedding-moment hemisphere (concept C)

User-supplied date, location and approximate time: **April 27, 2024,
San Francisco, around 6 p.m.** Model the moment at 6:00 p.m. PDT using
37.7749° N, 122.4194° W (approximate city center; venue unspecified). This
corresponds to April 28 at 01:00 UTC. Fourteen half-hour snapshots,
5:00–11:30 p.m. PDT on April 27, show how the design changes around the
reported time and later that evening. This supersedes concept B's assumed
9 p.m. time; its original review remains available in Git history.

At the modeled 6 p.m. time, **49 of the same 100 sampled systems** are above
the geometric horizon. This option changes the hemisphere's selection to
the actual date, time and location, rather than maximizing its star count.
It is now the initial interactive selection; the two original projections
remain available and their SVG/PNG material previews are unchanged.

The inward axis of the gate fan represents the zenith. The upper fan edge
represents the northern horizon; the lower edge represents the southern
horizon. We project onto the north–zenith meridian plane, so east/west depth
is flattened. Projected bearings can overlap; this is not a full conventional
all-sky chart or a depiction of constellation shapes. Radial nodes retain
the original physical-distance convention, with the Sun at the handle.

`prepare_wedding.py` uses the published proper-motion magnitude and position
angle to propagate the J2000 coordinates, applies IAU 1976 mean precession,
then computes mean sidereal time and geometric altitude/azimuth. UTC
approximates UT1. The selection is altitude > 0°. No refraction, nutation,
aberration, parallax, perspective acceleration, skyline, weather or apparent
brightness selection is included. Mean precession/proper motion were not
retroactively applied to the original two artistic projection studies.

This keeps the original nearby-system subject. Most are too faint for
unaided sight, and brown-dwarf systems remain in the sample. A familiar
naked-eye wedding-sky variant would need a different, brighter-star catalog.
Furthermore, the reported 6 p.m. moment was before sunset (approximately
7:58 p.m. that day), so this option commemorates the overhead hemisphere,
including stars hidden by daylight. It does not claim actual visual
visibility. [Date-specific sunset table](https://www.sunrisesunset.com/calendar.asp?comb_city_info=San+Francisco%2C+California%3B122.4194%3B37.7749%3B-8%3B1&month=4&year=2024).

Sources for the horizon calculation:
[USNO mean sidereal time](https://aa.usno.navy.mil/faq/GAST),
[USNO altitude/azimuth](https://aa.usno.navy.mil/faq/alt_az), and
[ERFA's IAU 1976 precession model](https://github.com/liberfa/erfa/blob/master/src/prec76.c).
Date-specific results and proper-motion inputs are in `data/wedding-sky.json`.

## Concept D: nearby systems versus recognizable bright-star patterns

The new `wedding-sky-comparison.html` compares two subjects for the same
San Francisco wedding moment: April 27, 2024, approximately 6 p.m. PDT.
It preserves all earlier reviews and exports, which remain unchanged.

The initial **constellation window** is a uniformly scaled stereographic
view centered between Orion and the Big Dipper, rotated to fit those two
groups vertically within the gate. It crops the overhead hemisphere rather
than squeezing every direction into the panel. The nearby-system version
contains 23 of the original 100-system sample. The bright-star version
contains the 100 brightest selected HYG catalog entries that are above the
horizon and fit the sky window. Their faintest catalog visual magnitude is
4.06. No star or group was independently repositioned. Local sky angles
are preserved; projection scale varies with distance from the chart center.

The **full hemisphere** setting retains all 49 above-horizon nearby systems,
or the 100 brightest above-horizon HYG records plus Megrez (101 markers),
which completes the seven-star Big Dipper. This sample reaches catalog
visual magnitude 3.32. A stereographic horizon disk is mapped conformally
into a right half disk. A single rotation is selected to keep Orion and the
Dipper outside the handle shield. The transformation preserves local
angles, while global sizes and shapes change across the field. In this
full-sky view the minimum Orion-belt separation is only about 7.18 mm on the
assumed gate. The enlarged window increases that separation to about
18.55 mm, which is why it is the initial review setting.

For both subjects, the new marker positions encode **sky direction**, not
stellar distance. The handle still symbolizes the Sun and anchors the
support beams. It does not depict the Sun's actual apparent position in
the wedding sky. All support beams run from the handle to the perimeter
through their star marker. There are **no star-to-star or constellation
connection lines**. The Orion and Big Dipper selectors color their seven
main stars independently as a review overlay. Hiding rays is a pattern
inspection view; floating star markers are not an alternate fabrication.

The main 220 mm shield and prior 900×1800 mm gate assumptions remain.
Concept D uses provisional 4 mm support webs and magnitude-dependent
bright-star marker sizes; nearby markers have uniform size. These are
illustrative parameters with no material thickness or strength selection.
Some markers merge into the solid shield: 7/100 bright window stars;
12/49 nearby and 21/101 bright full-hemisphere stars. All 23 nearby window
markers and all highlighted Orion/Dipper members clear the shield.
Closely spaced beams and small marker gaps still require laser preflight,
minimum-web/slot/radius review, and physical stiffness/security checks.

"Bright" means potentially visible unaided **in darkness**, based on
catalog visual magnitude. It does not assert visibility at the reported
daylight ceremony time, through buildings/fog, or from a light-polluted
San Francisco location. The set is stars, excluding the Sun, Moon, planets
and deep-sky objects. Entries within one arcminute of a brighter selected
record are suppressed to avoid duplicating unresolved components; no
combined-light magnitude correction is claimed.

Bright positions, proper motions, names, constellation identifiers and
magnitudes come from [HYG v4.1](https://github.com/astronexus/HYG-Database),
David Nash / Astronomy Nexus. The same proper-motion, mean-precession and
geometric-horizon calculation as concept C is used. See
`SKY_DATA_ATTRIBUTION.md` for attribution and the CC BY-SA 4.0 data/chart
license. `data/sky-study.json` stores normalized selections, metadata,
projection parameters, landmark memberships and source SHA256.

```sh
curl -L --fail --silent --show-error https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv -o /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/prepare_sky_study.py /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/build_sky_study.py
python3 research/verify_exports.py --gate-concept concepts/stellar-gate
```

The new matching material views are `nearby-sky-concept.svg/.png` and
`bright-sky-concept.svg/.png` for the full hemisphere, plus
`window-nearby-sky-concept.svg/.png` and
`window-bright-sky-concept.svg/.png` for the enlarged window. Static files
show unhighlighted steel; the review adds optional gold highlights.
`verify_sky_study.py` checks projection round trips, catalog propagation,
landmark inclusion, handle-only beam topology, marker/export counts and
local framing/highlight/ray/state interactions. Static material renders
were visually inspected. Live browser use remains disabled in Work settings.

## Concept E: bright stars punched through a solid panel

The user removed the ray requirement for the bright-star version.
`punched-wedding-stars.html` now previews an otherwise solid steel infill
with round star apertures. There are no structural spokes, no constellation
connections, no handle-centered fan or special semicircular shield, and the
handle is ordinary hardware rather than the Sun/chart origin. The nearby
system ray designs and every earlier review remain unchanged.

The default constellation window keeps **all 100 previous star centers
exactly unchanged**. Cutout radii are 85% of concept D's marker radii;
brighter stars have larger openings. Close apertures overlap at four pairs,
so some stars share a merged opening. These are recorded in
`data/punched-stars.json`, not hidden by a claim of 100 disjoint holes.
All star locations in the earlier shield area now appear as holes through
the panel, subject to the illustrated hardware covering any nearby view.

With the radial restriction removed, the full-sky option uses a
**conventional circular stereographic chart**, north up and east left,
centered at the zenith. The same 101-star above-horizon selection is kept.
The horizon circle is 740 mm in diameter, centered at (465,900) mm on the
assumed 900×1800 mm panel; this makes the full sky a compact circular field
rather than stretching the constellations over the portrait gate. Hole
radii are `max(2.5, 4.8 - 1.15*V)` mm. Two close pairs overlap. The larger
window remains the initial design because it spreads the star patterns
over more of the gate.

The wedding date, city and approximate 6 p.m. PDT time remain the same.
The stars are potentially visible in darkness; actual daylight visibility
at the ceremony is not claimed. Gold constellation rings are optional
review overlays, initially off. They are not cut or engraved lines.

Source: `build_punched_stars.py`, `punched-stars-template.html` and
`punched-stars.js`. Exports: `punched-stars-window.svg/.png` and
`punched-stars-full.svg/.png`; both are material illustrations, not closed
laser toolpaths. Rebuild with `python3 concepts/stellar-gate/build_punched_stars.py`
and run the same root `--gate-concept` export verifier. New checks verify
the retained full-panel mask, 100/101 negative circular apertures, unchanged
window positions/inverse full-sky projection, recorded overlaps, absence of
all support rays, SVG/PNG integrity and framing/highlight/state interactions.
Both material previews were visually inspected.

Unresolved: actual gate/site dimensions, steel thickness, full-panel mass,
stiffness and hinge/support requirements, final aperture sizes and overlapping
holes, supplier kerf/minimum ligaments, hardware cutouts and fit, finish and
physical reach-through performance. This is a visual design milestone.

## Concept F: corrected finite rays and a denser star field

The user clarified the original line intent: **a solid retained line starts
at the handle, runs to its star, and stops there**. Previous ray versions
incorrectly continued beyond the star to the frame. Their history and the
separate punched-star idea remain preserved, but the new
`finite-wedding-rays.html` explicitly implements the corrected finite rule.

Each path has exactly two centerline points: `(80,900)` mm and its star's
projected `(x,y)` position. There is no subsequent segment, boundary
intersection, extended guide or frame connection. The small terminal star
disc is centered at that endpoint. Line caps are butt caps. Overlapping
rays can merge into common material; a longer ray may share a similar
direction with a shorter one, but each individual path still stops at its
own endpoint. The gold review example makes one such finite line visible.

The default is **1,000 catalog stars**, with 500 and 2,000 options. Star
positions use the same stereographic wedding-sky window, extended slightly
to bounds x=105–850 mm, y=50–1750 mm. Each center is propagated from HYG to
April 27, 2024 around 6 p.m. PDT in San Francisco and is above the geometric
horizon. No filler points are invented and no individual star is shifted.
The brightest 500/1,000/2,000 selected entries reach catalog V magnitudes
5.45/6.05/6.68. The deeper sets include stars too faint for unaided vision
under many conditions; no actual daylight or San Francisco visibility is
claimed. Entries within one arcminute of a brighter selected record are
suppressed. The old "100 nearest systems" is not the sampling rule here.

For a reproducible coverage check, split the expanded star window into
8×18 cells. Endpoint occupancy increases from 134/144 cells at 500 stars
to 144/144 at both 1,000 and 2,000. This measures catalog point coverage,
not open-slot dimensions or mechanical/reach-through performance.

Parameters are in `finite-rays-parameters.json`: assumed 900×1800 mm gate,
4 mm retained strips, 40 mm frame and the prior 220 mm solid handle radius.
`prepare_finite_rays.py` regenerates catalog data (requires numpy).
`finite-rays-renderer.js` builds the three matching SVG/PNG previews.
The repaired inline review contains a literal pre-rendered SVG with three
density layers from the same coordinates, and a small controller that only
toggles those layers. It does not parse the full star catalog or insert
runtime SVG/HTML. `data/finite-rays-runtime.json` remains the build dataset
with its base SVG. Reproduction:

```sh
python3 concepts/stellar-gate/prepare_finite_rays.py /tmp/gate-hyg-v41.csv
python3 concepts/stellar-gate/build_finite_rays.py
python3 research/verify_exports.py --gate-concept concepts/stellar-gate
```

Verification checks all 2,000 source-projected positions and horizon
membership, and all 3,500 exported individual line endpoints across the
500/1,000/2,000 views. It explicitly rejects extension beyond the star.
Matching terminal nodes, butt caps, SVG/PNG integrity and star-count/example
controls are checked. The 1,000- and 2,000-star material views were visually
inspected. No native CAD was regenerated or manufacturing file approved.

Free-ended strips change the mechanics: stiffness, bending/snags, merged
webs and narrow slits, material thickness, welding/finish, true dimensions,
mass, hinges and reach-through performance require fabricator/physical
review. A connected masked illustration is not a proven steel mechanism.

### Embedded-display repair

The user reported "An error occurred inside the visualization" for the
original concept F fragment. Its syntax, data and standalone geometry
checks passed, but those tests did not exercise the actual embedded host.
An exact host exception trace was unavailable. The original fragment had
no literal SVG drawing and required a roughly 496 KB JSON payload, global
renderer function, runtime `innerHTML` insertion and thousands of event
targets before anything appeared. This was a fragile initial-display path;
the specific host exception is not claimed to be reproduced.

The replacement is 195,375 bytes and includes the 1,000-ray view and Rigel
highlight as literal SVG. A tiny options payload and controller toggle only
three prebuilt density layers and three example overlays. Optional host
state failures cannot block local rendering. The canonical fragment is
updated, and `finite-wedding-rays-fixed.html` is an identical newly named
reference. `finite-rays-interactive.svg/.png` captures the default with its
gold endpoint example and provides a direct static fallback.

Regression checks parse the actual final fragment, confirm 1,000 initial
rays without script execution, compare all pre-rendered endpoints and
terminal discs with the catalog coordinates, enforce a sub-256-KiB
fragment and tiny options payload, and execute its actual inline script
with dynamic HTML forbidden and optional host APIs throwing. Controls
pass in both normal and failing-host-state cases. The default PNG was
visually inspected. Live embedded-host behavior remains unverified because
browser use is disabled. The prior three unhighlighted SVG/PNG exports and
all star positions remain unchanged.

The subsequent user screenshot identifies the remaining side-panel error:
it is opening `finite-rays-template.html`, while the completed generated
preview is already rendering in the chat. The source template contains
`__CONTROLLER__`, which throws a ReferenceError if treated as a finished
script; its options and drawing placeholders are also unresolved by design.
The build source is now named `finite-rays-template.html.in`, so it is not
offered as a finished HTML preview. Open `finite-wedding-rays-fixed.html`
(or `finite-wedding-rays.html`) for the generated, fully substituted view.
The verifier checks that the misleading `.html` source filename is absent.

## Source and limitations

[RECONS: The One Hundred Nearest Star Systems](https://www.astro.gsu.edu/RECONS/TOP100.posted.htm),
snapshot dated January 1, 2012; coordinates J2000.0. Retrieved November 4,
2026. The normalized factual subset and source SHA256 are in
`data/nearby-systems.json`. The source contains extra numbered candidates
101–108; these are excluded. One representative is taken from each
numbered system, including brown-dwarf systems. Companions are not expanded
into nearly coincident rays. Rank 1 uses Proxima Centauri as published.
This is a historical 100-system sample, not a claim about the current 100
nearest individual stars. No proper motion propagation was applied.

The count objective excludes some familiar stars, including Proxima and
Barnard's Star, from the 61-system view. They are present in the all-100
version. A later design could require particular landmarks at the expense
of maximum hemisphere count.

## Assumed dimensions and unresolved fabrication

Gate: 900 × 1800 mm. Handle: 80 mm from the left edge, halfway up.
Frame: 40 mm. Nominal ray width: 8 mm. Solid handle radius: 220 mm.
These are editable concept parameters, not site measurements. The
interactive view allows web widths 6–14 mm and shield radii 140–300 mm;
those ranges are visualization choices, not fabrication recommendations.

The shield clearly shows the intended access-blocking arc, but its real
size requires the lock, lever travel, setback, gate-to-post gaps and access
from adjacent openings to be measured. No reach-through protection has
been demonstrated. Closely spaced rays produce merging webs and narrow
slivers; supplier minimum slots, internal corner radii and kerf have not
been applied. Steel thickness, welded perimeter support, stiffness,
weight, hinges, latch, finish and corrosion protection remain undefined.
The depicted hardware is illustrative and has no modeled mounting holes.

## Files and reproduction

- `stellar-gate.html`: inline interactive review, self-contained fragment.
- `hemisphere-concept.svg/.png`: default 61-system material preview.
- `compressed-concept.svg/.png`: alternate 100-system material preview.
- `wedding-concept.svg/.png`: 49-system, approximately 6 p.m. wedding preview.
- `parameters.json`, `gate-scene.js`, `template.html`, `build.py`: matching
  review sources; both static views use the same renderer as the inline view.
- `prepare_data.py`: parse source and rerun orientation search (numpy).
- `verify.py`, `validation.json`: targeted visual/export integrity checks.

```sh
curl -L --fail --silent --show-error https://www.astro.gsu.edu/RECONS/TOP100.posted.htm -o /tmp/gate-recons-top100.html
python3 concepts/stellar-gate/prepare_data.py /tmp/gate-recons-top100.html
python3 concepts/stellar-gate/prepare_wedding.py /tmp/gate-recons-top100.html
python3 concepts/stellar-gate/build.py
python3 research/verify_exports.py --gate-concept concepts/stellar-gate
```

Build dependencies: Python, Node and `rsvg-convert`. Initial coordinate preparation
additionally requires numpy. SVG/PNG views were visually inspected; local
interaction checks run using a minimal DOM harness. A live browser review
was unavailable because browser use is disabled in Work settings.
