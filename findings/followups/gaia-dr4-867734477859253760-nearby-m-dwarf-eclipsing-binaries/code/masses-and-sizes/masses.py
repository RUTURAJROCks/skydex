"""Masses of the two stars in star 1 and star 3 from Gaia DR4's single-visit spectra (attached as text; Gaia archive, DataLink
product EPOCH_SPECTRUM_RVS; HJD(UTC)). Period and phase are fixed by the eclipses. Every visit is modelled as the sum of two copies of a
real red dwarf's spectrum (Gaia mean spectra of six bright single stars), one at g - KA sin(phase), one at g + KB sin(phase).
Only g, KA, KB and two line strengths, common to all visits, are fitted. CM Dra (masses known to 1 per cent) checks the method."""
import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
import numpy as np
from concurrent.futures import ProcessPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); C = 299792.458; LAM = np.linspace(846, 870, 961); VG = np.arange(-330, 331, 2.)
STARS = {"CM Dra": ("cm_dra", 1.268389985, 2449830.7570, "GJ 876", (-119, 72, 78)), "star 1": ("star1", 5.65553, 2458850.8812, "GJ 436", (48, 47, 48)), "star 3": ("star3", 3.501772, 2459699.7353, "GJ 581", (-7, 57, 64))}
num = lambda q: np.array([float(x) if x else np.nan for x in q])
def templates(): return {l.split(",")[0]: num(l.rstrip("\n").split(",")[1:]) / 1000 for l in open(f"{H}/templates.csv").readlines()[1:]}
def spectra(f):
    L = [l.rstrip("\n").split(",") for l in open(f"{H}/spectra_{f}.csv").readlines()[1:]]
    return np.array([float(l[0]) for l in L[::2]]), np.array([num(l[2:]) for l in L[::2]]) / 100, np.array([num(l[2:]) for l in L[1::2]]) / 100
