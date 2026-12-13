"""Skeptic: is the ~0.06" in-eclipse Dec centroid shift explained by airmass (DCR)? Regress out-of-eclipse dDec on airmass and
hour-angle proxy, predict for in-eclipse epochs. Usage: python skeptic/centroid_dcr.py"""
import numpy as np, pandas as pd
d = pd.read_csv("data/ztf_4422243433432653824.csv"); d = d[(d.catflags == 0) & (d.filtercode == "zr") & (d.field == 480)].copy()
d["dm"] = d.mag - d.mag.median(); t = d.hjd - 2400000.5; P = 1.384398; T0 = 2459340.83289 - 2400000.5
ph = ((t - T0) / P + .25) % 1 - .25; ine = ((ph.abs() < .006) | ((ph - .4984).abs() < .006)) & (d.dm > .15); out = (ph.abs() > .03) & ((ph - .5).abs() > .03)
dde = (d.dec - 3.98379) * 3600; dra = (d.ra - 231.1972) * np.cos(np.radians(3.98379)) * 3600
X = np.c_[np.ones(len(d)), d.airmass, d.airmass ** 2, (t - 59000) / 1000]   # airmass + slow drift (proper motion 33 mas/yr)
for lbl, v in (("dDec", dde), ("dRA", dra)):
    c, *_ = np.linalg.lstsq(X[out.values], v[out].values, rcond=None); res = v - X @ c
    print(f"{lbl}: in-eclipse residual mean {res[ine].mean():+.3f} ± {res[out].std()/np.sqrt(ine.sum()):.3f}\" (N {ine.sum()}), raw in-out {v[ine].mean()-v[out].mean():+.3f}\"; out rms {res[out].std():.3f}\"")
