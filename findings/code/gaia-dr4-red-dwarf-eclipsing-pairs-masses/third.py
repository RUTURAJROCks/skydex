"""a third star at a fixed velocity added to the two moving ones: does it matter, and do the masses change? also mixed templates (cooler B)"""
from fitlib import *; import pandas as pd, json, sys
from scipy.optimize import nnls
def lin(PP, vs):
    D, Q = PP; n = np.arange(D.shape[0]); at = [np.clip((v - VG[0]) / DV, 0, len(VG) - 1.001) for v in vs]; I = [a.astype(int) for a in at]; f = [a - i for a, i in zip(at, I)]
    d = np.array([(D[n, i] * (1 - g) + D[n, i+1] * g).sum() for i, g in zip(I, f)]); k = len(vs); q = np.empty((k, k))
    for a in range(k):
        for b in range(k): i, g, j, h = I[a], f[a], I[b], f[b]; q[a, b] = (Q[n, i, j] * (1 - g) * (1 - h) + Q[n, i+1, j] * g * (1 - h) + Q[n, i, j+1] * (1 - g) * h + Q[n, i+1, j+1] * g * h).sum()
    L = np.linalg.cholesky(q + 1e-9 * np.eye(k) * q.max()); x = nnls(L.T, np.linalg.solve(L, d))[0]; return 2 * x @ d - x @ q @ x, x
def run(o):
    t, F, E = spectra(int(o["source_id"])); PP = prepare(F, E, templates()[o["tmpl"]][1], vsini=o["vsini"]); s = np.sin(2 * np.pi * (t - o["T0"]) / o["P"]); f = lambda p: lin(PP, [p[0] - p[1] * s, p[0] + p[2] * s, np.full(len(s), p[3])])
    best = (-1,)
    for v3 in np.arange(-60, 61, 15.):
        p = np.array([o["g"], o["KA"], o["KB"], o["g"] + v3]); st = np.full(4, 6.); b = f(p)[0]
        while st.max() > .4:
            up = False
            for k in range(4):
                for z in (1, -1):
                    y = p.copy(); y[k] += z * st[k]; y[1:3] = abs(y[1:3]); r = f(y)[0]
                    if r > b + 1e-6: b, p, up = r, y, True
            if not up: st /= 2
        if b > best[0]: best = (b, p)
    b, p = best; return dict(name=o["name"], extra=b - o["gain"], v3=p[3] - p[0], KA=p[1], KB=p[2], M=msin3i(o["P"], p[1], p[2]), str=f(p)[1])
if __name__ == "__main__":
    for l in open(sys.argv[1]):
        o = json.loads(l)
        if o["gain"] > o["sh_max"] + 20 and o["second"] > 40 and min(o["KA"], o["KB"]) > 20: r = run(o); print("%-15s third star adds %.0f at %+.0f km/s; KA %.1f KB %.1f M %.3f %.3f (two stars: %.3f %.3f) strengths %s" % (r["name"], r["extra"], r["v3"], r["KA"], r["KB"], *r["M"], o["MA"], o["MB"], np.round(r["str"], 2)), flush=True)