def prepare(F, E, T, deg=6):
    g = np.isfinite(T); T = np.interp(LAM, LAM[g], T[g]); S = np.array([np.interp(LAM, LAM * (1 + v / C), T) for v in VG]); x = np.linspace(-1, 1, 961); V = np.vander(x, deg + 1); D, Q = [], []
    for f, e in zip(F, E):
        g = np.isfinite(f) & np.isfinite(e) & (e > 0) & (LAM > 847) & (LAM < 869); w = np.where(g, 1 / np.where(g, e, 1) ** 2, 0.); f = np.where(g, f, 0.)
        level = lambda y, w: V @ np.linalg.lstsq(V * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
        for _ in range(2):
            r = f / level(f, w) - 1; s = 1.4826 * np.median(np.abs(r[g] - np.median(r[g]))); bad = (np.abs(r) > 5 * s) & g; w = np.where(bad, 0, w); g = g & ~bad
        c = level(f, w); r = np.where(g, f / c - 1, 0.); w = np.where(g, 1 / np.where(g, e / c, 1) ** 2, 0.); A = (V * w[:, None]).T; M = np.linalg.solve(A @ V, A)
        L = np.array([s / level(s, w + 1e-12) for s in S]) - 1; r = r - V @ (M @ r); L = L - (L @ M.T) @ V.T; w = w / (np.sum(w * r * r) / (g.sum() - deg - 1))
        D.append((L * w) @ r); Q.append((L * w) @ L.T)
    return np.array(D), np.array(Q)
def gain(PP, ph, g, KA, KB):
    """drop in chi2 against no star at all, for the best two line strengths (not negative)"""
    D, Q = PP; n = np.arange(len(ph)); s = np.sin(2 * np.pi * ph); at = lambda v: np.clip((v - VG[0]) / 2, 0, len(VG) - 1.001); a, b = at(g - KA * s), at(g + KB * s); i, j = a.astype(int), b.astype(int); a, b = a - i, b - j
    d = lambda i, f: (D[n, i] * (1 - f) + D[n, i+1] * f).sum(); q = lambda i, f, j, h: (Q[n, i, j] * (1 - f) * (1 - h) + Q[n, i+1, j] * f * (1 - h) + Q[n, i, j+1] * (1 - f) * h + Q[n, i+1, j+1] * f * h).sum()
    dA, dB, aa, bb, ab = d(i, a), d(j, b), q(i, a, i, a), q(j, b, j, b), q(i, a, j, b); det = aa * bb - ab * ab
    if det <= 1e-6 * aa * bb: x = y = (dA + dB) / (aa + bb + 2 * ab)
    else:
        x, y = (dA * bb - dB * ab) / det, (dB * aa - dA * ab) / det
        if x < 0: x, y = 0., max(dB / bb, 0)
        elif y < 0: x, y = max(dA / aa, 0), 0.
    return 2 * (x * dA + y * dB) - x * x * aa - y * y * bb - 2 * x * y * ab, x, y
def climb(PP, ph, x0, step=8.):
    x, st, b = np.array(x0, float), np.full(3, float(step)), gain(PP, ph, *x0)[0]
    while st.max() > .2:
        up = False
        for k in range(3):
            for s in (1, -1):
                y = x.copy(); y[k] += s * st[k]; y[1:] = np.abs(y[1:]); r = gain(PP, ph, *y)[0]
                if r > b + 1e-6: b, x, up = r, y, True
        if not up: st = st / 2
    return b, x
def search(PP, ph, gs): return climb(PP, ph, max((gain(PP, ph, g, a, b)[0], g, a, b) for g in gs for a in range(0, 121, 15) for b in range(0, 121, 15))[1:])
def msin3i(P, a, b): f = P * 86400 / (2 * np.pi * 6.674e-11) * ((a + b) * 1e3) ** 2 * 1e3 / 1.98847e30; return f * b, f * a
KS = {"CM Dra": (7.796, 14.86), "star 1": (10.463, 58.0), "star 3": (10.647, 87.4)}   # 2MASS Ks (mag), distance (pc)
def infrared(n):
    """total mass expected for two equal stars of this infrared brightness (Mann et al. 2019, n = 5)"""
    ks, d = KS[n]; x = ks - 5 * np.log10(d / 10) + 2.5 * np.log10(2) - 7.5; return 2 * 10 ** sum(c * x ** i for i, c in enumerate((-.642, -.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4)))
half = lambda v: np.ptp(np.percentile(v, [16, 84])) / 2
def one(n):
    f, P, T, tn, x0 = STARS[n]; t, F, E = spectra(f); TT = templates(); PP = prepare(F, E, TT[tn]); ph = ((t - T) / P) % 1; b, x = search(PP, ph, np.arange(x0[0] - 40, x0[0] + 41, 10)); m = msin3i(P, *x[1:]); single = max(gain(PP, ph, g, 0, 0)[0] for g in np.arange(-150, 151, 2.)); rng = np.random.default_rng(1)
    o = [f"{n}: {len(t)} visits, P = {P} d, template {tn}: common velocity {x[0]:+.1f}, KA {x[1]:.1f}, KB {x[2]:.1f} km/s; M sin^3 i = {m[0]:.3f}, {m[1]:.3f} Msun; chi2 gain {b:.0f} (one star at a fixed velocity {single:.0f})", "   line strengths of the two stars %.2f, %.2f; total mass expected from the infrared brightness %.2f Msun" % (*gain(PP, ph, *x)[1:], infrared(n))]
    if n == "CM Dra":
        for s in range(4):
            r = np.random.default_rng(s); e2 = np.where(np.isfinite(E), np.maximum(.37 ** 2 - E ** 2, 0), 0); y = search(prepare(F + r.normal(size=F.shape) * np.sqrt(e2), np.hypot(E, np.sqrt(e2)), TT[tn]), ph, (x0[0] - 15, x0[0], x0[0] + 15))[1]; o.append("   with noise added to star 3's level: KA %.1f, KB %.1f; masses %.3f, %.3f" % (y[1], y[2], *msin3i(P, *y[1:])))
        return "\n".join(o + ["   published (Morales et al. 2009): 72.2, 78.0 km/s; 0.231, 0.214 Msun"])
    B = np.array([climb((PP[0][i], PP[1][i]), ph[i], x)[1] for i in (rng.integers(0, len(t), len(t)) for _ in range(300))]); M = np.array([msin3i(P, *q[1:]) for q in B])
    o.append(f"   errors (visits resampled 300 times): velocity {half(B[:,0]):.1f}, KA {half(B[:,1]):.1f}, KB {half(B[:,2]):.1f}, KA+KB {half(B[:,1]+B[:,2]):.1f} km/s; masses {half(M[:,0]):.3f}, {half(M[:,1]):.3f}, total {m[0]+m[1]:.3f} +- {half(M.sum(1)):.3f}")
    R = [climb(prepare(F, E, TT[k]), ph, x)[1] for k in TT if k != tn]; o.append("   other templates: " + "; ".join("%.1f %.1f" % tuple(r[1:]) for r in R))
    o.append(f"   half the period ({P/2:.5f} d): chi2 gain {search(PP, ((t - T) / (P / 2)) % 1, (x0[0] - 15, x0[0], x0[0] + 15))[0]:.0f}")
    dp = np.arange(-.1, .101, .01); v = [climb(PP, (ph + d) % 1, x)[0] for d in dp]; k = int(np.argmax(v)); c = np.polyfit(dp[max(k-3, 0):k+4], v[max(k-3, 0):k+4], 2); o.append(f"   phase left free: best {-c[1]/2/c[0]:+.3f} +- {1/np.sqrt(-c[0]):.3f} of an orbit from the eclipse")
    Z = [search(PP, rng.permutation(ph), (x0[0] - 15, x0[0], x0[0] + 15))[0] for _ in range(30)]; o.append(f"   phases shuffled among the visits, 30 times: chi2 gain {np.median(Z):.0f} (median), {max(Z):.0f} (highest)")
    return "\n".join(o)
def split(a):
    n, m = a; f, P, T, tn, x0 = STARS[n]; t, F, E = spectra(f); ph = ((t - T) / P) % 1; k = np.ones(len(t), bool); E = E.copy(); ca = np.min([abs(LAM - c) for c in (849.8, 854.2, 866.2)], 0)
    if m == "blue half of the spectrum": E[:, LAM > 858] = np.nan
    if m == "red half": E[:, LAM < 858] = np.nan
    if m == "calcium lines only": E[:, ca > 1.8] = np.nan
    if m == "without calcium lines": E[:, ca < 1.3] = np.nan
    if m == "first half of the visits": k = t < np.median(t)
    if m == "second half": k = t >= np.median(t)
    x = search(prepare(F[k], E[k], templates()[tn], 3 if "half of the s" in m or m == "red half" else 6), ph[k], np.arange(x0[0] - 30, x0[0] + 31, 10))[1]
    return "%s, %s: KA %.1f, KB %.1f km/s; masses %.2f, %.2f" % (n, m, x[1], x[2], *msin3i(P, *x[1:]))
if __name__ == "__main__":
    import sys
    J = [(n, m) for n in STARS for m in ("blue half of the spectrum", "red half", "calcium lines only", "without calcium lines", "first half of the visits", "second half")]
    with ProcessPoolExecutor(3) as ex:      # "python3 masses.py splits" runs the separate parts of the data instead
        for r in (ex.map(split, J) if "splits" in sys.argv else ex.map(one, STARS)): print(r, flush=True)
