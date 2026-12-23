"""Survey noise around the 68 candidates, DR1 against DR2. For each candidate: median DR2/DR1 noise of the same sources (matched within 3', 150 km/s)
within 1 deg, and the SNR expected in DR2 from the candidate's DR1 SNR and the median DR2 noise within 1 deg.
Usage: python3 noise_check.py DR1.csv DR2.csv dgc_audit_per_candidate.csv"""
import sys, numpy as np, pandas as pd
from scipy.spatial import cKDTree
d = pd.read_csv(sys.argv[1], skiprows=[1]); d.columns = [c.strip() for c in d.columns]; e = pd.read_csv(sys.argv[2]); g = pd.read_csv(sys.argv[3])
def xyz(ra, dec): ra, dec = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float)); return np.c_[np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]
def pairs(x, y, r):
    nb = cKDTree(y).query_ball_point(x, 2*np.sin(np.radians(r/60)/2)); i, j = np.repeat(np.arange(len(x)), [len(n) for n in nb]), np.array([k for n in nb for k in n], int); return i, j, np.linalg.norm(x[i]-y[j], axis=1)
rms = lambda t: t[[c for c in t.columns if c.lower() == 'rms'][0]].astype(float).values
x1, x2, xg = xyz(d.ra, d.dec), xyz(e.ra, e.dec), xyz(g.ra, g.dec); r1, r2 = rms(d), rms(e)
i, j, s = pairs(x1, x2, 3); ok = np.abs(e.v_opt.values[j]-d.cz.values[i]) <= 150
q = pd.DataFrame(dict(i=i[ok], s=s[ok], r=r2[j[ok]]/r1[i[ok]])).sort_values('s').drop_duplicates('i'); ratio = np.full(len(d), np.nan); ratio[q.i] = q.r
a, b, _ = pairs(xg, x1, 60); same = pd.Series(ratio[b]).groupby(a).median().reindex(range(len(g))).values
a, b, _ = pairs(xg, x2, 60); near = pd.Series(r2[b]).groupby(a).median().reindex(range(len(g))).values
own = g[['ID_FASHI']].merge(pd.DataFrame(dict(ID_FASHI=d.ID_FASHI, r=r1)), on='ID_FASHI').r.values; m = ~g.dr2.values; snr = g.SNR.values*own/near
print(f"{m.sum()} missing candidates: DR2/DR1 noise of the same sources, median {np.nanmedian(same[m]):.2f}, below 1 at {(same[m] < 1).sum()}; expected DR2 SNR below 6.5 at {(snr[m] < 6.5).sum()}; median DR2 noise above the DR1 noise at {(near[m] > own[m]).sum()}")
