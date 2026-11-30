# Polygon geometry dependency

`clipper.js` is the unmodified JavaScript Clipper 6.4.2.2 source from
https://github.com/junmer/clipper-lib/blob/master/clipper.js, retrieved
2026-11-05. It is a JavaScript port by Timo of Angus Johnson's Clipper.
Boost Software License 1.0 is in `LICENSE-BOOST.txt`.

Its embedded JSBN code is by Tom Wu. `LICENSE-JSBN.txt` preserves the
copyright/permission/disclaimer distributed by the maintained JSBN mirror
https://github.com/andyperlitch/jsbn/blob/master/LICENSE because the original
Stanford license URL was unavailable. Both license texts are included in
the offline page's embedded worker source. No network is used at runtime.

The gate code quantizes to 0.01 mm and approximates circular boundaries
with at most 0.12 mm chord sagitta. These are preview/design tolerances,
not a fabrication or kerf specification.
