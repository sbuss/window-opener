# Bright-star data and chart attribution

HYG v4.1 by David Nash / Astronomy Nexus:
https://github.com/astronexus/HYG-Database

Source data:
https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv

Source and normalized factual subset licensed under Creative Commons
Attribution-ShareAlike 4.0 International:
https://creativecommons.org/licenses/by-sa/4.0/

Modifications for this study: selected catalog rows, removed close duplicate
directions, propagated proper motion and precession to the wedding date,
filtered the geometric horizon, selected framing, projected positions and
scaled marker sizes. Source digest and normalized inputs are in
`data/sky-study.json`. Added nearby-system comparison directions are from
the separately attributed historical RECONS sample.

The new HYG-derived bright-star chart graphics and comparison visualization
are shared under CC BY-SA 4.0 with this attribution. This notice covers
`data/sky-study.json`, `wedding-sky-comparison.html`, and the four new
`*sky-concept.svg/.png` chart pairs. It also covers the concept E
`punched-wedding-stars.html`, `data/punched-stars.json` and both
`punched-stars-*.svg/.png` chart pairs. The concept F `data/finite-rays*.json`,
`finite-wedding-rays.html` and three `finite-rays-*.svg/.png` chart pairs
also use this HYG attribution and CC BY-SA 4.0 license. Original engineering models keep
their existing licensing. No endorsement by the catalog author is implied.

The concept G `data/gate-playground.json`, `gate-playground.html`, current
`finite-wedding-rays-fixed.html` alias, `playground-*.svg/.png` material
views and browser review screenshots/export also carry the HYG attribution
and CC BY-SA 4.0 license. Changes include expanded full-hemisphere selection,
map zoom, frame clipping, style reversal for apertures and material sizing.
Concept K adds ribs, local tabs, widened retained rays, opened fragile
slivers and flattened cut-outline chart exports. Chart attribution remains
as above. The separately vendored polygon code retains its Boost/JSBN
licenses, documented in `vendor/README.md`; those licenses are not replaced
by the chart-graphics license.
Concept M uses HYG apparent visual magnitudes to size punched wedding-sky
apertures with a compressed flux scale and a radius floor. The source
catalog values and star positions are unchanged. The resulting aperture
graphics and brightness-hole review exports retain the same attribution.

Concept N adds `data/milky-way.json`: HYG stars of apparent magnitude
7–10.5 near the Galactic plane, propagated to the wedding date, filtered
above the geometric horizon, projected and sampled with a midplane weight.
The normalized subset, embedded playground data, Milky Way perforation
charts, cut outlines and browser reviews retain CC BY-SA 4.0 attribution.
Density selection is decorative; no observed diffuse-emission image is used.

Concept O adds `data/gate-time.json`, an expanded HYG subset covering
stars that can rise during the wedding-clock interval. Equatorial vectors
are propagated to the wedding date, close foreground companions removed,
and local sidereal rotation changes horizon selection and projection.
The normalized subset and clock chart/export/review artifacts retain
the HYG attribution and CC BY-SA 4.0 license above.

Concept Q adds dotted constellation figure guides from the Stellarium team,
Modern sky culture, commit `daace2add6a1bf886e8ee1934f51e9c69f818d18`:
https://github.com/Stellarium/stellarium/blob/daace2add6a1bf886e8ee1934f51e9c69f818d18/skycultures/modern/index.json

Author/license declaration:
https://github.com/Stellarium/stellarium/blob/daace2add6a1bf886e8ee1934f51e9c69f818d18/skycultures/modern/description.md

Stellarium team text and data are CC BY-SA 4.0. We retain Latin names,
constellation identifiers and HIP line pairs, deduplicate repeated edges,
join only selected chart stars, trim around apertures and clip to the panel.
The normalized subset, dotted guide review charts and browser review retain
that license and attribution. No constellation illustrations are included.
These connections are conventional figures, not official IAU boundaries.

Concept R converts those connections from colored guide annotations to
physical round or rounded-dash apertures. Changes include fixed physical
width/length/gap, clearance from endpoint stars, frame clipping, handle
guard protection, polygon subtraction and sheet-support cleanup. The
connection cutout charts and cut outlines retain the same attribution.
