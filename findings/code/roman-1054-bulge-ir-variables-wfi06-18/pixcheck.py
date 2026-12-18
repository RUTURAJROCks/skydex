"""Pixel check for group-cut candidates: aperture photometry straight from L2 *_cal.asdf images at each candidate's
brightest and faintest exposure (radius 2 and 3 px, sky = median of a 6-10 px annulus), compared with the catalog PSF-flux
ratio of the same two exposures. Each ~207 MB image is downloaded, measured, stamped (25x25 px) and deleted.
Pass rule (as for WFI01): the pixel brightening (ratio - 1) is at least half the catalog's at both radii.
Usage: python -m roman_agent.pixcheck 1054 02 [03 ...] -> data/pixcheck_1054_wfiNN.csv, data/stamps_1054_wfiNN/
"""
from __future__ import annotations

import concurrent.futures as cf
import sys
import warnings

import asdf
import numpy as np
import pandas as pd

from . import data

warnings.filterwarnings("ignore")
OUT = data.ROOT / "data"
HALF = 12


def aper(img, x, y, r):
    yy, xx = np.mgrid[:img.shape[0], :img.shape[1]]
    x0, y0 = int(round(x)), int(round(y))
    sl = (slice(max(y0 - 12, 0), y0 + 13), slice(max(x0 - 12, 0), x0 + 13))
    sub = img[sl]; yy, xx = np.mgrid[sl[0], sl[1]]
    d = np.hypot(xx - x, yy - y)
    sky = np.nanmedian(sub[(d >= 6) & (d <= 10)])
    return float(np.nansum(sub[d <= r] - sky))


def run(program, det, tag="_sat"):
    lc = pd.read_parquet(OUT / f"lightcurves_{program}_wfi{det}{tag}.parquet")
    gc = pd.read_parquet(OUT / f"group_control_{program}_wfi{det}{tag}.parquet")
    cands = gc[gc.pass_group_cut].star.tolist()
    sd = OUT / f"stamps_{program}_wfi{det}"; sd.mkdir(exist_ok=True)
    need, cat = {}, {}
    for s in cands:
        g = lc[lc.star == s]
        hi, lo = g.loc[g.mag_cal.idxmin()], g.loc[g.mag_cal.idxmax()]
        cat[s] = float(hi.psf_flux / lo.psf_flux)
        for lab, row in (("max", hi), ("min", lo)):
            need.setdefault(row.exposure, []).append((s, lab, row.x_psf, row.y_psf))
    print(f"WFI{det}: {len(cands)} candidates, {len(need)} images", flush=True)
    meas = {}

    def one(item):
        exposure, stamps = item
        path = data.fetch(f"roman/public/{program}/L2/{exposure}_cal.asdf")
        try:
            with asdf.open(path, lazy_load=True, memmap=False) as af:
                img = np.asarray(af.tree["roman"]["data"], dtype=np.float32)
            outl = []
            for s, lab, x, y in stamps:
                xi, yi = int(round(x)), int(round(y))
                np.save(sd / f"{s}_{lab}.npy", img[max(yi - HALF, 0):yi + HALF + 1, max(xi - HALF, 0):xi + HALF + 1])
                outl.append((s, lab, aper(img, x, y, 2), aper(img, x, y, 3)))
            return outl
        finally:
            path.unlink(missing_ok=True)

    with cf.ThreadPoolExecutor(3) as ex:
        for i, res in enumerate(ex.map(one, need.items()), 1):
            for s, lab, f2, f3 in res:
                meas[(s, lab)] = (f2, f3)
            if i % 5 == 0:
                print(f"  {i}/{len(need)}", flush=True)
    rows = []
    for s in cands:
        (a2, a3), (b2, b3) = meas[(s, "max")], meas[(s, "min")]
        p2, p3, c = a2 / b2, a3 / b3, cat[s]
        ok = (p2 - 1) >= 0.5 * (c - 1) and (p3 - 1) >= 0.5 * (c - 1)
        rows.append(dict(star=s, catalog_ratio=c, pixel_ratio_r2=p2, pixel_ratio_r3=p3, pixel_pass=bool(ok)))
    R = pd.DataFrame(rows); R.to_csv(OUT / f"pixcheck_{program}_wfi{det}.csv", index=False)
    print(f"WFI{det}: pixel pass {int(R.pixel_pass.sum())}/{len(R)}; fails {R[~R.pixel_pass].star.tolist()}", flush=True)
    return R


