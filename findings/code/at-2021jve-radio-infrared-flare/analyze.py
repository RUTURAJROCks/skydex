"""Rebuilds every number and the figure for AT 2021jve from the CSV files next to this script. No network."""
import os,sys,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); z=lambda f:pd.read_csv(os.path.join(H,f)); r,n,o=z('radio.csv'),z('neowise.csv'),z('ztf_alerts.csv')
n['g']=(n.mjd.diff()>30).cumsum(); v=n.groupby('g').agg(mjd=('mjd','mean'),n=('mjd','size'),w1=('w1mpro','median'),e1=('w1mpro',lambda x:x.std()/len(x)**.5),w2=('w2mpro','median'),e2=('w2mpro',lambda x:x.std()/len(x)**.5)).reset_index(drop=True)
q=v[v.mjd<59200]; print('NEOWISE quiet level: W1 %.3f (visit scatter %.3f)  W2 %.3f (%.3f), %d visits'%(q.w1.median(),q.w1.std(),q.w2.median(),q.w2.std(),len(q)))
k=v.w2.idxmin(); print('W2 brightest %.3f at MJD %.0f: brightening %.2f mag; W1-W2 %.2f -> %.2f; last visit W2 %.3f at %.0f'%(v.w2[k],v.mjd[k],q.w2.median()-v.w2[k],(q.w1-q.w2).median(),v.w1[k]-v.w2[k],v.w2.iloc[-1],v.mjd.iloc[-1]))
late=o[o.phase=='later']; o=o[o.phase=='flare']
print('Later ALeRCE detections (treated as subtraction effects):',late.groupby(['band','sign']).size().to_dict(),'MJD %.0f-%.0f'%(late.mjd.min(),late.mjd.max()))
pl=o[(o.mjd>=59346)&(o.mjd<59411)]; print('Plateau 2021-05-12 to 07-15: g median %.2f (n=%d), r median %.2f (n=%d)'%(pl[pl.band=='g'].magpsf.median(),(pl.band=='g').sum(),pl[pl.band=='r'].magpsf.median(),(pl.band=='r').sum()))
for b in 'gr':
    s=o[o.band==b]; print(b,'first %.1f mag %.2f; brightest %.2f; last %.1f mag %.2f; n=%d'%(s.mjd.iloc[0],s.magpsf.iloc[0],s.magpsf.min(),s.mjd.iloc[-1],s.magpsf.iloc[-1],len(s)))
f=r[r.ghz>1.6].iloc[2]; hi=r[r.survey=='RACS-high'].iloc[0]; lo=r[r.survey=='RACS-low2'].iloc[0]
a=np.log(hi.flux_mjy/lo.flux_mjy)/np.log(hi.ghz/lo.ghz); ea=np.hypot(hi.err_mjy/hi.flux_mjy,lo.err_mjy/lo.flux_mjy)/np.log(hi.ghz/lo.ghz); print('spectral index 0.89-1.66 GHz (not simultaneous) %.2f +- %.2f'%(a,ea))
v3=r[r.survey=='VLASS3.1'].iloc[0]; v4=r[r.survey=='VLASS4.1'].iloc[0]; v2=r[r.survey=='VLASS2.1'].iloc[0]
for x in(v2,v4): print('VLASS3.1 minus %s: %.1f sigma'%(x.survey,(v3.flux_mjy-x.flux_mjy)/np.hypot(v3.err_mjy,x.err_mjy)),'map noise only; %.1f sigma with a 10%% flux-scale error on each'%((v3.flux_mjy-x.flux_mjy)/np.sqrt(v3.err_mjy**2+x.err_mjy**2+(.1*v3.flux_mjy)**2+(.1*x.flux_mjy)**2)))
ga=z('gaia_dr4_epochs.csv')
for b in('g','bp','rp'):
    s=ga[ga.band==b]; md=s.mag.median(); print('Gaia DR4 %s: n=%d MJD %.0f-%.0f (all before the flare) median %.3f robust scatter %.3f median error %.3f'%(b,len(s),s.mjd_approx.min(),s.mjd_approx.max(),md,1.4826*(s.mag-md).abs().median(),s.err.median()),'yearly medians',s.groupby(((s.mjd_approx-56658)/365.25+2014).astype(int)).mag.median().round(2).to_dict())
D=179.27*3.0857e24; K=4*np.pi*D**2; print('IF the PHOTOMETRIC z=0.0406 (2MPZ) holds (179 Mpc): L_1.66GHz=%.1e erg/s/Hz; W2 excess nuLnu=%.1e erg/s'%(K*hi.flux_mjy*1e-26/1.0406,K*171.787e-23*(10**(-.4*v.w2[k])-10**(-.4*q.w2.median()))*2.998e14/4.6))
fig,ax=plt.subplots(3,1,figsize=(8,8),sharex=True)
for b,c in(('g','#2a7f3f'),('r','#b5442e')): s=o[o.band==b]; ax[0].errorbar(s.mjd,s.magpsf,s.sigmapsf,fmt='o',ms=4,color=c,label='ZTF '+b)
ax[0].plot(59319.603,18.15,'s',color='#1f77b4',label='ATLAS cyan (discovery)'); ax[0].plot(late.mjd,late.magpsf,'x',color='#888888',label='later alerts, likely subtraction effects'); ax[0].invert_yaxis(); ax[0].set_ylabel('Difference mag (AB)')
ax[1].errorbar(v.mjd,v.w1,v.e1,fmt='o-',ms=4,color='#6a4fa3',label='NEOWISE W1 (3.4 µm)'); ax[1].errorbar(v.mjd,v.w2,v.e2,fmt='s-',ms=4,color='#d9822b',label='NEOWISE W2 (4.6 µm)'); ax[1].invert_yaxis(); ax[1].set_ylabel('Galaxy mag (Vega)')
for g,c,l in((3.0,'#2963b9','VLASS 3 GHz'),(1.6555,'#b5442e','RACS-high 1.66 GHz'),(1.3675,'#777777','RACS-mid 1.37 GHz'),(.8875,'#2a7f3f','RACS-low 0.89 GHz')):
    s=r[r.ghz==g]; d=s[s.kind=='detection']; u=s[s.kind=='limit']; ax[2].errorbar(d.mjd,d.flux_mjy,d.err_mjy,xerr=[24]*len(d) if g==1.6555 else None,fmt='o',color=c,label=l if len(d) else None); ax[2].plot(u.mjd,3*u.err_mjy,'v',color=c,mfc='none',label=None if len(d) else l)
ax[2].set_ylabel('Flux density (mJy)'); ax[2].set_xlabel('MJD (open triangles: 3-sigma limits)'); ax[2].set_xlim(58050,61400)
for x in ax: x.legend(fontsize=7,loc='upper left'); x.grid(alpha=.25)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv)>1 else 'figure.png',dpi=95)
