"""Sizes from published TESS light curves: two limb-darkened spheres (eclipse functions of start-code/sizes.py), circular orbit apart from e cos w.
Free: (R1+R2)/a, cos i, surface-brightness ratio, e cos w, epoch, extra light (0 to 0.5). Radius ratio fixed at MB/MA (check: 1). Errors: eclipses resampled + checks."""
import sys; from os.path import dirname, abspath; sys.path.insert(0, dirname(abspath(__file__)))   # also needs sizes.py of the parent entry (function table)
from fitlib import *; import pandas as pd, json; from scipy.optimize import least_squares; from sizes import table
def flux(t, P, T, rA, rB, ci, J, ecw, l3, u=(.155, .45)):
    p = ((t - T) / P + .25) % 1 - .25; n = np.abs(p) < .25; q = p - .5 - 2 * ecw / np.pi; dist = lambda f: np.sqrt(np.sin(2*np.pi*f)**2 + (ci*np.cos(2*np.pi*f))**2)
    a = np.where(n, np.interp(dist(p) / rA, *table(round(rB / rA, 4), u), right=0.), 0.); b = np.where(n, 0., np.interp(dist(q) / rB, *table(round(rA / rB, 4), u), right=0.)); f = 1 - (rA**2 * a + J * rB**2 * b) / (rA**2 + J * rB**2); return f * (1 - l3) + l3
def cut(tic, P, T0, ph2, w):
    z = np.load(f"{ROOT}/data/tess/{tic}.npz"); t, f, dt = z["t"] + 2457000, z["f"].astype(float), z["dt"]; out = []; W = max(1.3 * w, .035)      # half window in days
    for c, off in ((0, 0.), (1, ph2 * P)):
        for e in range(int((t.min() - T0) / P) - 1, int((t.max() - T0) / P) + 2):
            m = T0 + off + e * P; k = np.abs(t - m) < 2.2 * W
            if k.sum() < 8: continue
            x = t[k] - m; o = np.abs(x) > W * 1.0
            if (o & (x < 0)).sum() < 3 or (o & (x > 0)).sum() < 3 or (~o).sum() < 5: continue
            y = f[k] / np.polyval(np.polyfit(x[o], f[k][o], 1), x); sd = 1.4826 * np.median(np.abs(y[o] - 1)); out.append((c, e, t[k], y, np.full(k.sum(), max(sd, 3e-4)), dt[k]))
    return out
def fit(E, P, T, kk, x0=None, l3fix=None):
    t, y, s, dt = [np.concatenate([e[i] for e in E]) for i in (2, 3, 4, 5)]; sub = np.array([-.4, -.2, 0, .2, .4])
    def mod(p): rA = p[0] / (1 + kk); l3 = p[5] if l3fix is None else l3fix; return np.mean([flux(t + q * dt / 1440, P, T + p[4], rA, rA * kk, p[1], p[2], p[3], l3) for q in sub], 0)
    res = lambda p: 3 * np.arctan((y - mod(p)) / s / 3); best = None
    for r0 in ([x0] if x0 is not None else [[a, a * b, 1., 0., 0., c] for a in (.06, .12, .2) for b in (.3, .7, .9) for c in (.02, .3)]):
        r = least_squares(res, r0, bounds=([.01, 0, .15, -.03, -.04, 0], [.6, .45, 4, .03, .04, .7]), x_scale=[.01, .01, .1, .002, .002, .05], diff_step=1e-4, max_nfev=60)
        if best is None or r.cost < best.cost: best = r
    return best.x, best.cost * 2 / len(t)
if __name__ == "__main__":
    A = pd.read_csv(ROOT + "/data/results.csv").set_index("tic"); m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("tic"); O = {}
    KN = {199574208: (1.268389985, 2449830.7577, .4451, .927, .009), 142588954: (41.03236, None, .67, .7, .01)}
    for tic in map(int, sys.argv[1:]):
        try:
            if tic in KN: P, T0, M, q, eM = KN[tic]; ph2 = .5; w = .05
            else: a = A.loc[tic]; z = m.loc[tic]; P, T0, M, q, eM = z.P, z["T0"] + 2457000, a.Mtot, a.MB / a.MA, a.EMtot; ph2 = z.ph2; w = 0
            asun = 4.2083 * (M * P * P) ** (1 / 3); w = min(max(.65 * 2 * .5 * M / asun * P / np.pi * 2, .03), .09 * P)     # generous half-duration
            zt = np.load(f"{ROOT}/data/tess/{tic}.npz")["t"].mean() + 2457000; T = T0 + round((zt - T0) / P) * P; E = cut(tic, P, T, ph2, w); x, c = fit(E, P, T, q); i = np.degrees(np.arccos(x[1])); rng = np.random.default_rng(2); B = [fit([E[j] for j in rng.integers(0, len(E), len(E))], P, T, q, x)[0] for _ in range(25)]; y1, c1 = fit(E, P, T, 1., x); y0, c0 = fit(E, P, T, q, x, l3fix=0.)
            e = np.hypot(half([b[0] for b in B]), .5 * abs(y1[0] - x[0])); s3 = (1 - x[1] ** 2) ** 1.5; R = x[0] * asun / s3 ** (1 / 3); eR = R * np.hypot(e / x[0], eM / M / 3); O[tic] = dict(n1=sum(e_[0] == 0 for e_ in E), n2=sum(e_[0] == 1 for e_ in E), rs=x[0], ers=float(e), inc=i, J=x[2], ecw=x[3], dT=x[4] * 1440, l3=x[5], chi2=c, Rtot=R, eRtot=eR, sin3i=s3, M=M / s3, eM=eM / s3, rs_l3zero=y0[0], chi2_l3zero=c0, rs_k1=y1[0])
            print("TIC %d: eclipses %d+%d, chi2/n %.2f; (R1+R2)/a %.4f(%.4f) [no extra light %.4f chi2 %.2f; equal sizes %.4f] i %.2f J %.2f ecosw %.4f dT %+.1f min extra light %.2f | sin3i %.3f; M1+M2 %.3f(%.3f) R1+R2 %.3f(%.3f) Rsun; ratio R/M %.2f" % (tic, O[tic]["n1"], O[tic]["n2"], c, x[0], e, y0[0], c0, y1[0], i, x[2], x[3], x[4] * 1440, x[5], s3, M / s3, eM / s3, R, eR, R / (M / s3)), flush=True)
        except Exception as e: print(tic, "ERROR", repr(e)[:160], flush=True)
    json.dump({str(k): {a: float(b) for a, b in v.items()} for k, v in O.items()}, open(ROOT + "/data/radii_%d.json" % len(O), "w"))
