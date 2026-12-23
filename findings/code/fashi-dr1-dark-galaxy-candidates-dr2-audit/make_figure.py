"""Figure: fraction of FASHI DR1 sources found again in FASHI DR2, by group and by DR1 signal-to-noise.
Usage: python3 make_figure.py dark_class_sources.csv snr_bins.csv OUT.(png|webp)"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import beta
from PIL import Image
t = pd.read_csv(sys.argv[1]); b = pd.read_csv(sys.argv[2]); m, D = t.monaci, t.eye == 'D'; RED, GOLD, BLUE = '#c8374a', '#c98a00', '#3b6fb6'
def ci(k, n): return (beta.ppf(.025, k, n-k+1) if k else 0., beta.ppf(.975, k+1, n-k) if k < n else 1.)
kn = lambda q: (int(t.in_dr2[q].sum()), int(q.sum()))
G = [('clear nearby galaxy', kn(~m & (t.eye == 'G')), BLUE), ('faint possible galaxy', kn(~m & (t.eye == 'F')), BLUE), ('no galaxy seen', kn(~m & D), GOLD),
     ('no galaxy seen, isolated', kn(~m & D & ~t.near_host), GOLD), ('Monaci+26 candidates', kn(m), RED), ('Monaci+26, called wrong\nby Nazarova+26', kn(m & t.nazarova_wrong), RED)]
fig, (a, c) = plt.subplots(1, 2, figsize=(10, 4), dpi=130, gridspec_kw=dict(width_ratios=[1.15, 1]))
for i, (lab, (k, n), col) in enumerate(G):
    lo, hi = ci(k, n); a.plot([lo, hi], [i, i], color=col, lw=2); a.plot(k/n, i, 's' if col == RED else 'o', color=col, ms=8); a.text(1.06, i, f'{k}/{n}', va='center', fontsize=9, color=col)
a.set_yticks(range(len(G))); a.set_yticklabels([g[0] for g in G], fontsize=9); a.invert_yaxis(); a.set_xlim(-.03, 1.24); a.set_xticks(np.arange(0, 1.01, .25)); a.set_xlabel('fraction found again in FASHI DR2'); a.set_title('By what the optical images show', fontsize=10)
E = [5, 8, 11, 15, 20, 30]; x = np.arange(5)
ctl = [(int(t.in_dr2[q].sum()), int(q.sum())) for q in (~m & D & (t.SNR >= l) & (t.SNR < h) for l, h in zip(E[:-1], E[1:]))]
for off, lab, col, mk, S in ((-.16, 'all other DR1 sources', BLUE, 'o', list(zip(b.ctrl_rec, b.n_ctrl))), (0, 'other sources, no galaxy seen', GOLD, 'o', ctl), (.16, 'Monaci+26 candidates', RED, 's', list(zip(b.dgc_rec, b.n_dgc)))):
    f = np.array([k/n for k, n in S]); e = np.array([ci(k, n) for k, n in S]); c.errorbar(x+off, f, yerr=[f-e[:, 0], e[:, 1]-f], fmt=mk, color=col, ms=6, lw=1.4, label=lab)
c.set_xticks(x); c.set_xticklabels([f'{l}–{h}' for l, h in zip(E[:-1], E[1:])]); c.set_xlabel('DR1 signal-to-noise ratio'); c.set_ylim(-.03, 1.36); c.set_yticks(np.arange(0, 1.01, .25)); c.legend(fontsize=8, frameon=False, loc='upper left'); c.set_title('By signal strength', fontsize=10)
for q in (a, c): q.grid(alpha=.25); [q.spines[s].set_visible(False) for s in ('top', 'right')]
fig.tight_layout(); fig.savefig('_f.png'); Image.open('_f.png').convert('RGB').save(sys.argv[3], quality=88); import os; os.remove('_f.png')
