"""Eccentric orbits: e cos w fixed by the spacing of the eclipses, e sin w free (scan), everything else as in measure.py. Canary: LSPM J1112+7626 (e 0.239, masses 0.395 0.275)."""
from fitlib import *; import pandas as pd, json
def curve(ph, ec, es):
    e = np.hypot(ec, es); w = np.arctan2(es, ec)
    if e < 1e-4: return np.sin(2 * np.pi * ph)
    M_of = lambda u: (lambda E: E - e * np.sin(E))(2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan((u - w) / 2))); M0 = M_of(np.pi / 2); M = (M0 + 2 * np.pi * ph + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(30): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan(np.sqrt((1 + e) / (1 - e)) * np.tan(E / 2)); return -(np.cos(nu + w) + ec)
def go(name, s, P, T0, tn, ec, x0, pub=""):
    t, F, E = spectra(s); PP = prepare(F, E, templates()[tn][1]); ph = ((t - T0) / P) % 1; G = np.arange(-.36, .361, .04); f = lambda h, x: climb(PP, curve(ph, ec, h), x, 6.); R = []; x = x0
    for h in G: b, y = f(h, x0); R.append((b, h, y))
    b, h, x = max(R, key=lambda r: r[0])
    for st in (.02, .01, .005): b, h, x = max([(f(q, x)[0], q, f(q, x)[1]) for q in (h - st, h, h + st)], key=lambda r: r[0])
    rng = np.random.default_rng(4); B = []
    for _ in range(40):
        i = rng.integers(0, len(t), len(t)); Pi = (PP[0][i], PP[1][i]); bb, hb, xb = max(((*climb(Pi, curve(ph[i], ec, q), x, 4.), q) for q in np.arange(h - .12, h + .121, .04)), key=lambda r: r[0])[0], 0, 0
        r = [(climb(Pi, curve(ph[i], ec, q), x, 4.), q) for q in np.arange(h - .12, h + .121, .04)]; (bb, xb), hb = max(r, key=lambda z: z[0][0]); e2 = ec ** 2 + hb ** 2; B.append((hb, *(np.array(msin3i(P, *xb[1:])) * (1 - e2) ** 1.5)))
    e2 = ec ** 2 + h ** 2; m = np.array(msin3i(P, *x[1:])) * (1 - e2) ** 1.5; B = np.array(B); c = next(r for r in R if abs(r[1]) < .001)[0]; o = dict(name=name, e=float(np.sqrt(e2)), ecosw=ec, esinw=float(h), eesinw=float(half(B[:, 0])), gain=float(b), gain_esinw0=float(c), KA=float(x[1]), KB=float(x[2]), MA=float(m[0]), MB=float(m[1]), eMA=float(half(B[:, 1])), eMB=float(half(B[:, 2])), eMtot=float(half(B[:, 1] + B[:, 2])))
    print("%-16s e %.3f (ecosw %.4f fixed, esinw %+.3f +- %.3f) gain %.0f (esinw=0: %.0f) KA %.1f KB %.1f M sin3i %.3f(%.3f) %.3f(%.3f) %s" % (name, o["e"], ec, h, o["eesinw"], b, c, x[1], x[2], m[0], o["eMA"], m[1], o["eMB"], pub), flush=True); return o
if __name__ == "__main__":
    J = {json.loads(l)["name"]: json.loads(l) for fn in ("top", "next") for l in open(f"{ROOT}/data/{fn}.jsonl")}; O = []
    t0 = 2455290.04620 + .0008; O.append(go("LSPM J1112+7626", 1080288664125447424, 41.03236, t0, "GJ 876", np.pi / 2 * (.5983 - .5), np.array([-32., 25., 36.]), "published 0.395 0.275, e 0.239"))
    for n, ec in (("TIC 188043856", -.0229), ("TIC 270275404", None), ("TIC 366072761", -.0242), ("TIC 323815440", .0235), ("TIC 219225507", -.0060)):
        r = J[n]; m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("tic").loc[int(n[4:])]; ec = np.pi / 2 * (m.ph2 - .5) if ec is None else ec; O.append(go(n, int(r["source_id"]), r["P"], r["T0"], r["tmpl"], ec, np.array([r["g"], r["KA"], r["KB"]]), "circular fit: %.3f %.3f" % (r["MA"], r["MB"])))
    json.dump(O, open(ROOT + "/data/ecc.json", "w"))
