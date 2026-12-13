"""Blind recovery test: the same period method on known M-dwarf eclipsing binaries from Gaia DR3 vari_eclipsing_binary
(BP-RP > 2.8, G 15-17.5, Dec > -25, parallax > 5 mas). Method, fixed before running: BLS on ZTF r (catflags 0,
heliocentric times) over 0.2-5 d (frequency step 4e-6 /d); take the best P; fold at P and test odd/even depth (same fit and random-parity
control as oddeven.py); if the parity difference has p < 0.01 the orbital period is 2P. Compare with Gaia's period.
Usage: python recover.py -> data/recovery.csv"""
import io, urllib.request, numpy as np, pandas as pd
from astroquery.gaia import Gaia
from astropy.timeseries import BoxLeastSquares
from scipy.optimize import least_squares
q = """SELECT TOP 12 e.source_id, s.ra, s.dec, s.phot_g_mean_mag AS g, s.bp_rp, e.frequency
FROM gaiadr3.vari_eclipsing_binary e JOIN gaiadr3.gaia_source s ON s.source_id = e.source_id
WHERE s.bp_rp > 2.8 AND s.phot_g_mean_mag BETWEEN 15 AND 17.5 AND s.dec > -25 AND s.parallax > 5
AND e.frequency BETWEEN 0.2 AND 5 ORDER BY s.parallax DESC"""
import os, time
if os.path.exists("data/recovery_canaries.csv"): G = pd.read_csv("data/recovery_canaries.csv")
else:
    for k in range(6):
        try: G = Gaia.launch_job_async(q).get_results().to_pandas(); break
        except Exception as ex: print("Gaia retry", k, repr(ex)[:60]); time.sleep(30)
    G.columns = [c.lower() for c in G.columns]; G.to_csv("data/recovery_canaries.csv", index=False)
def ztf(ra, dec):
    u = f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{ra}%20{dec}%200.0006&BANDNAME=r&FORMAT=csv"
    import requests; d = pd.read_csv(io.BytesIO(requests.get(u, timeout=120).content)); d = d[d.catflags == 0]
    d["hmjd"] = d.hjd - 2400000.5; return d
def oddeven_p(t, m, e, P, rng):
    med = np.median(m); t0 = t[np.argmax(m)]; cyc = np.round((t - t0) / P).astype(int); ph = (t - t0) / P - cyc
    def fit(par):
        def res(p):
            D0, D1, w, base = p; x = np.abs(ph); y = np.clip(1 - x / w, 0, None)
            return (m - (base + np.where(par == 0, D0, D1) * y)) / e
        return least_squares(res, [.2, .2, .03, med], bounds=([0, 0, .003, med - .2], [3, 3, .2, med + .2])).x
    x = fit(cyc % 2); obs = abs(x[0] - x[1]); u = np.unique(cyc); null = []
    for _ in range(200):
        lab = dict(zip(u, rng.integers(0, 2, len(u)))); y = fit(np.array([lab[c] for c in cyc])); null.append(abs(y[0] - y[1]))
    return obs, np.mean(np.array(null) >= obs)
rows = []; rng = np.random.default_rng(2)
for g in G.itertuples():
    try:
        d = ztf(g.ra, g.dec)
        if len(d) < 150: rows.append(dict(source_id=g.source_id, status=f"only {len(d)} ZTF points")); continue
        t, m, e = d.hmjd.values, d.mag.values, np.hypot(d.magerr.values, .02)
        P_grid = 1 / np.arange(0.2, 5.0, 4e-6)   # frequency step 4e-6 /d: fine enough for a ~2600-d baseline
        bls = BoxLeastSquares(t, -(m - np.median(m)), e).power(P_grid, [0.02, 0.04, 0.08])
        P = P_grid[np.argmax(bls.power)]; obs, p = oddeven_p(t, m, e, P, rng)
        Pfin = 2 * P if p < 0.01 else P; Pg = 1 / g.frequency
        ok = min(abs(Pfin / Pg - 1), abs(Pfin / (2 * Pg) - 1), abs(Pfin / (Pg / 2) - 1))
        rows.append(dict(source_id=g.source_id, g=round(g.g, 2), bp_rp=round(g.bp_rp, 2), n=len(d), P_gaia=round(Pg, 6), P_bls=round(P, 6), parity_diff=round(obs, 3),
                         parity_p=p, P_final=round(Pfin, 6), ratio_final_to_gaia=round(Pfin / Pg, 4), status="ok"))
    except Exception as ex:
        rows.append(dict(source_id=g.source_id, status="error " + repr(ex)[:80]))
    print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv("data/recovery.csv", index=False)
