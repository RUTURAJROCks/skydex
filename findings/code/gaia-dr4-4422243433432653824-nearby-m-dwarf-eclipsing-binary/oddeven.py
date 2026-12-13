"""Fit one eclipse shape (symmetric trapezoid in phase: depth D, total half-width w, flat half-width f) to the ZTF r data at
P = 0.6921976 d, separately for even and odd cycles with shared shape and centre, and jointly; compare depths.
Also: bootstrap the depth difference, and run the same fit with random cycle-parity labels as a control.
Usage: python oddeven.py"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares
d = pd.read_csv(next(f for f in [__import__("pathlib").Path(__file__).with_name("ztf_4422243433432653824.csv"), __import__("pathlib").Path("data/ztf_4422243433432653824.csv")] if f.exists()))
d["hmjd"] = d.hjd - 2400000.5   # heliocentric times (HJD - 2400000.5); ZTF mjd is at Earth
d = d[d.catflags == 0]
P = 0.69219895   # half of 1.3843979 d (heliocentric fit in physics.py)
def prep(band):
    r = d[d.filtercode == band]; t, m, e = r.hmjd.values, r.mag.values, np.hypot(r.magerr.values, 0.02)
    return t, m, e
t, m, e = prep("zr"); med = np.median(m); dip = m > med + .1; t0 = t[dip][np.argmax(m[dip])]
def model(ph, D, c, w, f, base):
    x = np.abs(ph - c); y = np.where(x < f, D, np.where(x < w, D * (w - x) / max(w - f, 1e-6), 0.)); return base + y
def fit(t, m, e, parity_labels=None, t0=t0):
    cyc = np.round((t - t0) / P).astype(int); ph = (t - t0) / P - cyc
    par = cyc % 2 if parity_labels is None else parity_labels
    def res(p):
        D0, D1, c, w, f, base = p
        mm = np.where(par == 0, model(ph, D0, c, w, f, base), model(ph, D1, c, w, f, base)); return (m - mm) / e
    p0 = [.3, .3, 0., .025, .005, np.median(m)]
    s = least_squares(res, p0, bounds=([0, 0, -.01, .005, 0, p0[5] - .2], [2, 2, .01, .08, .03, p0[5] + .2]))
    J = s.jac; cov = np.linalg.pinv(J.T @ J) * max(1, np.sum(s.fun ** 2) / (len(m) - 6))
    return s.x, np.sqrt(np.diag(cov)), np.sum(s.fun ** 2), len(m) - 6
x, se, chi, dof = fit(t, m, e)
print(f"r band: depth even {x[0]:.3f}±{se[0]:.3f}, odd {x[1]:.3f}±{se[1]:.3f}, diff {(x[0]-x[1])/np.hypot(se[0],se[1]):.1f} sigma; half-width {x[3]*P*24*60:.1f} min, flat half-width {x[4]*P*24*60:.1f} min; chi2/dof {chi/dof:.2f}")
rng = np.random.default_rng(1); cyc = np.round((t - t0) / P).astype(int)
null = []
for k in range(300):
    # control: shuffle parity labels among cycles (keeps the per-cycle grouping)
    u = np.unique(cyc); lab = dict(zip(u, rng.integers(0, 2, len(u))))
    xx, ss, _, _ = fit(t, m, e, np.array([lab[c] for c in cyc]))
    null.append(abs(xx[0] - xx[1]))
null = np.array(null); obs = abs(x[0] - x[1])
print(f"control: |depth diff| with random cycle parity >= observed {obs:.3f} in {np.mean(null>=obs):.3f} of 300")
for band in ("zg", "zi"):
    tb, mb, eb = prep(band)
    if len(tb) < 50: continue
    xb, sb, cb, db = fit(tb, mb, eb)
    print(f"{band}: N {len(tb)}, depth even {xb[0]:.3f}±{sb[0]:.3f}, odd {xb[1]:.3f}±{sb[1]:.3f}, half-width {xb[3]*P*1440:.1f} min")
