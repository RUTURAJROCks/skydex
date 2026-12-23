"""Star 3 (TIC 460395532) and its neighbour 7.9 arcsec away (TIC 460395530); attached files only.
(1) where on the TESS pixels the light is lost; (2) Gaia's own single-visit magnitudes at the predicted eclipse times, all stars;
(3) star 3's single-visit Gaia velocities on the two possible orbits; (4) no motion of the neighbour on 4.67 d;
(5) spot periods from ZTF outside eclipses; (6) why a 4.67 d period can come out of the same TESS sector."""
import os, numpy as np, pandas as pd
from scipy.optimize import least_squares, minimize
import masses as M
H, LC, P, T = M.H, os.path.join(M.H, "../../../../code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries"), 1.750886, 2459699.7353
S3, NB = 1156578862533833088, 1156578862533832960
def pixels():
    d = pd.read_csv(f"{H}/tess_star3_pixels.csv"); a, b = np.array([4.683, 5.296]), np.array([4.839, 5.630]); sep = np.hypot(*(b - a))   # Gaia positions, pixels of 21 arcsec
    fr = 10 ** (-.4 * (13.4589 - 13.0009)); mid = (a + fr * b) / (1 + fr); u = (b - a) / sep; L, A = [], []                              # TESS magnitudes from the TIC
    def centre(q):
        x, y, v = q.col.values, q.row.values, q.flux_e_per_s.values; m = (abs(x - mid[0]) <= 2.6) & (abs(y - mid[1]) <= 2.6)
        return least_squares(lambda p: (p[0] * np.exp(-((x - p[1]) ** 2 + (y - p[2]) ** 2) / 2 / p[3] ** 2) + p[4] - v)[m], [v[m].max(), *mid, .8, 0]).x[1:3]
    for k, g in d.groupby("eclipse"):
        o, i = (g[g.state == s].sort_values(["row", "col"]).reset_index(drop=True) for s in ("out", "in")); z = o.copy(); z["flux_e_per_s"] = o.flux_e_per_s - i.flux_e_per_s
        c = centre(z) - centre(o) + mid; L.append(c); A.append(((c - a) @ u) / sep)
    m = np.mean(L, 0); print(f"(1) {len(L)} TESS eclipses: lost light {np.hypot(*(m-a))*21:.1f} arcsec from star 3, {np.hypot(*(m-b))*21:.1f} from the neighbour; along the line between them (0 = star 3, 1 = neighbour) {np.mean(A):+.2f} +- {np.std(A, ddof=1)/len(A)**.5:.2f}")
def magnitudes():
    d = pd.read_csv(f"{H}/gaia_g_magnitudes.csv")
    for n, s, p, t0, w, both in (("star 1", 867734477859253760, 5.65553, 2458850.8812, 50, 1), ("star 2", 824595139142216192, .7530662, 2459265.4787, 19, 1), ("star 3", S3, P, T, 43, 0), ("neighbour of star 3", NB, P, T, 43, 0)):
        g = d[d.source_id == s]; m = g.g_mag.values - g.g_mag.median(); x = np.abs((g.hjd.values - t0 + p / 2) % p - p / 2) * 1440; y = np.abs((g.hjd.values - t0) % p - p / 2) * 1440; i = (x < w) | ((y < w) if both else False)
        dim, r = g.hjd.values[m > .05], np.random.default_rng(4).uniform(0, p, 4000)[:, None]; near = np.abs((dim - r + p / 2) % p - p / 2) * 1440 < w
        if both: near |= np.abs((dim - r) % p - p / 2) * 1440 < w
        if len(dim): print(f"    {len(dim)} visits are fainter by more than 0.05 mag; they all fall in eclipses for {100*near.all(1).mean():.1f}% of random eclipse times")
        print(f"(2) {n}: {len(m)} Gaia visits 2014-2020; {i.sum()} fall in predicted eclipses, change {np.round(m[i], 3)} mag; largest dimming at any other time {m[~i].max():.3f}")
def velocities():
    d = pd.read_csv(f"{H}/gaia_velocities.csv"); d = d[(d.source_id == S3) & d.rv_validity_flag]; t, v, e = d.hjd.values, d.radial_velocity.values, d.radial_velocity_error.values
    N = lambda m, w: np.exp(-.5 * ((v - m) / w) ** 2) / w / np.sqrt(2 * np.pi); lg = lambda x: 1 / (1 + np.exp(x)); R = {}
    for p in (2 * P, P):
        s = np.sin(2 * np.pi * (t - T) / p); f = lambda q: -np.log((1 - .5 * lg(q[5])) * ((1 - lg(q[4])) * N(q[0] - q[1] * s, np.hypot(e, q[3])) + lg(q[4]) * N(q[0] + q[2] * s, np.hypot(e, q[3]))) + .5 * lg(q[5]) * N(q[0], 150.) + 1e-300).sum()
        R[p] = min((minimize(f, [g, k, k, 8, 1, 2], method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000)) for g in (-15, -5, 5) for k in (30, 50, 70)), key=lambda r: r.fun)
    a, b = R[2 * P], R[P]; print(f"(3) {len(t)} valid single-visit velocities of star 3, each from either star or an outlier: log-likelihood {-a.fun:.1f} on 3.50177 d, {-b.fun:.1f} on 1.75089 d (same number of parameters); on 3.50177 d common velocity {a.x[0]:.0f}, amplitudes {abs(a.x[1]):.0f} and {abs(a.x[2]):.0f} km/s")
