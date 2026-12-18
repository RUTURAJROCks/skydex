"""Injection-recovery canary for the 1007 period search (cloud 2026-12-15). Written after the long-period canaries
(6-9 h, < 2 cycles in 13.6 h) were NOT recovered, to test whether the method works for short periods.
Hosts: six chance-level candidates fixed in advance (shuffle_p >= 0.5): R1007-09,15,25,27,34,36. Their real light curves
(real cadence, filter blocks, noise) get a box eclipse: depth 0.3 or 0.6 mag, duration 8% of P, random phase, P in
{1.2, 2.0, 3.0, 4.5, 6.0} h. Same prep() + search() as p1007_periods_cloud.py. Recovered = PDM or BLS period within 2% of
P, 2P or P/2. Also reports the null: un-injected hosts give theta_min, to compare with the real candidates."""
import sys, numpy as np, pandas as pd
sys.argv = [sys.argv[0]]
src = open("scripts/p1007_periods_cloud.py").read().split("rows = []")[0]
exec(src)
HOSTS = ["R1007-09", "R1007-15", "R1007-25", "R1007-27", "R1007-34", "R1007-36"]
rng = np.random.default_rng(7); out = []
def ok(Pf, P):
    return any(abs(Pf / (P * f) - 1) < 0.02 for f in (1, 2, 0.5))
for h in HOSTS:
    g0 = L[L.cand == h].copy()
    for depth in (0.3, 0.6):
        for P in (1.2, 2.0, 3.0, 4.5, 6.0):
            g = g0.copy(); ph = ((g.th / P) + rng.random()) % 1
            g["mag_cal"] = g.mag_cal + np.where(ph < 0.08, depth, 0.0)
            f_pdm, th_min, f_bls, p_bls, _ = search(prep(g))
            out.append(dict(host=h, depth=depth, P=P, P_pdm=24 / f_pdm, theta=th_min, P_bls=24 / f_bls,
                            rec_pdm=ok(24 / f_pdm, P), rec_bls=ok(24 / f_bls, P)))
R = pd.DataFrame(out); R["rec_any"] = R.rec_pdm | R.rec_bls
R.to_csv("data/p1007_injection.csv", index=False)
print(R.groupby(["depth", "P"])[["rec_pdm", "rec_bls", "rec_any"]].mean().round(2).to_string())
print(R.groupby("depth").theta.median())
