"""Independent re-run of the FASHI DR1 dark-galaxy-candidate (DGC) audit against FASHI DR2 and ALFALFA a.100.

Question: how many of the 70 FASHI-DR1 dark-galaxy candidates of Monaci et al. 2026 (arXiv:2604.14699) are found again
in FASHI DR2 (Zhang et al. 2026, arXiv:2606.31539), compared with DR1 sources of similar SNR, W50, flux and velocity?

Needs only numpy, pandas, scipy (own sky matching, no astropy). Usage:
  python3 audit_reproduce.py DR1.csv DR2.csv A100.csv monaci_dgc_ids.csv OUTDIR
  DR1.csv   FASHI DR1 Table 2 (Table2-FASHI_extragalactic_HI_source_catalog.csv; 2nd line = units, skipped)
  DR2.csv   FASHI DR2 Table 2 (Table2_FASHI_DR2.csv)
  A100.csv  ALFALFA a.100 (a100.code12.table2.190808.csv)
  monaci_dgc_ids.csv  the 70 Monaci+26 DGC FASHI-DR1 IDs (shipped next to this script)
Writes OUTDIR/results.json, OUTDIR/dgc_audit.csv, OUTDIR/snr_bins.csv.
"""
import sys, os, json
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import binom

f1, f2, fa, fm, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
d1 = pd.read_csv(f1, skiprows=[1]); d1.columns = [c.strip() for c in d1.columns]
d2 = pd.read_csv(f2)
a = pd.read_csv(fa, skipinitialspace=True)
ids = set(pd.read_csv(fm).ID_FASHI)

def xyz(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]

def chord(arcmin):
    return 2*np.sin(np.radians(arcmin/60)/2)

def gal_b(ra, dec):  # ICRS -> Galactic latitude
    R = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                  [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                  [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
    return np.degrees(np.arcsin((xyz(ra, dec) @ R.T)[:, 2]))

def match(src_xyz, src_v, cat_xyz, cat_v, rad_arcmin, dvmax):
    """nearest catalogue source within rad and |dv|<=dvmax (dvmax scalar or per-source array). Returns bool array."""
    tree = cKDTree(cat_xyz)
    nb = tree.query_ball_point(src_xyz, chord(rad_arcmin))
    dvm = np.broadcast_to(np.asarray(dvmax, float), (len(src_v),))
    return np.array([any(abs(src_v[i] - cat_v[j]) <= dvm[i] for j in js) for i, js in enumerate(nb)])

x1 = xyz(d1.ra.values, d1.dec.values); v1 = d1.cz.values
x2 = xyz(d2.ra.values, d2.dec.values); v2 = d2.v_opt.values
xa = xyz(a.RAdeg_HI.values, a.DECdeg_HI.values); va = a.Vhelio.values
d1['b'] = gal_b(d1.ra.values, d1.dec.values)
d1['dgc'] = d1.ID_FASHI.isin(ids)
d1['dr2'] = match(x1, v1, x2, v2, 3.0, 150.0)                 # lenient: 3' and 150 km/s
d1['dr2_strict'] = match(x1, v1, x2, v2, 1.5, 50.0)          # strict: 1.5' and 50 km/s
d1['dr2_any10'] = cKDTree(x2).query(x1, distance_upper_bound=chord(10))[0] < np.inf  # any DR2 src within 10' (coverage)
c1 = a.HIcode.values == 1
d1['alfa1'] = match(x1, v1, xa[c1], va[c1], 3.0, np.maximum(100, d1.W_50.values/2))
cnt = np.array([len(n) for n in cKDTree(xa).query_ball_point(x1, chord(30))])
d1['alfa_fp'] = cnt >= 3                                      # ALFALFA footprint proxy: >=3 a.100 sources within 30'

sel = (d1.cz >= 200) & (d1.cz <= 3500) & (d1.b.abs() >= 20)
s = d1[sel]; dg = s[s.dgc]; ct = s[~s.dgc]
R = {'n_dgc_total': int(d1.dgc.sum()), 'n_sample': int(len(s)), 'n_dgc_sample': int(len(dg)),
     'dr1_dr2_coverage_10arcmin': round(float(d1.dr2_any10.mean()), 4)}

def F(x):
    return np.c_[np.log10(x.SNR), np.log10(x.W_50.clip(5)), np.log10(x.S_sum.clip(10)), x.cz/1000.]
Fc = F(ct); mu, sd = Fc.mean(0), Fc.std(0)
Zc, Zg = (Fc-mu)/sd, (F(dg)-mu)/sd
for K in (5, 10, 20):
    idx = np.array([np.argsort(((Zc-g)**2).sum(1))[:K] for g in Zg])
    for col in ('dr2', 'dr2_strict'):
        p = ct[col].values[idx].mean(); n = len(dg); k = int(dg[col].sum())
        R[f'{col}_K{K}'] = dict(dgc=k, n=n, ctrl_rate=round(float(p), 4), expected=round(p*n, 1), P_le=float(binom.cdf(k, n, p)))
    if K == 10:
        idx10 = idx
R['all_nondgc_rate_dr2'] = round(float(ct.dr2.mean()), 4)
R['all_nondgc_rate_dr2_strict'] = round(float(ct.dr2_strict.mean()), 4)
# ALFALFA test, DGCs in footprint vs their matched controls that are in footprint
fp = dg.alfa_fp.values; cc = idx10[fp]; ctfp = ct.alfa_fp.values[cc]
pa = (ct.alfa1.values[cc] & ctfp).sum() / ctfp.sum(); n = int(fp.sum()); k = int(dg.alfa1.values[fp].sum())
R['alfalfa_code1'] = dict(dgc=k, n=n, ctrl_rate=round(float(pa), 4), expected=round(pa*n, 1), P_le=float(binom.cdf(k, n, pa)))
# rate vs DR1 SNR
bins = [5, 8, 11, 15, 20, 30]
rows = []
for lo, hi in zip(bins[:-1], bins[1:]):
    g = dg[(dg.SNR >= lo) & (dg.SNR < hi)]; c = ct[(ct.SNR >= lo) & (ct.SNR < hi)]
    rows.append(dict(snr_lo=lo, snr_hi=hi, n_dgc=len(g), dgc_rec=int(g.dr2.sum()), n_ctrl=len(c), ctrl_rec=int(c.dr2.sum())))
pd.DataFrame(rows).to_csv(os.path.join(out, 'snr_bins.csv'), index=False)
hs = dg.SNR > 15
R['dgc_snr_gt15'] = dict(n=int(hs.sum()), rec=int(dg.dr2[hs].sum()), rec_strict=int(dg.dr2_strict[hs].sum()))
R['dgc_outside_cuts'] = d1[d1.dgc & ~sel].Name.tolist()
dg[['ID_FASHI', 'Name', 'ra', 'dec', 'cz', 'W_50', 'S_sum', 'SNR', 'b', 'dr2', 'dr2_strict', 'alfa_fp', 'alfa1']].to_csv(
    os.path.join(out, 'dgc_audit.csv'), index=False, float_format='%.5g')
json.dump(R, open(os.path.join(out, 'results.json'), 'w'), indent=1)
print(json.dumps(R, indent=1)); print(pd.DataFrame(rows).to_string())
