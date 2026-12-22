"""Mid-eclipse times, from the attached light curves only. (1) each TESS eclipse is timed on its own (symmetric trapezoid, free
centre); (2) offsets from the ZTF-only ephemeris; (3) star 1: do alternate eclipses run early and late? with a parity-shuffle
control; (4) star 1: joint ZTF r + TESS period. TESS BJD(TDB) is put on ZTF's HJD(UTC) scale by subtracting 69 s."""
import os, numpy as np, pandas as pd
from scipy.optimize import least_squares
from measure import E, H, trap
DT = 69.2 / 86400


def events(s, hw):
    P, T, _ = E[s]; d = pd.read_csv(f"{H}/tess_{s}.csv"); t, f = d.bjd.values - 2400000.5 - DT, d.flux.values
    n = np.round((t - T) / P); x = (t - T - n * P) * 1440; out = []
    k = np.abs(x) < 3 * hw
    m = lambda q, x: q[3] - q[0] * np.clip((1 - np.abs(x - q[1]) / q[2]) / .8, 0, 1)
    g = least_squares(lambda q: np.arctan((f[k] - m(q, x[k])) / .01), [1 - f[np.abs(x) < 8].mean(), 0, hw, 1], bounds=([.005, -30, 8, .9], [1, 30, 2.5 * hw, 1.1])).x
    for c in np.unique(n[k]):
        i = k & (n == c)
        if (np.abs(x[i]) < g[2]).sum() < 4 or (x[i] < g[1]).sum() < 3 or (x[i] > g[1]).sum() < 3 or i.sum() < 8: continue
        r = least_squares(lambda q: np.arctan((f[i] - m([q[0], q[1], g[2], q[2]], x[i])) / .01), [g[0], g[1], 1], bounds=([.003, -30, .9], [1, 30, 1.1])).x
        out.append((c, r[1], d.sector.values[i][0]))
    return pd.DataFrame(out, columns=["cycle", "oc", "sector"])


if __name__ == "__main__":
    for s, hw in ((867734477859253760, 50), (824595139142216192, 19), (1156578862533833088, 43)):
        e = events(s, hw); print(s, f"{len(e)} TESS eclipses timed; median offset from ZTF-only prediction {e.oc.median():+.2f} +- {1.253*e.oc.std()/len(e)**.5:.2f} min")
        for q, g in e.groupby("sector"): print(f"   sector {q}: {g.oc.median():+.2f} min (n={len(g)}, scatter {g.oc.std():.2f})")
        if s != 867734477859253760: continue
        odd = e.cycle.astype(int) % 2 == 1; a, b = e.oc[~odd], e.oc[odd]; D = b.mean() - a.mean()
        print(f"   even {a.mean():+.2f} (n={len(a)}), odd {b.mean():+.2f} (n={len(b)}): odd - even = {D:+.2f} +- {np.hypot(a.std()/len(a)**.5, b.std()/len(b)**.5):.2f} min")
        for q, g in e.groupby("sector"): o = g.cycle.astype(int) % 2 == 1; print(f"      sector {q}: {g.oc[o].mean()-g.oc[~o].mean():+.2f} min")
        rng = np.random.default_rng(1); sh = []
        for _ in range(20000): p = rng.permutation(odd.values); sh.append(abs(e.oc.values[p].mean() - e.oc.values[~p].mean()))
        print(f"   20000 parity shuffles: largest {max(sh):.2f} min")
        P0, T, _ = E[s]; z = pd.read_csv(f"{H}/ztf_{s}.csv"); z = z[z.filtercode == "zr"]; t, y, er = z.t.values, z.dm.values - z.dm.median(), np.hypot(z.e.values, .01)

        def res(q, ti, yi, ei, ev):   # q: spacing (1e-6 d), T even (min), odd-even (min), depth, half-width, flat
            P = P0 + q[0] * 1e-6; n = np.round((ti - T) / P); c = T + n * P + (q[1] + q[2] * (n % 2)) / 1440
            m = q[3] * np.clip((1 - np.abs(ti - c) / q[4]) / (1 - q[5]), 0, 1)
            w = np.where(ev.cycle % 2 == 1, q[1] + q[2], q[1]) + q[0] * 1e-6 * ev.cycle * 1440
            return np.r_[np.arctan((yi - m) / ei), (ev.oc - w) / .55]
        fit = lambda ti, yi, ei, ev: least_squares(res, [0, 0, 0, .33, .035, .2], args=(ti, yi, ei, ev), x_scale=[1, 1, 1, .1, .02, .2]).x
        q = fit(t, y, er, e); N = np.floor(t); U = np.unique(N); ix = {u: np.where(N == u)[0] for u in U}; B = []
        for _ in range(60):
            i = np.concatenate([ix[u] for u in rng.choice(U, len(U))]); B.append(fit(t[i], y[i], er[i], e.sample(len(e), replace=True, random_state=int(rng.integers(1e9)))))
        sd = np.std(B, 0); P = 2 * (P0 + q[0] * 1e-6)
        zo = least_squares(lambda q: res(q, t, y, er, e)[:len(t)], [0, 0, 0, .33, .035, .2], x_scale=[1, 1, 1, .1, .02, .2]).x
        zb = np.std([least_squares(lambda q: res(q, t[i], y[i], er[i], e)[:len(t[i])], zo, x_scale=[1, 1, 1, .1, .02, .2]).x[2] for i in [np.concatenate([ix[u] for u in rng.choice(U, len(U))]) for _ in range(40)]])
        print(f"   joint ZTF r + TESS: orbital period {P:.6f} +- {2*sd[0]*1e-6:.6f} d; even-eclipse epoch HJD {2400000.5+T+q[1]/1440:.5f} +- {sd[1]/1440:.5f}; odd - even {q[2]:+.2f} +- {sd[2]:.2f} min; ZTF r alone {zo[2]:+.2f} +- {zb:.2f} min")
        print(f"   e cos(omega) = {np.pi/2*q[2]/1440/P:+.5f}")
