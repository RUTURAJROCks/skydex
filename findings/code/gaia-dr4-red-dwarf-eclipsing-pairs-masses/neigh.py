"""frozen cut 3: no Gaia DR4 source within 4 arcsec less than 2.5 mag fainter; deblended transits < 30 per cent"""
from lib import *; import numpy as np
r = pd.read_csv(ROOT + "/data/results.csv"); m = pd.read_csv(ROOT + "/data/cat/sampleA2.csv").set_index("source_id"); R = []
for a in r.itertuples():
    z = m.loc[a.source_id]; fr = z.rv_nb_deblended_transits / z.ntr
    try:
        q = tap(f"SELECT source_id, ra, dec, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{z.ra},{z.dec},{12/3600}))", tries=5, timeout=60); assert a.source_id in set(q.source_id)      # the star itself is the canary
        q["sep"] = np.hypot((q.ra - z.ra) * np.cos(np.radians(z.dec)), q.dec - z.dec) * 3600; q["dG"] = q.phot_g_mean_mag - z.phot_g_mean_mag; n = q[q.source_id != a.source_id].sort_values("sep"); near = n[(n.sep < 4) & ((n.dG < 2.5) | n.dG.isna())]; st = "FAIL" if len(near) else "ok"; txt = "; ".join("%.1f\" dG %.1f" % x for x in zip(n.sep, n.dG))
    except Exception as e: st, txt = "error", str(e)[:80]
    R.append((a.tic, a.source_id, st, txt, z.rv_nb_deblended_transits, z.ntr, fr, "ok" if fr < .3 else "FAIL")); print(*R[-1], flush=True)
pd.DataFrame(R, columns="tic source_id neighbour neighbours_12as deblended transits fraction deblend".split()).to_csv(ROOT + "/data/neighbours.csv", index=False)
