"""DR1 sources recorded at a wrong position and velocity. Monaci et al. 2026 (sect. 4.1, App. C) describe the fault at Dec -5: a real galaxy is
listed 1-5' too far west and about 2000 km/s (9.5 MHz) too low, because of a clock issue. The rule below was fixed before it was run.
A DR1 source is a misplaced copy if DR2 or ALFALFA a.100 has a source 0.5-6' to its east, within 1.5' in declination, 8.5-10.5 MHz lower in
frequency, with W50 within a factor 1.4 and flux within a factor 2. Control: the same rule at 17 other frequency offsets.
Usage: python3 fault_check.py DR1.csv DR2.csv A100.csv monaci_dgc_ids.csv dark_class_sources.csv alfalfa_dropped_sources.csv OUT.json TWINS.csv"""
import sys, json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
f1, f2, fa, fm, fd, fl, out, tw = sys.argv[1:9]; d = pd.read_csv(f1, skiprows=[1]); d.columns = [c.strip() for c in d.columns]; e = pd.read_csv(f2); a = pd.read_csv(fa, skipinitialspace=True)
def xyz(ra, dec): ra, dec = np.radians(ra), np.radians(dec); return np.c_[np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]
def pairs(x, y, r): nb = cKDTree(y).query_ball_point(x, 2*np.sin(np.radians(r/60)/2)); return np.repeat(np.arange(len(x)), [len(n) for n in nb]), np.array([j for n in nb for j in n], int)
fr = lambda v: 1420.40575/(1+np.asarray(v, float)/299792.458)
T = pd.concat([pd.DataFrame(dict(ra=e.ra, dec=e.dec, v=e.v_opt, W=e.W_50, S=e.S_bf, name='DR2 '+e.name.astype(str))), pd.DataFrame(dict(ra=a.RAdeg_HI, dec=a.DECdeg_HI, v=a.Vhelio, W=a.W50, S=a.HIflux*1000, name='AGC '+a.AGCNr.astype(str)))], ignore_index=True)
x = xyz(d.ra.values, d.dec.values); i, j = pairs(x, xyz(e.ra.values, e.dec.values), 3); d['rec'] = False; d.loc[np.unique(i[np.abs(e.v_opt.values[j]-d.cz.values[i]) <= 150]), 'rec'] = True
i, j = pairs(x, xyz(T.ra.values, T.dec.values), 6.3); dx = ((T.ra.values[j]-d.ra.values[i]+180) % 360-180)*np.cos(np.radians(d.dec.values[i]))*60; dy = (T.dec.values[j]-d.dec.values[i])*60
df = fr(d.cz.values[i])-fr(T.v.values[j]); rw = T.W.values[j]/d.W_50.values[i]; rs = T.S.values[j]/d.S_bf.values[i]
def rule(f0): return (dx >= .5) & (dx <= 6) & (np.abs(dy) <= 1.5) & (np.abs(df-f0) <= 1) & (rw > 1/1.4) & (rw < 1.4) & (rs > .5) & (rs < 2)
def flag(f0): z = np.zeros(len(d), bool); z[i[rule(f0)]] = True; return z
z = flag(9.5); C = [flag(f) for f in (-15, -13, -11, -9.5, -7.5, -6, -5, -4, -3, 3, 4, 5, 6, 12, 13, 14, 15)]; t = pd.read_csv(fd); k = ~t.monaci & (t.eye == 'D'); L = pd.read_csv(fl)
S = dict(monaci_70=pd.read_csv(fm).ID_FASHI, dark_control_planned=t.ID_FASHI[k & t.auto_dark], dark_control_larger=t.ID_FASHI[k], dark_control_isolated=t.ID_FASHI[k & ~t.near_host], alfalfa_dropped_26=L.ID_FASHI,
         alfalfa_dropped_in_strip=L.ID_FASHI[L.dec.between(34.6, 35)], dr1_not_in_dr2=d.ID_FASHI[~d.rec], dr1_in_dr2=d.ID_FASHI[d.rec]); R = {}
for n, q in S.items(): m = d.ID_FASHI.isin(set(q)).values; R[n] = dict(n=int(m.sum()), fault=int(z[m].sum()), other_offsets_mean=round(float(np.mean([c[m].sum() for c in C])), 2), other_offsets_max=int(max(c[m].sum() for c in C)))
json.dump(R, open(out, 'w'), indent=1); print(json.dumps(R, indent=1)); g = rule(9.5)
pd.DataFrame(dict(ID_FASHI=d.ID_FASHI.values[i[g]], Name=d.Name.values[i[g]], cz=d.cz.values[i[g]], in_dr2=d.rec.values[i[g]], east_arcmin=dx[g].round(1), north_arcmin=dy[g].round(1), dfreq_MHz=df[g].round(2), dv=(T.v.values[j]-d.cz.values[i])[g].round(0), W50_ratio=rw[g].round(2), flux_ratio=rs[g].round(2), twin=T.name.values[j[g]])).sort_values('Name').to_csv(tw, index=False)
