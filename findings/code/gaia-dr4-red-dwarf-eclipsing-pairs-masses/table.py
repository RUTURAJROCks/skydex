"""apply the frozen rule to all fits; add the change caused by a possible fixed third star to the error (added after seeing results, enlarges errors only); compare with 2MASS Ks masses"""
from fitlib import *; from third import run; import pandas as pd, json
from scipy.optimize import brentq
from ks import *
o = [json.loads(l) for fn in ("top", "next") for l in open(f"{ROOT}/data/{fn}.jsonl")]; m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("source_id"); L = open("data/cat/liu.txt").read().split("\n") if os.path.exists("data/cat/liu.txt") else []; k0 = [i for i, l in enumerate(L) if l.startswith("-----")]; liu = {int(l[:10]): float(l[34:44]) for l in L[k0[-1]+1:] if l.strip()} if k0 else {}
e = pd.concat([pd.read_csv(f"{ROOT}/data/eph_{f}.csv") for f in ("top", "next")]).set_index("source_id"); R = []
for r in o:
    s = int(r["source_id"]); z = m.loc[s]; E = e.loc[s]; pc = [v for v in (z.Pgaia, liu.get(int(z.tic), np.nan)) if np.isfinite(v)]; other = any(abs(z.P / v / n - 1) < .003 for v in pc for n in (1, 2, .5))
    c = dict(shuffle=r["gain"] >= r["sh_max"] + 20 and r["gain"] >= r["sh_med"] + 5 * r["sh_sd"], second=r["second"] >= 40 and min(r["a"], r["b"]) >= .1 and r["a"] > 3 * r["ea"] and r["b"] > 3 * r["eb"], phase=abs(r["dph"]) <= max(.02, 3 * r["edph"]), period=(bool(E.gaia_timing) or other) and r["gain"] > max(r["P*0.5"], r["P*2"], r["P*2 quarter"]), templates=np.ptp([v[1] + v[2] for v in r["tmpls"].values()]) <= 2 * 2 * max(r["eK"], 1), ecc=abs(z.ph2 - .5) <= .01)
    ok = all(v for k, v in c.items() if k != "ecc"); d = dict(tic=int(z.tic), source_id=s, group="S" if z.P < .6 else ("D" if c["ecc"] else "E"), sn=z.rvs_spec_sig_to_noise, P=r["P"], n=r["n"], gain=round(r["gain"]), sh_max=round(r["sh_max"]), z=(r["gain"] - r["sh_med"]) / r["sh_sd"], KA=r["KA"], eKA=r["eKA"], KB=r["KB"], eKB=r["eKB"], g=r["g"], MA=r["MA"], MB=r["MB"], EMA=r["EMA"], EMB=r["EMB"], Mtot=r["MA"] + r["MB"], EMtot=r["EMtot"], accepted=ok, failed=",".join(k for k, v in c.items() if not v and k != "ecc"), a=r["a"], b=r["b"], ruwe=z.ruwe, MK=z.MK, dph=r["dph"], edph=r["edph"], gaia_timing=bool(E.gaia_timing), other_period=other)
    if ok or int(z.tic) in (188043856, 81292606, 323815440, 95112238, 62424078, 219225507):      # 24 Dec: until then only the pairs that passed at once got this term
        t = run(r); d["third_gain"], d["third_v"] = t["extra"], t["v3"]; d["dM3A"], d["dM3B"] = t["M"][0] - r["MA"], t["M"][1] - r["MB"]; h = .5 if t["extra"] > 25 else .25
        for k, i in (("EMA", 0), ("EMB", 1)): d[k] = float(np.hypot(d[k], h * abs(t["M"][i] - (r["MA"], r["MB"])[i])))
        d["EMtot"] = float(np.hypot(d["EMtot"], h * abs(sum(t["M"]) - d["Mtot"]))); d["Mks"] = ksmass(z.MK, r["MB"] / r["MA"])
    R.append(d)
R = pd.DataFrame(R); R.to_csv(ROOT + "/data/results.csv", index=False); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
q = R[R.accepted]; print(len(R), "fitted;", len(q), "accepted"); print(q[["tic", "group", "sn", "P", "KA", "eKA", "KB", "eKB", "MA", "EMA", "MB", "EMB", "Mtot", "EMtot", "Mks", "third_gain", "third_v", "ruwe", "a", "b"]].round(3).to_string()); print(R[~R.accepted][["tic", "group", "sn", "P", "gain", "sh_max", "z", "failed"]].round(2).to_string())
x = q.dropna(subset=["Mks"]); r = np.log(x.Mtot / x.Mks); print("mass against Ks mass: n %d, median ratio %.3f, scatter %.3f; chi %s" % (len(x), np.exp(r.median()), 1.4826 * np.median(abs(r - r.median())), np.round((x.Mtot - x.Mks) / x.EMtot, 1).tolist()))
