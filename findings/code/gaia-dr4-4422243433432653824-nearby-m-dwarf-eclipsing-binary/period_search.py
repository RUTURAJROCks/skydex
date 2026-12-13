"""Skeptic: independent period search. Per-oid zero-point normalisation, BLS (astropy) 0.2-10 d, PDM-like binned dispersion,
list of top peaks and aliases of 0.6922 d. Usage: python skeptic/period_search.py"""
import numpy as np, pandas as pd
from astropy.timeseries import BoxLeastSquares
d = pd.read_csv("data/ztf_4422243433432653824.csv"); d = d[d.catflags == 0].copy()
# per-oid offsets (median of out-of-dip points)
for o, g in d.groupby("oid"):
    print(f"oid {o} {g.filtercode.iloc[0]} field {g.field.iloc[0]} ccd {g.ccdid.iloc[0]} q {g.qid.iloc[0]}: N {len(g)}, median {g.mag.median():.3f}, MAD {np.median(abs(g.mag-g.mag.median()))*1.48:.3f}, MJD {g.mjd.min():.0f}-{g.mjd.max():.0f}")
d["dm"] = d.mag - d.groupby("oid").mag.transform("median")
r = d[d.filtercode == "zr"]; t, y, e = r.mjd.values, r.dm.values, np.hypot(r.magerr.values, .02)
print("r points with dm>0.1:", (y > .1).sum(), "  >0.2:", (y > .2).sum())
bls = BoxLeastSquares(t, y, e)
P = np.exp(np.linspace(np.log(0.2), np.log(10), 400000))
res = bls.power(P, 0.035, objective="snr")
pw = np.array(res.power); order = np.argsort(pw)[::-1]; peaks = []
for i in order:
    if all(abs(P[i] - p) / p > 2e-3 for p, _ in peaks): peaks.append((P[i], pw[i]))
    if len(peaks) == 12: break
print("BLS top peaks (P, SNR):"); [print(f"  {p:.6f}  {s:.1f}  P/0.6921976={p/0.6921976:.4f}") for p, s in peaks]
# binned-dispersion (PDM) theta at candidate periods and aliases
def theta(P, nb=100):
    ph = (t / P) % 1; idx = (ph * nb).astype(int); s = 0; n = 0
    for k in range(nb):
        v = y[idx == k]
        if len(v) > 1: s += v.var() * (len(v) - 1); n += len(v) - 1
    return s / n / y.var()
P1 = 0.6921976; sid = 1 / (1 / P1 - 1 / 0.99727); sid2 = 1 / (1 / P1 + 1 / 0.99727)
cands = {"P1": P1, "2P1": 2 * P1, "3P1": 3 * P1, "4P1": 4 * P1, "P1/2": P1 / 2, "sid-alias-": abs(sid), "sid-alias+": sid2, "2*sid-": 2*abs(sid), "2*sid+": 2*sid2}
for k, p in cands.items():
    # refine locally
    grid = np.linspace(p * (1 - 2e-5), p * (1 + 2e-5), 401); th = [theta(g) for g in grid]; j = int(np.argmin(th))
    print(f"PDM {k:11s} P={grid[j]:.7f} theta={th[j]:.3f}")