def neighbour():
    t, F, E = M.spectra("star3_neighbour"); tt = M.templates()["GJ 581"]; PP = M.prepare(F, E, tt); s, g = max((M.gain(PP, t * 0, g, 0, 0)[0], g) for g in np.arange(-60, 61, 1.)); rng = np.random.default_rng(2)
    best = lambda PP, t: max(M.climb(PP, ((t - T) / 4.669 + q) % 1, (-5, k, k))[0] for q in np.arange(0, .5, .05) for k in (20, 50, 80))
    k = (2 * np.pi * 6.674e-11 * .545 * 1.98847e30 / (4.669 * 86400)) ** (1 / 3) / 2e3; X = np.isfinite(tt); T0 = np.interp(M.LAM, M.LAM[X], tt[X]); sh = lambda v: np.interp(M.LAM, M.LAM * (1 + v / M.C), T0) - 1; out = []
    for i in range(3): G = np.array([1 + .45 * sh(-5 - k * np.sin(2 * np.pi * p)) + .45 * sh(-5 + k * np.sin(2 * np.pi * p)) for p in t / 4.669]) + rng.normal(size=F.shape) * np.nanmedian(E, 1)[:, None]; Q = M.prepare(np.where(np.isfinite(F), G, np.nan), E, tt); out.append(best(Q, t) - max(M.gain(Q, t * 0, g, 0, 0)[0] for g in np.arange(-60, 61, 2.)))
    print(f"(4) neighbour, {len(t)} visits: one star at a fixed {g:+.0f} km/s gives {s:.0f}; two stars moving on 4.669 d add {best(PP, t)-s:.0f} (shuffled visit times add {np.round([best(PP, rng.permutation(t))-s for _ in range(3)])}; an equal pair of its brightness, {k:.0f} km/s each, would add {np.round(out)})")
def spots():
    f = np.arange(1 / 20, 1 / 1.2, 1 / 2800 / 4)
    for n, fn in (("star 3", f"ztf_{S3}.csv"), ("neighbour", f"ztf_neighbour_{NB}.csv")):
        d = pd.read_csv(f"{LC}/{fn}"); tot = np.zeros(len(f))
        for b in ("zg", "zr"):
            g = d[d.filtercode == b]; t, y, e = g.t.values, g.dm.values, g.e.values; q = abs((t - T + 2400000.5 + P / 4) % (P / 2) - P / 4) > .045; t, y, e = t[q], y[q], e[q]; s = np.floor((t - 58180) / 365.25); y = y - np.array([np.median(y[s == v]) for v in s])
            q = abs(y) < 4 * 1.4826 * np.median(abs(y - np.median(y))); t, y, e = t[q], y[q], np.hypot(e[q], .5 * y[q].std()); w = 1 / e ** 2; W = w.sum(); y = y - (w * y).sum() / W
            for i in range(0, len(f), 3000):
                a = 2 * np.pi * np.outer(f[i:i+3000], t); c, s = np.cos(a), np.sin(a); c -= (c @ w)[:, None] / W; s -= (s @ w)[:, None] / W; cc, ss, cs, yc, ys = (c * c) @ w, (s * s) @ w, (c * s) @ w, c @ (w * y), s @ (w * y); tot[i:i+3000] += (yc ** 2 * ss + ys ** 2 * cc - 2 * yc * ys * cs) / (cc * ss - cs ** 2)
        print(f"(5) {n}: strongest ZTF period outside eclipses {1/f[tot.argmax()]:.4f} d (chi2 gain {tot.max():.0f})")
def alias():
    t = np.sort(pd.read_csv(f"{LC}/tess_{S3}.csv").bjd.values - 69.2 / 86400); Q = 8 * P / 3; has = lambda v: (abs(t - v) < .02).sum() > 2
    print(f"(6) 8/3 of {P} d is {Q:.3f} d. Star 3's eclipses with TESS data:", ", ".join(f"{T+k*P-2457000:.2f}" for k in range(-4, 12) if has(T + k * P)), "(BJD - 2457000)"); x = [T + 2 * P + j * Q for j in range(-3, 5)]
    print("    a series every 4.669 d through the third of them:", ", ".join(f"{v-2457000:.2f} " + ("no data" if not has(v) else "eclipse" if abs((v - T) / P - round((v - T) / P)) < .01 else "data, no eclipse") for v in x if t[0] < v < t[-1]))
if __name__ == "__main__": pixels(); magnitudes(); velocities(); neighbour(); spots(); alias()
