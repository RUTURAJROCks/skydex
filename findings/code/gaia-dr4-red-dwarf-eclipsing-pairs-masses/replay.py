"""Two moving stars fitted to all Gaia RVS visits at once. Star A (eclipsed at phase 0) at g - KA sin, star B at g + KB sin."""
import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
import numpy as np, functools, glob
H = os.path.dirname(os.path.abspath(__file__)); C = 299792.458; LAM = np.linspace(846, 870, 961); DV = 3.; VG = np.arange(-330, 331, DV); TOFF = 2455197.5 - 19.8 / 86400   # to BJD(TDB)
def templates(): return {l.split(",")[0]: np.array([float(x) if x else np.nan for x in l.rstrip("\n").split(",")[1:]]) / 1000 for l in open(H + "/templates.csv").readlines()[1:]}
def spectra(n):
    L = sorted(sum([open(f).readlines()[1:] for f in sorted(glob.glob(H + "/spectra_" + n.replace(" ", "_") + "_*.csv"))], []), key=lambda l: float(l.split(",")[0])); num = lambda l: np.array([float(x) if x else np.nan for x in l.rstrip("\n").split(",")[2:]]) / 100
    a, b = [l for l in L if ",flux," in l], [l for l in L if ",error," in l]; return np.array([float(l.split(",")[0]) for l in a]), np.array([num(l) for l in a]), np.array([num(l) for l in b])
def broad(T, vsini, eps=.6):
    """rotational broadening"""
    if vsini < 3: return T
    dv = .025 / 858 * C; n = int(np.ceil(vsini / dv)) + 1; x = np.arange(-n, n + 1) * dv; ov = np.linspace(-.5, .5, 11) * dv
    k = np.mean([np.where(abs(x + o) < vsini, (2 * (1 - eps) * np.sqrt(np.clip(1 - ((x + o) / vsini) ** 2, 0, 1)) + np.pi * eps / 2 * (1 - np.clip(((x + o) / vsini) ** 2, 0, 1))), 0) for o in ov], 0); k /= k.sum()
    return np.convolve(np.pad(T, n, mode="edge"), k, "valid")
