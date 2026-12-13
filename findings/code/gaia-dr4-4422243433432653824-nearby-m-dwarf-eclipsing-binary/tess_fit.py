"""Fit V-shaped eclipses (depth, centre, half-width) to the TESS S51 light curve folded at P = 1.3843979 d, separately
for primary and secondary, with bootstrap errors (500 resamples). Usage: python tess_fit.py"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares
_p = __import__("pathlib"); d = pd.read_csv(next(f for f in [_p.Path(__file__).with_name("tess_s51_lc.csv"), _p.Path("data/tess_s51_lc.csv")] if f.exists())); P, T0 = 1.3843979, 2459340.8328
ph = ((d.bjd - T0) / P + .25) % 1 - .25; f = d.flux.values; ph = ph.values
def fit(ph, f, c0):
    w = np.abs(ph - c0) < .06
    def res(p): D, c, hw, b = p; return f[w] - (b - D * np.clip(1 - np.abs(ph[w] - c) / hw, 0, None))
    return least_squares(res, [.3, c0, .012, 1], bounds=([0, c0 - .01, .003, .9], [1, c0 + .01, .05, 1.1])).x
rng = np.random.default_rng(4); out = {}
for name, c0 in (("primary", 0.0), ("secondary", 0.4985)):
    x = fit(ph, f, c0); bs = []
    for _ in range(500):
        i = rng.integers(0, len(f), len(f)); bs.append(fit(ph[i], f[i], c0))
    bs = np.array(bs); out[name] = (x, bs)
    print(f"{name}: depth {x[0]:.3f} ± {bs[:,0].std():.3f}, centre phase {x[1]:.4f} ± {bs[:,1].std():.4f}, half-width {x[2]*P*1440:.1f} ± {bs[:,2].std()*P*1440:.1f} min")
dp, ds = out["primary"], out["secondary"]; diff = dp[1][:, 0] - ds[1][:, 0]
print(f"depth difference {dp[0][0]-ds[0][0]:.3f} ± {diff.std():.3f} ({(dp[0][0]-ds[0][0])/diff.std():.1f} sigma); fraction of bootstraps with secondary >= primary: {np.mean(diff <= 0):.3f}")
sep = ds[1][:, 1] - dp[1][:, 1]; print(f"secondary - primary phase {ds[0][1]-dp[0][1]:.4f} ± {sep.std():.4f} (ZTF: 0.4985 ± 0.0003)")
