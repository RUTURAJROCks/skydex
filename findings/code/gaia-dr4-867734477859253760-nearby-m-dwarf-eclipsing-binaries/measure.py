"""Reproduces the measured numbers from the attached light curves (ZTF: t = HJD-2400000.5, dm = mag minus per-object
median; TESS: BJD, detrended flux, 3x3 pixels, not corrected for other stars' light). No network needed."""
import os, numpy as np, pandas as pd
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__))
# half-orbit or orbit spacing between eclipses P0 (d), epoch (ZTF-only fit), core half-width (min)
E = {867734477859253760: (2.8277653, 58850.38163, 12), 824595139142216192: (0.7530662, 59264.97866, 10),
     1156578862533833088: (1.7508861, 59699.23531, 10)}


def trap(t, P, t0, D, w, s):
    x = np.abs((t - t0 + P / 2) % P - P / 2)
    return D * np.clip((1 - x / w) / max(1 - s, .05), 0, 1)


def ztf_fit(s, nboot=60):
    P0, T, _ = E[s]; d = pd.read_csv(f"{H}/ztf_{s}.csv"); d = d[d.filtercode == "zr"]
    t, y, e = d.t.values, d.dm.values - d.dm.median(), np.hypot(d.e.values, .01)
    k = y > -5 * 1.4826 * np.median(np.abs(y)); t, y, e = t[k], y[k], e[k]

    def fit(i, x0):
        f = lambda q: np.arctan((y[i] - trap(t[i], P0 + q[0] * 1e-6, T + q[1] * 1e-3, *q[2:])) / e[i])
        return least_squares(f, x0, bounds=([-60, -30, .02, .004, 0], [60, 30, 1, .12, .9]), x_scale=[1, 1, .1, .02, .2]).x
    x = fit(np.arange(len(t)), [0, 0, np.percentile(y, 99.5), .03, .2])
    n = np.floor(t); U = np.unique(n); ix = {u: np.where(n == u)[0] for u in U}; rng = np.random.default_rng(5)
    b = np.array([fit(np.concatenate([ix[u] for u in rng.choice(U, len(U))]), x) for _ in range(nboot)])
    er = 1.4826 * np.median(np.abs(b - np.median(b, 0)), 0)
    print(f"  ZTF r (n={len(t)}): eclipse spacing {P0 + x[0]*1e-6:.7f} +- {er[0]*1e-6:.7f} d, T0 {T + x[1]*1e-3:.5f} +- {er[1]*1e-3:.5f}, "
          f"depth {x[2]:.3f} +- {er[2]:.3f} mag, half-width {x[3]*1440:.0f} +- {er[3]*1440:.0f} min")


def tess(s):
    P, T, c = E[s]; d = pd.read_csv(f"{H}/tess_{s}.csv"); t, f = d.bjd.values - 2400000.5, d.flux.values
    o = min(np.arange(-20, 21) / 1440, key=lambda o: np.mean(f[np.abs((t - T - o + P / 2) % P - P / 2) * 1440 < c]))
    n = np.round((t - T - o) / P); x = (t - T - o - n * P) * 1440; R = {0: [], 1: []}
    for k in np.unique(n):
        i = (n == k) & (np.abs(x) < c); q = (n == k) & (np.abs(x) > 60) & (np.abs(x) < 150)
        if i.sum() >= 1 and q.sum() >= 4: R[int(k) % 2].append(1 - f[i].mean() / np.median(f[q]))
    a, b = np.array(R[0]), np.array(R[1])
    print(f"  TESS sectors {sorted(set(d.sector))}: {len(a)}+{len(b)} eclipses, best offset {o*1440:+.0f} min; alternate depths {a.mean():.4f}, {b.mean():.4f}, "
          f"difference {a.mean()-b.mean():+.4f} +- {np.hypot(a.std(ddof=1)/len(a)**.5, b.std(ddof=1)/len(b)**.5):.4f}")
    ph = ((t - T - o) / P) % 1; w = c / 1440 / P; g = np.arange(.06, .94, w)
    v = np.array([1 - f[np.abs(ph - z) < w].mean() for z in g]); v0 = np.nanmedian(v); sd = 1.4826 * np.nanmedian(np.abs(v - v0))
    h = 1 - f[np.abs(ph - .5) < w].mean() - v0; j = np.nanargmax(v)
    print(f"  TESS dip midway between eclipses: {h:+.4f} ({h/sd:+.1f} sd of {len(g)} phases); deepest dip at any other phase {v[j]-v0:.4f} at {g[j]:.2f}")


if __name__ == "__main__":
    for s in E: print(s); ztf_fit(s); tess(s)