def aligned_sheet(program, det, stars, tag="_sat", out_png=None):
    """Side-by-side bright/faint stamps shifted to each exposure's own sub-pixel position, each scaled to its own sky,
    plus their difference after matching the field-star flux scale. Writes data/stamps_<p>_wfi<det>/aligned_sheet.png."""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from scipy.ndimage import shift
    lc = pd.read_parquet(OUT / f"lightcurves_{program}_wfi{det}{tag}.parquet")
    sd = OUT / f"stamps_{program}_wfi{det}"
    fig, axs = plt.subplots(len(stars), 3, figsize=(5, 1.7 * len(stars)))
    for row, s in zip(np.atleast_2d(axs), stars):
        g = lc[lc.star == s]; hi, lo = g.loc[g.mag_cal.idxmin()], g.loc[g.mag_cal.idxmax()]
        ims = []
        for lab, r in (("max", hi), ("min", lo)):
            a = np.load(sd / f"{s}_{lab}.npy").astype(float)
            a = a - np.nanmedian(a)
            ims.append(shift(np.nan_to_num(a), (round(r.y_psf) - r.y_psf, round(r.x_psf) - r.x_psf), order=1))
        h, w = min(ims[0].shape[0], ims[1].shape[0]), min(ims[0].shape[1], ims[1].shape[1]); a, b = ims[0][:h, :w], ims[1][:h, :w]
        k = 10 ** (-0.4 * (hi.dm - lo.dm)) if "dm" in g else 1.0   # exposure zero-point difference from the ensemble
        hi_v = np.percentile(np.r_[a.ravel(), b.ravel()], 99.5)
        for ax, im, t in ((row[0], a, f"{s} bright"), (row[1], b, "faint"), (row[2], a - k * b, "bright - faint (aligned)")):
            ax.imshow(im, origin="lower", cmap="gray", vmin=-0.05 * hi_v if t != "bright - faint (aligned)" else None,
                      vmax=hi_v if t != "bright - faint (aligned)" else None)
            ax.set_title(t, fontsize=6); ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout(); p = out_png or sd / "aligned_sheet.png"; plt.savefig(p, dpi=70); plt.close(); return p


def zoom_sheet(program, det, stars, tag="_sat"):
    """Bright and faint stamps (asinh stretch) with the catalog position marked; for visual inspection.
    Writes data/stamps_<p>_wfi<det>/zoom_sheet.png"""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    lc = pd.read_parquet(OUT / f"lightcurves_{program}_wfi{det}{tag}.parquet"); sd = OUT / f"stamps_{program}_wfi{det}"
    n = len(stars); cols = 4; rws = int(np.ceil(n / 2))
    fig, axs = plt.subplots(rws, cols, figsize=(7, 1.9 * rws)); axs = np.atleast_2d(axs)
    for k, s in enumerate(stars):
        g = lc[lc.star == s]; hi, lo = g.loc[g.mag_cal.idxmin()], g.loc[g.mag_cal.idxmax()]
        for j, (lab, r) in enumerate((("max", hi), ("min", lo))):
            ax = axs[k // 2, (k % 2) * 2 + j]
            a = np.load(sd / f"{s}_{lab}.npy").astype(float); a -= np.nanmedian(a)
            ax.imshow(np.arcsinh(a / np.nanstd(a)), origin="lower", cmap="gray")
            ax.plot(min(r.x_psf, HALF) + (r.x_psf - round(r.x_psf)) if r.x_psf >= HALF else r.x_psf, HALF + (r.y_psf - round(r.y_psf)) if r.y_psf >= HALF else r.y_psf, "r+", ms=9, mew=0.8)
            ax.set_title(f"{s} {'bright' if lab == 'max' else 'faint'} {r.psf_flux:.0f}", fontsize=5); ax.set_xticks([]); ax.set_yticks([])
    for ax in axs.ravel()[2 * n:]:
        ax.axis("off")
    plt.tight_layout(); p = sd / "zoom_sheet.png"; plt.savefig(p, dpi=80); plt.close(); return p

if __name__ == "__main__":
    for d in sys.argv[2:]:
        run(sys.argv[1], d)
