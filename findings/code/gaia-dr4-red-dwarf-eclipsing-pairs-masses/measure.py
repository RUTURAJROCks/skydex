"""Full measurement of one star with a given ephemeris, following the frozen rule in NOTES.md. usage: measure.py list.csv out.jsonl  (columns name,source_id,P,T0,bp_rp,vsini; T0 in BJD(TDB))"""
from fitlib import *; import pandas as pd, sys, json, time; from concurrent.futures import ProcessPoolExecutor
def measure(a, nshuf=40, nboot=100, full=True):
    name, s, P, T0, col, vs = a; s = int(s); vs = min(vs, 60) if vs and vs > 8 else 0.; rng = np.random.default_rng(s % 2**31); t, F, E = spectra(s); ph = (t - T0) / P; sn = np.sin(2 * np.pi * ph); TT = templates(); R = {}
    for tn in near(col, 3):
        PP = prepare(F, E, TT[tn][1], vsini=vs); fx = one_fixed(PP); gs = np.arange(-1, 2) * 20 + fx[1] if not R else np.array([R[next(iter(R))][1][0]]); gs = np.unique(np.r_[gs, fx[1] + np.array([-60, -40, 40, 60])]) if not R else gs; R[tn] = (*search(PP, sn, gs), PP, fx)
    tn = max(R, key=lambda k: R[k][0]); b, x, PP, fx = R[tn]; r = gain(PP, sn, *x); gs = x[0] + np.array([-20, 0, 20]); one = max(climb(PP, sn, (x[0], k, 0), mode=1)[0] for k in (x[1], x[2], 0)); one = max(one, max(climb(PP, -sn, (x[0], k, 0), mode=1)[0] for k in (x[1], x[2])))
    sh = np.array([search(PP, rng.permutation(sn), gs)[0] for _ in range(nshuf)]); m = msin3i(P, *x[1:])
    o = dict(name=name, source_id=s, P=P, T0=T0, n=len(t), tmpl=tn, vsini=vs, gain=b, fixed=fx[0], second=b - one, sh_max=sh.max(), sh_med=np.median(sh), sh_sd=sh.std(), g=x[0], KA=x[1], KB=x[2], a=r[1], b=r[2], MA=m[0], MB=m[1], tmpls={k: [round(float(q), 1) for q in (v[0], *v[1][1:])] for k, v in R.items()})
    if full:
        B = []
        for _ in range(nboot): i = rng.integers(0, len(t), len(t)); Pi = (PP[0][i], PP[1][i]); bb, y = climb(Pi, sn[i], x); q = gain(Pi, sn[i], *y); B.append((*y, *msin3i(P, *y[1:]), q[1], q[2]))
        B = np.array(B); h = half(B); o.update(eg=h[0], eKA=h[1], eKB=h[2], eMA=h[3], eMB=h[4], eMtot=half(B[:, 3] + B[:, 4]), ea=h[5], eb=h[6], eK=half(B[:, 1] + B[:, 2]))
        for q in (.5, 2.): o["P*%g" % q] = search(PP, np.sin(2 * np.pi * ph / q), gs)[0]; o["P*2 quarter"] = search(PP, np.sin(np.pi * ph + np.pi / 2), gs)[0]
        d = np.arange(-.25, .251, .02); v = np.array([climb(PP, np.sin(2 * np.pi * (ph + q)), x)[0] for q in d]); k = int(np.argmax(v)); lo, hi = max(k - 3, 0), k + 4; c = np.polyfit(d[lo:hi], v[lo:hi], 2); o["dph"] = float(np.clip(-c[1] / 2 / c[0], -.25, .25)) if c[0] < 0 else float(d[k]); o["edph"] = 1 / np.sqrt(max(-c[0], 1e-9))
        S = {}; med = np.median(t); T = TT[tn][1]
        for nm, k, lm, dg in (("blue", np.ones(len(t), bool), LAM > 858, 3), ("red", np.ones(len(t), bool), LAM < 858, 3), ("early", t < med, None, 6), ("late", t >= med, None, 6)):
            e = E[k].copy()
            if lm is not None: e[:, lm] = np.nan
            Pi = prepare(F[k], e, T, dg, vs); y = max((climb(Pi, sn[k], x), climb(Pi, sn[k], (x[0], x[2], x[1]))), key=lambda z: z[0])[1]; S[nm] = [round(float(q), 3) for q in (*y, *msin3i(P, *y[1:]))]
        o["splits"] = S; M = np.array([S[k][3:] for k in ("blue", "red", "early", "late")]); tm = np.array([msin3i(P, *v[1:]) for k, v in o["tmpls"].items()]); sp = lambda w: np.sqrt((np.ptp(M[:2, w]) / 2) ** 2 / 2 + (np.ptp(M[2:, w]) / 2) ** 2 / 2)
        o["EMA"], o["EMB"] = [float(np.sqrt(o[k] ** 2 + np.std(tm[:, w]) ** 2 + sp(w) ** 2)) for w, k in ((0, "eMA"), (1, "eMB"))]
        W = M.sum(1); o["EMtot"] = float(np.sqrt(o["eMtot"] ** 2 + np.std(tm.sum(1)) ** 2 + (np.ptp(W[:2]) / 2) ** 2 / 2 + (np.ptp(W[2:]) / 2) ** 2 / 2))
    return {k: (float(v) if isinstance(v, (np.floating, np.integer)) else v) for k, v in o.items()}
def show(o): return "%-22s P %.5f n %d %s v%.0f | gain %.0f fixed %.0f second %.0f shuf max %.0f z %.1f | g %+.0f KA %.1f(%.1f) KB %.1f(%.1f) str %.2f(%.2f) %.2f(%.2f) | M %.3f(%.3f) %.3f(%.3f) tot %.3f(%.3f) | dph %+.3f(%.3f) half %.0f dbl %.0f %.0f | %s | %s" % (o["name"], o["P"], o["n"], o["tmpl"], o["vsini"], o["gain"], o["fixed"], o["second"], o["sh_max"], (o["gain"] - o["sh_med"]) / o["sh_sd"], o["g"], o["KA"], o["eKA"], o["KB"], o["eKB"], o["a"], o["ea"], o["b"], o["eb"], o["MA"], o["EMA"], o["MB"], o["EMB"], o["MA"] + o["MB"], o["EMtot"], o["dph"], o["edph"], o["P*0.5"], o["P*2"], o["P*2 quarter"], " ".join("%s %.0f/%.0f" % (k, *v[1:3]) for k, v in o["splits"].items()), " ".join("%s %.0f:%.0f/%.0f" % (k, *v) for k, v in o["tmpls"].items()))
if __name__ == "__main__":
    d = pd.read_csv(sys.argv[1]); J = [tuple(r) for r in d[["name", "source_id", "P", "T0", "bp_rp", "vsini"]].values]; nw = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    with ProcessPoolExecutor(nw) as ex, open(sys.argv[2], "a") as f:
        for o in ex.map(measure, J): f.write(json.dumps(o) + "\n"); f.flush(); print(show(o), flush=True)
