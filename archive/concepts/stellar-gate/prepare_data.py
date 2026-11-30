"""Rebuild a reproducible nearby-system projection study. Requires numpy."""
import hashlib
import html
import json
import math
from pathlib import Path
import re
import numpy as np

ROOT = Path(__file__).resolve().parent


def prepare(source):
    raw = Path(source).read_bytes()
    # The historical PRE contains literal '< 2"' separations; strip actual
    # HTML tags only so those values cannot swallow following table rows.
    text = html.unescape(re.sub(r"</?[A-Za-z][^>]*>", "", raw.decode()))
    stars = []
    for line in text.splitlines():
        rank = re.match(r"^\s*(\d+)\.\s+", line)
        if not rank or int(rank[1]) > 100:
            continue
        coord = re.search(r"(\d{2}) (\d{2}) (\d{2}\.\d) ([+-])(\d{2}) (\d{2}) (\d{2})", line)
        assert coord, line
        h, m, s, sign, d, dm, ds = coord.groups()
        ra = (int(h) + int(m)/60 + float(s)/3600) * 15
        dec = (int(d) + int(dm)/60 + int(ds)/3600) * (-1 if sign == "-" else 1)
        # Two proper-motion fields precede parallax. Explicitly capture parallax.
        par = re.search(r"\d+\.\d+\s+\d+\.\d+\s+\S?\s*(0\.\d{5})\s+0\.\d{5}", line[coord.end():])
        assert par, line
        name = re.sub(r"\s+", " ", line[5:19].strip())
        # Fixed-column common-name field in this published PRE table.
        common = line[152:].strip()
        if not common or "et al." in common:
            common = name.split("  ")[0]
        else:
            common = common.strip()
        r, d = math.radians(ra), math.radians(dec)
        stars.append(dict(rank=int(rank[1]), name=common, designation=name,
                          ra_deg=round(ra, 7), dec_deg=round(dec, 7),
                          distance_ly=round(3.261563777/float(par[1]), 5),
                          v=[math.cos(d)*math.cos(r), math.cos(d)*math.sin(r), math.sin(d)]))
    assert [s['rank'] for s in stars] == list(range(1, 101))
    v = np.array([s['v'] for s in stars])
    # For general-position vectors a maximum-count open hemisphere can be found
    # adjacent to a great-circle intersection of two point boundary constraints.
    # Perturb all four ways to cover the cells on each side of each intersection.
    candidates = []
    for i in range(len(v)):
        for j in range(i+1, len(v)):
            cross = np.cross(v[i], v[j])
            norm = np.linalg.norm(cross)
            if norm < 1e-10:
                continue
            cross /= norm
            for side in (-1, 1):
                for ai, bj in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    n = side*cross + 1e-6*(ai*v[i]+bj*v[j])
                    candidates.append(n/np.linalg.norm(n))
    ns = np.array(candidates)
    counts = np.sum(ns @ v.T > 0, axis=1)
    best_count = int(counts.max())
    # Among tied count solutions, prefer a robust margin away from the seam.
    tied = ns[counts == best_count]
    margins = np.sort(np.abs(tied @ v.T), axis=1)
    inward = tied[np.argmax(margins[:, 2])]  # first two sit on candidate boundaries
    # Move to the center of the best spherical cell, preserving membership.
    membership = v @ inward > 0
    signed = v * np.where(membership, 1., -1.)[:, None]
    for step in (0.04, 0.01, 0.002, 0.0005):
        for _ in range(600):
            dots = signed @ inward
            gradient = signed[int(np.argmin(dots))]
            n = inward + step*gradient
            n /= np.linalg.norm(n)
            if np.min(signed @ n) > dots.min():
                inward = n
            else:
                break
    ref = np.array([0., 0., 1.])
    up0 = np.cross(inward, ref)
    up0 /= np.linalg.norm(up0)
    up1 = np.cross(inward, up0)
    # Optimize roll for distinguishable beams across the rectangular gate.
    best = None
    for roll in np.linspace(0, 2*math.pi, 1440, endpoint=False):
        up = math.cos(roll)*up0 + math.sin(roll)*up1
        angles = np.arctan2(v @ up, v @ inward)[membership]
        angles.sort()
        # Approximate number of distinct visible strips at r=600 mm with 8 mm web.
        bins = len(np.unique(np.round(angles/0.015)))
        largest_gap = float(np.max(np.diff(np.r_[-math.pi/2, angles, math.pi/2])))
        score = bins - 6*largest_gap
        if best is None or score > best[0]:
            best = (score, up, float(roll))
    _, up, roll = best
    for star in stars:
        vv = np.array(star['v'])
        star['angle_rad'] = round(math.atan2(float(vv @ up), float(vv @ inward)), 10)
        star['visible'] = bool(vv @ inward > 0)
        star['v'] = [round(x, 10) for x in star['v']]
    result = dict(
        source_url='https://www.astro.gsu.edu/RECONS/TOP100.posted.htm',
        source_snapshot='2012-01-01', coordinate_epoch='J2000.0',
        source_sha256=hashlib.sha256(raw).hexdigest(), retrieved='2026-11-04',
        sample='One numbered representative per system; includes brown-dwarf systems; Sun excluded.',
        hemisphere_count=int(np.sum(v @ inward > 0)),
        candidate_max_count=best_count, candidates_searched=len(candidates),
        inward_axis_equatorial=inward.tolist(), up_axis_equatorial=up.tolist(),
        minimum_seam_margin_deg=math.degrees(math.asin(float(np.min(np.abs(v @ inward))))),
        roll_deg=math.degrees(roll), systems=stars)
    (ROOT/'data').mkdir(exist_ok=True)
    (ROOT/'data/nearby-systems.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ('hemisphere_count','candidate_max_count','candidates_searched','minimum_seam_margin_deg')}))


if __name__ == '__main__':
    import sys
    prepare(sys.argv[1])