def prepare(F, E, T, deg=6, vsini=0.):
    g = np.isfinite(T); T = np.interp(LAM, LAM[g], T[g]); T = broad(T, vsini); S = np.array([np.interp(LAM, LAM * (1 + v / C), T) for v in VG]); x = np.linspace(-1, 1, 961); V = np.vander(x, deg + 1); D, Q = [], []
    for f, e in zip(F, E):
        g = np.isfinite(f) & np.isfinite(e) & (e > 0) & (LAM > 847) & (LAM < 869); w = np.where(g, 1 / np.where(g, e, 1) ** 2, 0.); f = np.where(g, f, 0.)
        level = lambda y, w: V @ np.linalg.lstsq(V * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
        for _ in range(2):
            r = f / level(f, w) - 1; s = 1.4826 * np.median(np.abs(r[g] - np.median(r[g]))); bad = (np.abs(r) > 5 * s) & g; w = np.where(bad, 0, w); g = g & ~bad
        c = level(f, w); r = np.where(g, f / c - 1, 0.); w = np.where(g, 1 / np.where(g, e / c, 1) ** 2, 0.); A = (V * w[:, None]).T; M = np.linalg.solve(A @ V, A)
        ws = np.sqrt(w + 1e-12)[:, None]; L = S / (V @ np.linalg.lstsq(V * ws, S.T * ws, rcond=None)[0]).T - 1
        r = r - V @ (M @ r); L = L - (L @ M.T) @ V.T; w = w / (np.sum(w * r * r) / (g.sum() - deg - 1)); D.append((L * w) @ r); Q.append((L * w) @ L.T)
    return np.array(D), np.array(Q)
def gain(PP, s, g, KA, KB, mode=2):
    """drop in chi2 against no star; s = sin(2 pi phase) (or any velocity curve). mode 1: only star A"""
    D, Q = PP; n = np.arange(len(s)); at = lambda v: np.clip((v - VG[0]) / DV, 0, len(VG) - 1.001); a, b = at(g - KA * s), at(g + KB * s); i, j = a.astype(int), b.astype(int); a, b = a - i, b - j
    d = lambda i, f: (D[n, i] * (1 - f) + D[n, i+1] * f).sum(); q = lambda i, f, j, h: (Q[n, i, j] * (1 - f) * (1 - h) + Q[n, i+1, j] * f * (1 - h) + Q[n, i, j+1] * (1 - f) * h + Q[n, i+1, j+1] * f * h).sum()
    dA, aa = d(i, a), q(i, a, i, a)
    if mode == 1: x = max(dA / aa, 0); return 2 * x * dA - x * x * aa, x, 0.
    dB, bb, ab = d(j, b), q(j, b, j, b), q(i, a, j, b); det = aa * bb - ab * ab
    if det <= 1e-6 * aa * bb: x = y = (dA + dB) / (aa + bb + 2 * ab)
    else:
        x, y = (dA * bb - dB * ab) / det, (dB * aa - dA * ab) / det
        if x < 0: x, y = 0., max(dB / bb, 0)
        elif y < 0: x, y = max(dA / aa, 0), 0.
    return 2 * (x * dA + y * dB) - x * x * aa - y * y * bb - 2 * x * y * ab, x, y
def climb(PP, s, x0, step=8., mode=2, tol=.2):
    x, st, b = np.array(x0, float), np.full(3, float(step)), gain(PP, s, *x0, mode)[0]
    while st.max() > tol:
        up = False
        for k in range(3 if mode == 2 else 2):
            for q in (1, -1):
                y = x.copy(); y[k] += q * st[k]; y[1:] = np.abs(y[1:]); r = gain(PP, s, *y, mode)[0]
                if r > b + 1e-6: b, x, up = r, y, True
        if not up: st = st / 2
    return b, x
def search(PP, s, gs, Kmax=165, dK=15):
    K = np.arange(0, Kmax + 1, dK); L = sorted(((gain(PP, s, g, a, b)[0], g, a, b) for g in gs for a in K for b in K), reverse=True)
    out = [climb(PP, s, L[0][1:])]; far = next((l for l in L[1:] if max(abs(l[2] - L[0][2]), abs(l[3] - L[0][3])) >= 30), None)
    if far: out.append(climb(PP, s, far[1:]))
    return max(out, key=lambda z: z[0])
def one_fixed(PP, vs=np.arange(-240, 241, 3.)): z = np.zeros(PP[0].shape[0]); return max((gain(PP, z, g, 0, 0, 1)[0], g) for g in vs)
def msin3i(P, a, b): f = P * 86400 / (2 * np.pi * 6.674e-11) * ((a + b) * 1e3) ** 2 * 1e3 / 1.98847e30; return f * b, f * a
half = lambda v, ax=0: np.ptp(np.percentile(v, [16, 84], axis=ax), axis=0) / 2
if __name__ == "__main__":
    for l in open(H + "/replay_input.csv").readlines()[1:]:
        n, P, T0, tn, vs, g, *_ = l.strip().split(","); P, T0, vs, g = float(P), float(T0), float(vs), float(g); t, F, E = spectra(n); PP = prepare(F, E, templates()[tn], vsini=vs); s = np.sin(2 * np.pi * (t - T0) / P); gs = (g - 20, g, g + 20); b, x = search(PP, s, gs); rng = np.random.default_rng(1); sh = [search(PP, rng.permutation(s), gs)[0] for _ in range(20)]
        print("%s: %d visits, gain %.0f (20 phase shuffles: highest %.0f), KA %.1f KB %.1f km/s, M sin^3 i %.3f %.3f Msun" % (n, len(t), b, max(sh), x[1], x[2], *msin3i(P, *x[1:])), flush=True)
