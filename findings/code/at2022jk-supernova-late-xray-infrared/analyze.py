"""AT 2022jk: rebuild every quoted number and the figure from the files next to this script. No network.
usage: python3 analyze.py [figure.png]     needs numpy, pandas, scipy, matplotlib"""
import os, sys
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(H, f))
RA, DE = 81.786458, -46.0694; NRA, NDE = 81.7890569, -46.068858; cd = np.cos(np.radians(DE))
nuc = np.array([(NRA - RA)*cd*3600, (NDE - DE)*3600]); yr = lambda m: 2000 + (np.asarray(m, float) - 51544.5)/365.25
D = 62.3; A4 = 4*np.pi*(D*3.0857e24)**2; mu = 5*np.log10(D*1e5)      # Mpc for z = 0.014384, H0 = 70, Om = 0.3
print(f"nucleus is {np.hypot(*nuc):.1f} arcsec from the supernova; distance {D} Mpc, modulus {mu:.2f}")

g = rd('gaia_alert.csv'); g['mjd'] = g.jd_tcb - 2400000.5; s = g[g.g_mag.notna()]; q = g[g.g_mag.isna() & (g.mjd < s.mjd.min())]
print(f"Gaia: {len(q)} non-detections to {q.date_tcb.iloc[-1][:10]}; first detection {s.date_tcb.iloc[0][:10]}; brightest G {s.g_mag.min():.2f} (M {s.g_mag.min()-mu:.1f}); last {s.g_mag.iloc[-1]:.2f} on {s.date_tcb.iloc[-1][:10]}")

d = rd('decam.csv'); d['mag'] = d.zero_point - 2.5*np.log10(d.difference_counts); d['e'] = 1.0857*d.error/d.difference_counts
for r in d.itertuples(): print(f"DECam {r.night} {r.band}: {r.mag:.2f} +- {r.e:.2f} ({r.difference_counts/r.error:.0f} sigma)")
m = {b: np.average(k.mag, weights=k.e**-2) for b, k in d.groupby('band')}; e = {b: (k.e**-2).sum()**-.5 for b, k in d.groupby('band')}
print(f"r - i = {m['r']-m['i']:.2f} +- {np.hypot(e['r'], e['i']):.2f}; M_r = {m['r']-mu:.1f}")

n = rd('neowise.csv').apply(pd.to_numeric, errors='coerce').dropna(); n = n[np.hypot((n.ra - NRA)*cd, n.dec - NDE)*3600 < 4].sort_values('mjd'); n['v'] = (n.mjd.diff() > 60).cumsum(); W = {}
for b in ('w1', 'w2'):
    rows = []
    for _, k in n.groupby('v'):
        f = 10**(-.4*k[b+'mpro']); c = abs(f - f.median()) < 4*1.4826*abs(f - f.median()).median(); rows.append((k.mjd.mean(), f[c].mean(), f[c].std()/c.sum()**.5, ((k.ra - NRA)*cd*3600).mean(), ((k.dec - NDE)*3600).mean(), .3/len(k)**.5))
    w = pd.DataFrame(rows, columns='mjd f e E N ep'.split()); pre = w[w.mjd < 59550]; m0 = pre.f.mean(); w[['f', 'e']] /= m0; w['mag0'] = -2.5*np.log10(m0); W[b] = w; sc = (pre.f/m0).std()
    print(f"NEOWISE {b}: {len(pre)} quiet visits, scatter {sc:.3f}; after: " + ', '.join(f"{yr(r.mjd):.1f} {r.f:.2f}+-{r.e:.2f}" for r in w[w.mjd > 59550].itertuples()) + f"; last excess {w.f.iloc[-1]-1:.2f} = {(w.f.iloc[-1]-1)/np.hypot(w.e.iloc[-1], sc):.0f} sigma")
