# Unified local gate playground

Purpose: compare retained rays and punched stars, scale the map from the
handle, and see which finite rays reach the door frame. Keep all prior
datasets/framing options accessible in one offline page.

Palette: paper white #ffffff, drawing-board blue-grey #e8edf1, ink #243341,
secondary ink #61727d, steel blue #35607c, divider #bdc9d1. The existing
charcoal gate and brass handle carry the visual emphasis.

Type: Avenir Next with Segoe UI/system sans fallbacks. One family; controls
14–15 px, main title 25 px. Use normal sentence-case labels.

Layout: a compact 280 px control column beside a large gate preview.

    map + style       |             gate
    count + zoom      |          preview
    material details  |      frame-contact count

Stack controls above the gate on narrow screens. Keep controls left-aligned.
No service login, remote assets or publish flow. Preserve the currently open
local-file URL as an alias of the new standalone page.

The drawing is the main event. Zoom changes star positions, not metal widths.
Rays stop at in-panel stars, or at the outer panel boundary if their stars
are beyond it. Count geometric frame intersections without claiming strength.
Punched stars cut only the interior; keep the perimeter steel intact.
Spread the selected angular interval across a user-chosen fan angle while
preserving radial distances. Fit to 180° makes both boundary rays vertical
and recomputes when the selected stars change. Preserve original projection
as a reset option. Keep optional rotation separate under material details.

For sheet cutting, add curved ribs and local stencil tabs. Check final
polygon connectivity, including nested islands, plus a minimum-width core.
Opening fragile slivers and widening undersized retained rays are explicit
material edits. Keep an unsupported comparison toggle and support highlight.
Use a background worker, cancel stale jobs and gate cut-outline export on
the current result. Show live raw geometry while a range is held; run no
filtering until release. Keep that raw preview visible while computing.
Default guesses: 3 mm sheet, 10 mm bridges, 120 mm
radial spacing and 3 mm minimum web. These require fabricator review.

Verification: exact endpoints and clipping, monotonic frame contact with zoom,
all source/style options, independent hole/ray masks, persistence, exports,
offline loading and responsive browser inspection where permitted.

Wedding punched-star maps offer a Milky Way background toggle and density
slider. Use fainter catalog stars near the Galactic plane, sharing the
foreground projection and transformations. Keep nominal 3 mm holes smaller
than prominent foreground stars, with aperture clearances. Density is a
decorative emphasis, not photographic brightness. Include these apertures
in the same release-only sheet pass and exports.

Add a 24-hour Wedding clock with ±12 hours around the confirmed 5:38 p.m. PDT. Show local
date/time, a gold wedding-time marker, precise range and ±15-minute buttons.
Advance the local sky by sidereal time, filter rising/setting stars and
move the background in the same projection. The visible zero and gold marker
use the official marriage time; retain the 6 p.m. astrometry reference in
source metadata for existing studies. Both dial and range use live preview
and release-only supports.

Offer constellation figure connections as actual round holes or rounded
dash cutouts, with an all/single selector. Join only plotted HIP stars
after existing transformations; leave clearance around star apertures,
clip inside the frame and preserve the handle guard. Width, total length
and steel gap are adjustable physical dimensions and do not scale with zoom.
Persist all controls and include them in support-cache keys. Show the live
cutouts during dragging; run sheet supports only after release. Both SVG
exports retain the connection openings.
