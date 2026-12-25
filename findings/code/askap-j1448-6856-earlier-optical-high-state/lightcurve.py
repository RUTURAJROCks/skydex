"""Archival optical light curve of ASKAP J1448-6856: Gaia DR4, NSC DR2 (DECam), SkyMapper DR4."""
import pandas as pd,numpy as np,os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
g=pd.read_csv(D+'EPOCH_PHOTOMETRY_J1448.csv'); nb=pd.read_csv(D+'EPOCH_PHOTOMETRY_J1448nb.csv'); n=pd.read_csv(D+'nsc_dr2_meas.csv')
yr=lambda mjd:2000+(np.asarray(mjd,float)-51544.5)/365.25; gm=g.g_obs_time+55197-0.0
print('Gaia'); print(pd.DataFrame(dict(mjd=gm.round(2),G=g.g_mag.round(2),err=(1.0857/g.g_flux_over_error).round(3))).to_string()); print('NSC'); print(n[['mjd','filter','mag_auto','magerr_auto']].round(2).to_string())
nbm=nb.g_obs_time.dropna()+55197; print('Gaia scans of the star 3.5 arcsec away: before 2017-12-19:',(nbm<58106).sum(),' 2019:',(nbm>58484).sum())
S=[l.split() for l in open(D+'smss_depths.txt') if 'limit' in l]
fig,ax=plt.subplots(figsize=(9.5,4.6))
ax.errorbar(yr(gm),g.g_mag,fmt='o',c='#c1121f',ms=6,label='Gaia DR4, G (new here)',zorder=5)
col={'g':'#2a9d8f','r':'#e07a1f','i':'#7b2cbf','z':'#6c757d','VR':'#1d3f8f'}
for f,c in col.items():
    q=n[n['filter']==f]; ax.errorbar(yr(q.mjd),q.mag_auto,yerr=q.magerr_auto,fmt='s',c=c,ms=5,label=f'DECam, {f}')
from datetime import date
first=True
for l in S:
    y=date.fromisoformat(l[0]); t=y.year+(y.timetuple().tm_yday-1)/365.25; lim=float(l[l.index('limit')+1]); mag=l[-1] if 'mag' in l else None
    if l[2]!='g': continue
    if mag: ax.plot(t,float(mag),'^',c=col['g'],ms=7,label='SkyMapper, g' if first else None); first=False
    else: ax.annotate('',(t,lim+.55),(t,lim),arrowprops=dict(arrowstyle='->',color=col['g'],lw=1.2))
ax.axvline(2018+119/365.25,c='k',ls=':',lw=1); ax.text(2018+112/365.25,23.25,'30 Apr 2018',ha='right',fontsize=8.5)
ax.set(ylim=(23.4,17.3),xlim=(2015,2019.7),ylabel='Magnitude',title='ASKAP J1448−6856 was bright before the published start of its bright state'); ax.set_xticks(range(2015,2020)); ax.legend(fontsize=8,loc='upper left',ncol=2); plt.tight_layout(); plt.savefig('lightcurve.png',dpi=130)
