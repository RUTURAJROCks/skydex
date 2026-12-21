"""Figure: FASHI DR2 reappearance fraction vs DR1 SNR, Monaci+26 dark-galaxy candidates vs all other DR1 sources.
Usage: python3 make_figure.py OUTDIR/snr_bins.csv OUTDIR/results.json fig.png"""
import sys, json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import beta
b = pd.read_csv(sys.argv[1]); R = json.load(open(sys.argv[2]))
def ci(k, n):  # Clopper-Pearson 68%
    lo = beta.ppf(0.16, k, n-k+1) if k > 0 else 0.0; hi = beta.ppf(0.84, k+1, n-k) if k < n else 1.0
    return lo, hi
x = np.arange(len(b)); lab = [f'{l}–{h}' for l, h in zip(b.snr_lo, b.snr_hi)]
fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=120)
for col_n, col_k, name, c, off, mk in [('n_ctrl', 'ctrl_rec', 'other DR1 sources (same cuts)', '#3b6fb6', -0.08, 'o'),
                                       ('n_dgc', 'dgc_rec', 'Monaci+26 dark-galaxy candidates', '#d1495b', 0.08, 's')]:
    f = b[col_k]/b[col_n]; e = np.array([ci(k, n) for k, n in zip(b[col_k], b[col_n])])
    ax.errorbar(x+off, f, yerr=[f-e[:, 0], e[:, 1]-f], fmt=mk, color=c, ms=7, capsize=3, label=name)
    for xi, k, n, fi in zip(x, b[col_k], b[col_n], f):
        ax.annotate(f'{k}/{n}', (xi+off, fi), textcoords='offset points', xytext=(9 if off > 0 else -9, -3),
                    ha='left' if off > 0 else 'right', fontsize=7.5, color=c)
ax.set_xticks(x); ax.set_xticklabels(lab); ax.set_xlabel('FASHI DR1 signal-to-noise ratio')
ax.set_ylabel('fraction found again in FASHI DR2\n(≤3′, |Δv| ≤ 150 km/s)'); ax.set_ylim(-0.05, 1.08); ax.set_xlim(-0.5, len(b)-0.5)
r = R['dr2_K10']
ax.set_title(f"Dark-galaxy candidates: {r['dgc']}/{r['n']} found again vs {r['expected']} expected "
             f"(matched controls), P≈{r['P_le']:.0e}", fontsize=9)
ax.legend(loc='center right', fontsize=8, frameon=False); ax.grid(axis='y', alpha=0.3)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(sys.argv[3])
