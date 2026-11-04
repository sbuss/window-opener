# Solar neighborhood gate — concepts A, B and C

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