w = W['w2']; p = w[w.mjd < 59550]; l = w.iloc[-1]; ex = {b: (W[b].f.iloc[-1]-1)*z*10**(-.4*W[b].mag0.iloc[0]) for b, z in (('w1', 309.54e3), ('w2', 171.79e3))}
print(f"position in Feb 2024 minus quiet mean: E {l.E-p.E.mean():+.1f}, N {l.N-p.N.mean():+.1f} arcsec (quiet scatter {p.E.std():.1f}, {p.N.std():.1f}); supernova is at E {-nuc[0]:+.1f}, N {-nuc[1]:+.1f} from the nucleus")
T = np.arange(250, 2000, 5); bb = lambda l_: 1/(l_**3*(np.exp(14387.77/(l_*T)) - 1)); print(f"excess {ex['w1']:.2f} mJy at 3.4 um, {ex['w2']:.2f} mJy at 4.6 um (nu L_nu {ex['w2']*1e-26*6.517e13*A4:.1e} erg/s); two-band colour temperature about {T[np.argmin(abs(bb(4.6)/bb(3.35) - ex['w2']/ex['w1']))]} K")

x = rd('spherex_apertures.csv'); x['v'] = pd.cut(x.mjd, [60700, 61000, 61200, 61500], labels=['Aug-Oct 2025', 'Feb-Mar 2026', 'Aug-Sep 2026'])
def rob(s): s = s[abs(s - s.median()) < 4*1.4826*abs(s - s.median()).median() + 1e-9]; return s.mean(), s.std()/len(s)**.5
for k, nm in ((0, 'ESO 253-G005'), (1, 'control star')):
    o = []
    for v, t in x[x.source == k].groupby('v', observed=True): a, b = rob(t[t.wavelength_um.between(4.1, 5)].east_arcsec), rob(t[t.wavelength_um.between(3, 3.8)].east_arcsec); o.append(f"{v} {a[0]-b[0]:+.2f}+-{np.hypot(a[1], b[1]):.2f}")
    print(f"SPHEREx {nm}: east position at 4.1-5.0 um minus 3.0-3.8 um (arcsec): " + ', '.join(o))

c = rd('einstein_probe.csv')
for b in ('soft', 'hard'): print(f"Einstein Probe {b}: {c[b+'_counts'].sum()} counts, {c[b+'_background'].sum():.1f} background, Poisson P {poisson.sf(c[b+'_counts'].sum()-1, c[b+'_background'].sum()):.0e}")
rate = (c.soft_counts - c.soft_background).sum()/c.effective_exposure_s.sum(); K = 5.15e10, 2.9e10, 7.8e10     # soft rate per 0.2-2.3 keV flux, median and 16-84% of 51 eRASS:3 sources
print(f"{len(c)} visits, {c.effective_exposure_s.sum()/1e3:.1f} ks effective; flux {rate/K[0]:.1e} ({rate/K[2]:.1e}-{rate/K[1]:.1e}) erg/s/cm2, 0.2-2.3 keV; L {rate/K[0]*A4:.1e} erg/s")
t = rd('erass3_within_15arcmin.csv'); print(f"eRASS:3: nearest entry {t.sep_arcsec.min():.0f} arcsec away; {len(t)} entries within 15 arcmin, 10% are fainter than {t.MLFlux1.quantile(.1):.1e}")
P = rd('xray_events.csv')[['east_arcsec', 'north_arcsec']].values; q = t.iloc[0]; nb = np.array([(q.RA_ICRS - RA)*cd*3600, (q.DE_ICRS - DE)*3600])
def lnl(pos, s):
    gs = lambda p, w: np.exp(-((P - p)**2).sum(1)/2/w**2)/(2*np.pi*w*w); G = [.7*gs(p, s) + .3*gs(p, 3*s) for p in pos]
    f = lambda v: np.exp(v).sum() - np.log(sum(np.exp(a)*k for a, k in zip(v, G)) + np.exp(v[-1])/(np.pi*110**2)).sum()
    return -min((minimize(f, [np.log(20)]*len(pos) + [np.log(b)], method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-4, fatol=1e-4)) for b in (20, 60)), key=lambda r: r.fun).fun
for s_ in (7, 9, 11, 13): a, b, c_ = lnl([np.zeros(2), nb], s_), lnl([nb], s_), lnl([nuc, nb], s_); print(f"position fit, PSF core {s_} arcsec, neighbour included: 2 dlnL source at SN vs no source {2*(a-b):.0f}; SN vs nucleus {2*(a-c_):.0f}; lnL {a:.1f}")

