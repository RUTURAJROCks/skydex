"""Period and odd/even test for Gaia DR4 4422243433432653824 from ZTF (catflags==0). Usage: python period.py"""
import numpy as np, pandas as pd
d = pd.read_csv(next(f for f in [__import__("pathlib").Path(__file__).with_name("ztf_4422243433432653824.csv"), __import__("pathlib").Path("data/ztf_4422243433432653824.csv")] if f.exists()))
d["hmjd"] = d.hjd - 2400000.5   # heliocentric times (HJD - 2400000.5); ZTF mjd is at Earth
d = d[d.catflags == 0]
r = d[d.filtercode == "zr"]; t, m = r.hmjd.values, r.mag.values; med = np.median(m); dip = m > med + 0.1
t0 = t[dip][np.argmax(m[dip])]
def refine(P0, span):
    best = None
    for P in np.linspace(P0 - span, P0 + span, 20001):
        s = np.std(((t[dip] - t0) / P + .5) % 1 - .5)
        if best is None or s < best[1]: best = (P, s)
    return best
P, s = refine(0.6922, 0.0008); print(f"P = {P:.7f} d (dip phase sd {s:.4f})")
# odd/even at P: cycle number parity
cyc = np.round((t - t0) / P).astype(int); ph = (t - t0) / P - cyc
ine = np.abs(ph) < 0.015
for par in (0, 1):
    sel = ine & (cyc % 2 == par)
    print(f"cycle parity {par}: {sel.sum()} in-eclipse points, median depth {np.median(m[sel]-med):.3f}, mean {np.mean(m[sel]-med):.3f} ± {np.std(m[sel]-med)/np.sqrt(max(sel.sum(),1)):.3f}")
# depth vs phase profile (bins)
b = np.linspace(-0.05, 0.05, 11); idx = np.digitize(ph, b)
print("profile:", [(round((b[i-1]+b[i])/2, 3), int((idx==i).sum()), round(float(np.median(m[idx==i]-med)), 3)) for i in range(1, len(b)) if (idx==i).sum()])
print("secondary (|ph-0.5|<0.02 folded at P):", round(float(np.median(m[np.abs(np.abs(ph)-0.5)<0.02]-med)),3), "n", int((np.abs(np.abs(ph)-0.5)<0.02).sum()))
print("out-of-eclipse sd", round(float(np.std(m[np.abs(ph)>0.06]-med)),3), "N", len(t), "span", round(t.max()-t.min()), "d")
