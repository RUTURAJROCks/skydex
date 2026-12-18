"""Vetting for group-cut candidates on any detector (same tests the WFI01 candidates passed, packaged).

For every star with pass_group_cut on PROGRAM/DET (sat tier):
  amp_5_95        5-95% range of mag_cal
  n_sat           exposures with the saturation flag (the light curve keeps them in the sat tier)
  dither_r, dither_rep   after a cubic-in-time detrend, correlation between the two observing blocks' visit-group mean
                  residuals (each group is one dither position) and the largest same-sign repeating residual; flagged
                  when the repeat > 0.02 mag and r > 0.5 (catches all three WFI01 stars the first review flagged;
                  the field's 95th-percentile r is also reported)
  local_med_range 5-95% range of the median of the (median-centred) light curves of stars within 20" and 1 mag
  nb_corr_max     max |Pearson r| with any neighbour within 3" that has >= 30 points; nb_var: that neighbour's eta
  nb_bright_var   a neighbour within 1.5", brighter than the star, with eta < 1.0 and |r| > 0.6 (possible leak)
  r_x, r_y, r_fwhm, r_bkg, r_gof   correlation of the detrended light curve with those per-exposure values
  is_extended     catalog flag in the reference exposure
Flags (any -> 'review'): dither (above), nb_bright_var, max(|r_x|,|r_y|,|r_bkg|) > 0.7, local_med_range > 0.05,
n_sat >= 18 with amp < 0.15. Everything else 'ok'. Nothing is dropped automatically.
Usage: python -m roman_agent.vet 1054 02 [03 ...] -> data/vet_1054_wfiNN.csv
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

from . import data

OUT = data.ROOT / "data"


def _detrend(t, y):
    x = (t - t.mean()) / max(t.std(), 1e-9)
    return y - np.polyval(np.polyfit(x, y, 3), x)


def dither_repeat(G, res):
    """Each visit group sits at one dither position and the 5-position pattern repeats in the second observing block,
    so a pixel-position systematic repeats between group k and group k+5. Returns (r between the two blocks' 5 group-mean
    residuals, largest residual that repeats with the same sign in both blocks)."""
    m = np.array([res[G == k].mean() if (G == k).any() else np.nan for k in range(10)])
    ok = np.isfinite(m[:5]) & np.isfinite(m[5:])      # dither pairs seen in both blocks; need >= 4 of 5
    if ok.sum() < 4:
        return np.nan, np.nan
    a, b = m[:5][ok], m[5:][ok]
    same = np.sign(a) == np.sign(b)
    return float(np.corrcoef(a, b)[0, 1]), float(np.max(np.where(same, np.minimum(abs(a), abs(b)), 0)))


def _groups(lc):
    """visit group (0-9) of every exposure, from the global schedule (a gap > 10 min starts a new group)"""
    e = lc.groupby("exposure").t.min().sort_values()
    return pd.Series(np.r_[0, np.cumsum(np.diff(e.values) > 10 / 60)], index=e.index)


def field_dither_r95(lc, n=3000, seed=0):
    gm = _groups(lc)
    rng = np.random.default_rng(seed); rs = []
    for s in rng.choice(lc.star.unique(), n, replace=False):
        g = lc[lc.star == s].sort_values("t")
        if len(g) >= 30:
            rs.append(dither_repeat(gm.reindex(g.exposure).values, _detrend(g.t.values, g.mag_cal.values))[0])
    return float(np.nanpercentile(rs, 95))


def vet(program: str, det: str, tag: str = "_sat") -> pd.DataFrame:
    lc = pd.read_parquet(OUT / f"lightcurves_{program}_wfi{det}{tag}.parquet")
    vs = pd.read_parquet(OUT / f"varstats_{program}_wfi{det}{tag}.parquet").set_index("star")
    gc = pd.read_parquet(OUT / f"group_control_{program}_wfi{det}{tag}.parquet")
    cands = gc[gc.pass_group_cut].star.tolist()
    lc["t"] = (lc.start - lc.start.min()).dt.total_seconds() / 3600
    piv = lc.pivot_table(index="exposure", columns="star", values="mag_cal")
    exps = lc.groupby("exposure").t.first().reindex(piv.index)
    ra0, de0 = vs.ra.median(), vs.dec.median()
    xy = np.c_[(vs.ra - ra0) * np.cos(np.radians(de0)) * 3600, (vs.dec - de0) * 3600]
    tree = cKDTree(xy); idx = {s: i for i, s in enumerate(vs.index)}
    r95 = field_dither_r95(lc); gmap = _groups(lc)
    rows = []
    for s in cands:
        g = lc[lc.star == s].sort_values("t")
        t, y = g.t.values, g.mag_cal.values
        res = _detrend(t, y)
        dither_r, dither_rep = dither_repeat(gmap.reindex(g.exposure).values, res)
        i = idx[s]; m = vs.mag.iloc[i]
        near = [vs.index[j] for j in tree.query_ball_point(xy[i], 20) if j != i and abs(vs.mag.iloc[j] - m) < 1]
        med = (piv[near] - piv[near].median()).median(axis=1).dropna() if near else pd.Series(dtype=float)  # centre each neighbour first
        lmr = float(np.subtract(*np.percentile(med, [95, 5]))) if len(med) > 10 else np.nan
        close = [j for j in tree.query_ball_point(xy[i], 3) if j != i]
        best = (0.0, np.nan, False)
        for j in close:
            n = vs.index[j]; a = piv[[s, n]].dropna()
            if len(a) < 30:
                continue
            r = float(np.corrcoef(a[s], a[n])[0, 1]); dist = float(np.hypot(*(xy[j] - xy[i])))
            leak = dist < 1.5 and vs.mag.iloc[j] < m and vs.eta.iloc[j] < 1.0 and abs(r) > 0.6
            if abs(r) > abs(best[0]) or leak:
                best = (r, float(vs.eta.iloc[j]), leak or best[2])
        cor = {}
        for k, col in (("r_x", "x_psf"), ("r_y", "y_psf"), ("r_fwhm", "fwhm"), ("r_bkg", "aper_bkg_flux"), ("r_gof", "psf_gof")):
            v = g[col].values.astype(float)
            cor[k] = float(np.corrcoef(res, _detrend(t, v) if k in ("r_x", "r_y") else v)[0, 1]) if np.nanstd(v) > 0 else np.nan
        amp = float(np.subtract(*np.percentile(y, [95, 5])))
        row = dict(star=s, ra=vs.ra.iloc[i], dec=vs.dec.iloc[i], mag=m, eta=vs.eta.iloc[i], n=len(g), amp_5_95=amp,
                   n_sat=int(g.sat.sum()), dither_r=dither_r, dither_r_field95=r95, dither_rep=dither_rep, local_med_range=lmr, nb_corr_max=best[0], nb_eta=best[1],
                   nb_bright_var=best[2], is_extended=bool(g.is_extended.iloc[0]), **cor)
        flags = []
        if dither_rep > 0.02 and dither_r > 0.5: flags.append("dither")
        if best[2]: flags.append("neighbour-leak")
        if max(abs(cor["r_x"]), abs(cor["r_y"]), abs(cor["r_bkg"])) > 0.7: flags.append("xy/bkg-corr")
        if lmr > 0.05: flags.append("local-systematic")
        if row["n_sat"] >= 18 and amp < 0.15: flags.append("saturated-low-amp")
        row["flags"] = ";".join(flags); row["verdict"] = "review" if flags else "ok"
        rows.append(row)
    R = pd.DataFrame(rows)
    R.to_csv(OUT / f"vet_{program}_wfi{det}.csv", index=False)
    return R


if __name__ == "__main__":
    for d in sys.argv[2:]:
        R = vet(sys.argv[1], d)
        print(f"WFI{d}: {len(R)} candidates, ok {int((R.verdict == 'ok').sum())}, review {int((R.verdict == 'review').sum())}; "
              f"flags: {R['flags'][R['flags'] != ''].str.split(';').explode().value_counts().to_dict()}", flush=True)
