"""Dark control for the Monaci et al. 2026 audit: do OTHER optically dark FASHI DR1 sources reappear in DR2?
Reads dark_class_sources.csv (shipped; no network): the 675 DR1 sources with cz 200-3500 km/s, |b| >= 20 deg and usable imaging that
have no matching SDSS/DESI redshift and no SGA-2020 galaxy, each classed blind by eye from a Legacy Survey cutout (1.5' circle).
  eye: G clear nearby galaxy, F small or faint possible counterpart, D no plausible galaxy, U unusable image
  auto_dark: also no extended r < 21 source (half-light radius >= 2") within 1.5'; near_host: galaxy within 150 kpc and 300 km/s
  fault: real galaxy listed at a wrong position and velocity (rule = fault_check.py, Monaci = named by Monaci et al. 2026, inferred = same
  strip and velocity as the NGC 145 pair); rejected_group: six sources Monaci et al. rejected (their Table 1)
The "cleaned" numbers leave out fault and rejected_group. They were made AFTER the planned result was seen.
Usage: python3 dark_control.py dark_class_sources.csv OUT.json"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import beta, fisher_exact
t = pd.read_csv(sys.argv[1], keep_default_na=False); rng = np.random.default_rng(1); out = {}
def frac(m):
    k, n = int(t.in_dr2[m].sum()), int(m.sum()); lo = beta.ppf(.025, k, n-k+1) if k else 0.; hi = beta.ppf(.975, k+1, n-k) if k < n else 1.
    return dict(k=k, n=n, f=round(k/n, 3), ci95=[round(float(lo), 3), round(float(hi), 3)])
def matched(ctl, K=3, nb=5000):      # K nearest controls per candidate in log SNR and log W50; bootstrap over controls and candidates
    A, B = t[t.monaci], t[ctl]; X = lambda q: np.log10(q[['SNR', 'W_50']].values); s = X(t[t.monaci | ctl]).std(0, ddof=1)
    D = np.sqrt((((X(A)[:, None]-X(B)[None])/s)**2).sum(2)); r = B.in_dr2.values.astype(float); ix = np.argsort(D, axis=1)[:, :K]; bs = []
    for _ in range(nb):
        w = rng.integers(0, len(B), len(B)); j = np.argpartition(D[:, w], K-1, axis=1)[:, :K]; f = r[w][j].mean(1); bs.append(f[rng.integers(0, len(A), len(A))].mean())
    return dict(f=round(float(r[ix].mean()), 3), ci95=[round(float(q), 3) for q in np.percentile(bs, [2.5, 97.5])], distinct=int(len(np.unique(ix))))
m, D, a, near = t.monaci, t.eye == 'D', t.auto_dark, t.near_host
for lab, q in (('monaci', m), ('monaci_eye_D', m & D), ('monaci_isolated_eye_D', m & D & ~near), ('other_eye_G', ~m & (t.eye == 'G')), ('other_eye_F', ~m & (t.eye == 'F')), ('other_eye_D', ~m & D),
               ('other_eye_D_isolated', ~m & D & ~near), ('other_eye_D_auto_dark_PRIMARY', ~m & D & a), ('monaci_nazarova_wrong', m & t.nazarova_wrong)): out[lab] = frac(q)
for lab, q in (('other_eye_D_auto_dark_PRIMARY', ~m & D & a), ('other_eye_D', ~m & D), ('other_eye_D_isolated', ~m & D & ~near)): out['matched_'+lab] = matched(q)
clean = (t.fault == '') & ~t.rejected_group
for lab, q in (('planned', ~m & D & a), ('larger', ~m & D), ('isolated', ~m & D & ~near)): out['cleaned_after_the_fact_'+lab] = dict(raw=frac(q & clean), matched=matched(q & clean))
def fis(p, q): u = [[int(t.in_dr2[x].sum()), int((~t.in_dr2[x]).sum())] for x in (p, q)]; return float(f'{fisher_exact(u)[1]:.2g}')
out['fisher_monaci_D_vs_other_D'] = fis(m & D, ~m & D); out['fisher_isolated'] = fis(m & D & ~near, ~m & D & ~near); lo = t.SNR < 15
out['snr_below_15'] = dict(monaci=frac(m & lo), other_eye_D=frac(~m & D & lo)); out['median_snr'] = dict(monaci=float(t.SNR[m].median()), other_eye_D=float(t.SNR[~m & D].median()))
out['eye_classes'] = pd.crosstab(t.eye, np.where(m, 'monaci', 'other')).to_dict(); json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
