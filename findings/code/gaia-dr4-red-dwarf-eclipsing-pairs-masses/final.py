"""final table and the group comparison with the mass-radius relation of catalogued eclipsing pairs (DEBCat, both stars or one star 0.10-0.75 Msun, archived copy)"""
from fitlib import *; from ks import ksmass; import pandas as pd, json, re, glob
R = pd.read_csv(ROOT + "/data/results.csv"); m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("tic"); ecc = {o["name"]: o for o in json.load(open(ROOT + "/data/ecc.json"))}; S = {}
for f in ("radii2", "radii3"):
    for l in open(f"{ROOT}/logs/{f}.log"):
        q = re.match(r"TIC (\d+): eclipses (\d+)\+(\d+), chi2/n ([\d.]+); \(R1\+R2\)/a ([\d.]+)\(([\d.]+)\) \[no extra light ([\d.]+) chi2 ([\d.]+); equal sizes ([\d.]+)\] i ([\d.]+) J ([\d.]+) .*extra light ([\d.]+) \| sin3i ([\d.]+)", l)
        if q: S[int(q[1])] = dict(zip(("n1", "n2", "chi2", "rs", "ers", "rs0", "chi20", "rsk1", "inc", "J", "l3", "s3"), map(float, q.groups()[1:])))
S[166090445] = dict(n1=11, n2=10, chi2=1.01, rs=.0605, ers=.0004, rs0=.0611, chi20=1.01, rsk1=.0612, inc=88.32, J=.86, l3=.05, s3=.999)
D = [l.split() for l in open(ROOT + "/data/lit/debs.dat")][1:]; X = [(10 ** float(p[i]), 10 ** float(p[j])) for p in D if len(p) > 20 for i, j in ((6, 10), (8, 12)) if float(p[i]) > -5 and float(p[j]) > -5]; X = np.array([x for x in X if .1 <= x[0] <= .75 and x[1] < 1.35 * x[0] + .05 and x[1] > .7 * x[0]]); co = np.polyfit(np.log(X[:, 0]), np.log(X[:, 1]), 2); mr = lambda M: np.exp(np.polyval(co, np.log(M))); print("DEBCat stars used", len(X), "scatter %.3f" % np.std(np.log(X[:, 1] / mr(X[:, 0]))), "R at 0.2 0.4 0.6: %.3f %.3f %.3f" % tuple(mr(np.array([.2, .4, .6]))))
CHECK3 = {188043856: .15, 81292606: .045, 323815440: .15}      # change of the total mass in the independent third-star fits, larger than in ours; half of it goes into the error, like our own
SECURE = (188043856, 81292606, 166090445, 95112238, 165407465, 80881609, 209456799); UNPROVEN = (334409011, 23177901, 469431008, 443024241, 99899160)      # independent check, 24 Dec; 16773734 raised to probable after the APOGEE comparison
LIT = {166090445: "already double-lined (Shkolnik+2010, two velocities)", 95112238: "already double-lined (GEMS, arXiv:2509.08773)", 16773734: "already double-lined (Kounkel+2021, three epochs; Zheng+2023)", 408474216: "already a double-lined candidate (Kovalev+2024)"}
GM = {188043856: .462, 209456799: .532, 323815440: .506, 270275404: .656, 219225507: .712, 23177901: .558}
W = pd.read_csv(ROOT + "/data/warnings.csv").set_index("tic"); O = []
for r in R.itertuples():
    n = "TIC %d" % r.tic; B = r.tic in (81292606, 323815440, 95112238, 62424078)
    if not (r.accepted or B or r.tic in (188043856, 219225507)): continue
    MA, MB, eA, eB, eT, e = r.MA, r.MB, r.EMA, r.EMB, r.EMtot, 0.
    if n in ecc: q = ecc[n]; eA, eB, eT = [float(np.sqrt(max(x, y) ** 2 + (.5 * d) ** 2)) for x, y, d in ((eA, q["eMA"], q["MA"] - MA), (eB, q["eMB"], q["MB"] - MB), (eT, q["eMtot"], q["MA"] + q["MB"] - MA - MB))]; MA, MB, e = q["MA"], q["MB"], q["e"]
    z = m.loc[r.tic]; d = dict(tic=r.tic, gaia_dr4=r.source_id, ra=z.ra, dec=z.dec, G=z.phot_g_mean_mag, dist_pc=1000 / z.parallax, sn=r.sn, visits=r.n, P=r.P, e=e, period_support="B" if B else "A", gain=r.gain, shuffle_max=r.sh_max, KA=r.KA, eKA=r.eKA, KB=r.KB, eKB=r.eKB, gamma=r.g); s = S.get(r.tic); s3 = s["s3"] if s else .98
    c3 = CHECK3.get(r.tic, 0.); eA, eB, eT = float(np.hypot(eA, .25 * c3)), float(np.hypot(eB, .25 * c3)), float(np.hypot(eT, .5 * c3))
    MA, MB, eA, eB, eT = [v / s3 for v in (MA, MB, eA, eB, eT)]; d.update(MA=MA, eMA=eA, MB=MB, eMB=eB, Mtot=MA + MB, eMtot=eT, M_Ks=ksmass(z.MK, MB / MA))
    if s:
        good = s["l3"] < .3 and s["chi2"] < 2; er = np.sqrt(s["ers"] ** 2 + (.5 * (s["rs0"] - s["rs"])) ** 2 + (.5 * (s["rsk1"] - s["rs"])) ** 2); a = 4.2083 * ((MA + MB) * r.P ** 2) ** (1 / 3); Rt = s["rs"] * a; pr = mr(MA) + mr(MB); up, dn = [mr(MA * f) + mr(MB * f) for f in (1 + eT / (MA + MB), 1 - eT / (MA + MB))]; g = eT / (MA + MB)
        d.update(inc=s["inc"], R1plusR2=Rt, eR=Rt * np.hypot(er / s["rs"], g / 3), size_ok=good, R_over_relation=Rt / pr, e_ratio=float(np.hypot(er / s["rs"], abs(np.log(up / dn) / 2 - g / 3))) * Rt / pr, brightness_ratio=s["J"], extra_light=s["l3"])
    w = W.loc[r.tic]; d.update(grade="secure" if r.tic in SECURE else "unproven" if r.tic in UNPROVEN else "probable", literature=LIT.get(r.tic, "no earlier masses found"), gaia_one_star_mass=GM.get(r.tic, np.nan), ruwe=w.ruwe, gaia_points_in_eclipse=w.gaia_in_eclipse, gaia_over_TESS_depth=w.gaia_over_TESS_depth, e_depth_ratio=w.err)
    O.append(d)