if len(sys.argv) > 1:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import gaussian_filter
    ink, mut, bl, org = '#1f1f1e', '#6b6a66', '#2a78d6', '#eb6834'; plt.rcParams.update({'font.size': 11.5, 'text.color': ink, 'axes.labelcolor': mut, 'xtick.color': mut, 'ytick.color': mut})
    fig = plt.figure(figsize=(10, 9.6), facecolor='white'); gs = fig.add_gridspec(3, 4, height_ratios=[1.12, 1, 1], hspace=.42, wspace=.08, left=.07, right=.98, top=.95, bottom=.05)
    z = dict(zip(('before', 'after', 'diff'), np.loadtxt(os.path.join(H, 'decam_r_stamps.csv'), delimiter=',').reshape(3, 140, 140))); px = .2626; ext = [70*px, -70*px, -70*px, 70*px]
    orient = lambda im: im.T[::-1, ::-1]     # DECam CCD: y runs east, x runs south; show north up, east left
    for j, (k, tt) in enumerate((('before', 'Red light, 2018'), ('after', 'Red light, Sept 2025'), ('diff', 'Difference'))):
        a = fig.add_subplot(gs[0, j]); a.imshow(orient(z[k].astype(float)), origin='lower', extent=ext, cmap='gray_r', vmin=-10 if k != 'diff' else -6, vmax=45 if k != 'diff' else 8); a.set_title(tt, fontsize=11.5, loc='left')
        a.plot(0, 0, 'o', mfc='none', mec=org, ms=17, mew=1.8); a.plot(*nuc, '+', color=bl, ms=11, mew=2); a.set_xticks([]); a.set_yticks([])
    a = fig.add_subplot(gs[0, 3]); h = np.histogram2d(P[:, 1], P[:, 0], bins=np.arange(-60, 61, 4))[0]; a.imshow(gaussian_filter(h, 1.3), origin='lower', extent=[-60, 60, -60, 60], cmap='gray_r'); a.set_xlim(50, -50); a.set_ylim(-50, 50); a.plot(0, 0, 'o', mfc='none', mec=org, ms=17, mew=1.8); a.plot(*nuc, '+', color=bl, ms=11, mew=2); a.plot(*nb, 'x', color=mut, ms=8, mew=2); a.set_xticks([]); a.set_yticks([]); a.set_title('X-rays, late 2024', fontsize=11.5, loc='left')
    a = fig.add_subplot(gs[1, :]); a.plot(yr(g.mjd[g.g_mag.notna()]), s.g_mag, 'o', color=bl, mec='white', ms=7, label='Gaia G'); a.errorbar([2025.747, 2025.774], d[d.band == 'r'].mag, d[d.band == 'r'].e, fmt='s', color=org, mec='white', ms=7, label='DECam r'); a.errorbar([2025.747, 2025.774], d[d.band == 'i'].mag, d[d.band == 'i'].e, fmt='D', color='#1baf7a', mec='white', ms=7, label='DECam i')
    a.set_ylim(22.6, 17.2); a.legend(frameon=False, loc='upper left'); a.set_title('Visible light of the supernova (magnitude)', fontsize=11.5, loc='left'); ax = [a]
    a = fig.add_subplot(gs[2, :]); a.errorbar(yr(w.mjd), w.f, w.e, fmt='o', color=bl, mec='white', ms=7); a.set_title('Infrared, 4.6 µm: galaxy plus supernova (1 = level before the explosion)', fontsize=11.5, loc='left'); ax.append(a)
    for a in ax: a.set_xlim(2013.8, 2026.2); a.axvline(2021.97, color='#9a9992', lw=1, ls='--'); a.grid(axis='y', color='#e6e5e0', lw=.7); a.set_axisbelow(True); a.tick_params(length=0); [a.spines[k].set_visible(False) for k in ('top', 'right', 'left')]
    fig.savefig(sys.argv[1], dpi=125)
