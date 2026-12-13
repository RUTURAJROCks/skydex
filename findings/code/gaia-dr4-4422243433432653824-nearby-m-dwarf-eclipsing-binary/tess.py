"""TESS Sector 51 FFI check (TESScut 11x11). Fixed before looking at the light curve: 3x3 aperture on the target pixel,
per-frame background = median of the 40 faintest pixels in the cutout, quality == 0 only, 1-day running-median
detrend. Tests at the ZTF ephemeris (P = 1.3843979 d, T0 = HJD 2459340.8328, HJD ~ BJD to ~1 min here):
(1) mean flux drop in +-15 min windows at phase 0 and 0.5; (2) control: the same drop at 200 random phases;
(3) primary/secondary depth ratio; (4) blind BLS on TESS alone. Usage: python tess.py <cutout.fits>"""
import sys, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import BoxLeastSquares
h = fits.open(sys.argv[1]); d = h[1].data; w = WCS(h[2].header)
q = d["QUALITY"] == 0; t = d["TIME"][q] + 2457000.0; F = d["FLUX"][q]
x, y = w.all_world2pix([[231.19722, 3.98379]], 0)[0]; ix, iy = int(round(x)), int(round(y)); print("target pixel (col,row):", ix, iy, "frames:", len(t), "span", round(t.max() - t.min(), 2), "d")
flat = F.reshape(len(t), -1); bkg = np.nanmedian(np.sort(flat, axis=1)[:, :40], axis=1)
ap = F[:, iy - 1:iy + 2, ix - 1:ix + 2].sum(axis=(1, 2)) - 9 * bkg
good = np.isfinite(ap); t, ap = t[good], ap[good]
med = pd.Series(ap).rolling(int(1 / np.median(np.diff(t))), center=True, min_periods=10).median().values
f = ap / med
P, T0 = 1.3843979, 2459340.8328
ph = ((t - T0) / P) % 1
win = 15 / 60 / 24 / P
def drop(c):
    dd = np.abs(((ph - c + .5) % 1) - .5) < win; return 1 - np.mean(f[dd]), dd.sum()
out = (np.abs(((ph + .5) % 1) - .5) > 3 * win) & (np.abs(ph - .5) > 3 * win); s_out = np.std(f[out])
d1, n1 = drop(0.0); d2, n2 = drop(0.4985)
rng = np.random.default_rng(3); ctrl = []
for c in rng.uniform(0, 1, 400):
    if min(abs(((c + .5) % 1) - .5), abs(c - .4985)) < 3 * win: continue
    ctrl.append(drop(c)[0])
ctrl = np.array(ctrl)
print(f"out-of-eclipse scatter per frame {s_out:.4f}; primary drop {d1:.4f} ({n1} frames), secondary drop {d2:.4f} ({n2} frames)")
print(f"control: {len(ctrl)} random phases, drop mean {ctrl.mean():.4f}, sd {ctrl.std():.4f}, max {ctrl.max():.4f}; primary at {(d1-ctrl.mean())/ctrl.std():.1f} sd, secondary at {(d2-ctrl.mean())/ctrl.std():.1f} sd")
print(f"secondary/primary depth ratio TESS {d2/d1:.2f} (ZTF r flux ratio 0.315/0.425 = 0.74)")
# eclipse-by-eclipse: count predicted eclipses covered
n0 = np.ceil((t.min() - T0) / P); n1_ = np.floor((t.max() - T0) / P); print("predicted in sector span: primaries", int(n1_ - n0 + 1), "secondaries", int(n1_ - n0 + 1))
cyc = (t - T0) / P  # eclipses actually observed: data within +-15 min of the prediction (corrected 2026-12-13; the first version counted the span and ignored data gaps)
for nm, off in (("primary", 0.0), ("secondary", 0.4985)):
    k = np.round(cyc - off); near = np.abs((cyc - off - k) * P * 1440) < 15
    print(f"{nm} eclipses with data:", len(set(k[near].astype(int))))
# blind BLS on TESS alone
fr = np.arange(1 / 5, 1 / 0.2, 2e-4); bls = BoxLeastSquares(t, f).power(1 / fr, 0.03)
o = np.argsort(bls.power)[::-1]; seen = []
for i in o:
    p = 1 / fr[i]
    if all(abs(p / s - 1) > 0.01 for s in seen): seen.append(p)
    if len(seen) == 5: break
print("TESS-only BLS top periods (d):", [round(p, 5) for p in seen])
pd.DataFrame(dict(bjd=t, flux=f)).to_csv("tess_s51_lc.csv" if not __import__("pathlib").Path("data").is_dir() else "data/tess_s51_lc.csv", index=False)