O = pd.DataFrame(O).sort_values("sn", ascending=False); O.to_csv(ROOT + "/data/final.csv", index=False, float_format="%.6g"); pd.set_option("display.width", 260); pd.set_option("display.max_columns", 50)
print(O[["tic", "dist_pc", "sn", "P", "e", "period_support", "MA", "eMA", "MB", "eMB", "Mtot", "eMtot", "M_Ks", "inc", "R1plusR2", "eR", "size_ok", "R_over_relation", "e_ratio"]].round(3).to_string())
def group(Y, lab):
    q = np.log(Y.Mtot / Y.M_Ks).dropna(); w = 1 / (Y.eMtot / Y.Mtot)[q.index] ** 2; print("%s: mass / Ks mass n %d median %.3f weighted %.3f +- %.3f chi2 %.1f" % (lab, len(q), np.exp(q.median()), np.exp((q * w).sum() / w.sum()), w.sum() ** -.5, (q ** 2 * w).sum()))
def size(Z, lab):
    Z = Z.dropna(subset=["R_over_relation"]); q = np.log(Z.R_over_relation); w = (Z.R_over_relation / Z.e_ratio) ** 2; wm = (q * w).sum() / w.sum(); print("%s: size / relation n %d median %.3f weighted %.3f +- %.3f chi2 about mean %.1f, scatter %.3f, largest weight %.2f (TIC %d)" % (lab, len(q), np.exp(q.median()), np.exp(wm), w.sum() ** -.5, ((q - wm) ** 2 * w).sum(), q.std(), w.max() / w.sum(), Z.tic[w.idxmax()]))
if True:
    Y = O[O.tic != 334409011]; C = O[O.grade != "unproven"]; group(Y, "22 old"); group(C, "secure+probable"); group(C[C.grade == "secure"], "secure")
    ok = lambda D: D[(D.size_ok == True) & (D.eMtot / D.Mtot < .4)]
    size(ok(Y), "old, usable eclipses"); size(ok(Y)[ok(Y).tic != 81292606], "same without 81292606"); size(Y, "all 22"); size(Y[Y.tic != 81292606], "all 22 without 81292606"); size(ok(C), "secure+probable usable"); size(ok(C)[ok(C).tic != 81292606], "same without 81292606"); size(C, "secure+probable all"); size(C[C.tic != 81292606], "same without 81292606")
    g = C[C.eMtot / C.Mtot < .2]; print("secure+probable", len(C), "better than 20%:", len(g), g.tic.tolist()); g = Y[Y.eMtot / Y.Mtot < .2]; print("all graded, better than 20%:", len(g), g.tic.tolist()); print("distance", C.dist_pc.min(), C.dist_pc.max(), "starred", C[C.period_support == "B"].tic.tolist(), O.grade.value_counts().to_dict())
