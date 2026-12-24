"""warning signs of a third star: RUWE, extra light in TESS, and Gaia's own G dips inside eclipse against the dips the TESS model predicts at those times"""

from radii import *; from ephem import phot
G = {}; [G.update(json.load(open(f"{ROOT}/data/radii_{n}.json"))) for n in (2, 4, 18)]
f = pd.read_csv(ROOT + "/data/final.csv").set_index("tic"); m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("tic"); J = {json.loads(l)["name"]: json.loads(l) for k in ("top", "next") for l in open(f"{ROOT}/data/{k}.jsonl")}; O = []
for t in f.index:
    r, j = f.loc[t], J[f"TIC {t}"]; g = G[str(t)]; P = j["P"]; T0 = j["T0"]; tt, y, sd = phot(int(r.gaia_dr4)); q = r.MB / r.MA; rA = g["rs"] / (1 + q); ci = np.cos(np.radians(g["inc"])); F = 10 ** (-.4 * y)
    F = F / np.median(F); s = np.median(sd) * .921 if np.ndim(sd) else sd * .921; s = max(float(s), 1.4826 * float(np.median(abs(F - 1))), .004); mod = lambda dT, l3: flux(tt, P, T0 + dT, rA, rA * q, ci, g["J"], g["ecw"], l3)
    p0 = mod(0., g["l3"]); b = []
    for dT in np.arange(-.012, .0121, .001):            # epoch may be off by up to 17 min
        d = 1 - mod(dT, g["l3"]); k = d > .03
        if k.sum(): w = 1 / (s ** 2 + (.15 * d[k]) ** 2); D = 1 - F[k]; a = (w * D * d[k]).sum() / (w * d[k] ** 2).sum(); b.append((((D - a * d[k]) ** 2 * w).sum() + (dT / .005) ** 2, dT, a, (w * d[k] ** 2).sum() ** -.5, int(k.sum())))
    x = min(b) if b else (np.nan, 0, np.nan, np.nan, 0); bad = (r.gaia_dr4, x[4]); k0 = (1 - p0) > .03
    O.append(dict(tic=t, ruwe=m.ruwe[t], extra_light_TESS=g["l3"], lc_chi2=g["chi2"], gaia_in_eclipse=x[4], gaia_over_TESS_depth=x[2], err=x[3], min_shift=x[1] * 1440, extra_light_G=1 - x[2] * (1 - g["l3"]))); print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in O[-1].items()}, "| obs", np.round(1 - F[k0], 3).tolist(), "model", np.round(1 - p0[k0], 3).tolist(), flush=True)
O = pd.DataFrame(O); O.to_csv(ROOT + "/data/warnings.csv", index=False, float_format="%.4g")
