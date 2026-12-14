import numpy as np,pandas as pd,sys,pickle; sys.path.insert(0,'code')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.argv=['x']; exec(open('code/fit_final.py').read().split("tab=[]")[0])  # reuse data + fitted models M
yr=lambda b: 2000+(b+2457000-2451544.5)/365.25
tg=np.linspace(-10.2,8.2,3000); bt=1000+tg*365.25; one_g=np.ones_like(tg)
def curve(name):
    v=M[name]; q=v['q']; b=v['b']
    if name=='quadratic': B=[one_g,tg,tg**2]
    elif name=='sine': P=v['P']; B=[one_g,tg,np.sin(2*np.pi*tg/P),np.cos(2*np.pi*tg/P)]
    elif name.startswith('piecewise'): B=[one_g,tg]+[np.maximum(tg-x,0) for x in q]
    else: B=[one_g,tg,kep(tg,*q)]
    return np.column_stack(B)@b
tab=pd.read_csv("model_comparison.csv")
d=pd.read_csv("oc_all.csv")
fig,(ax,ax2)=plt.subplots(2,1,figsize=(10,7.5),sharex=True,gridspec_kw=dict(height_ratios=[3,1.3]))
sty={'Kepler':('#1f77b4','o'),'TESS-SPOC':('#d62728','s'),'TESS-QLP':('#ff9896','s'),'ZTF':('#2ca02c','D'),'ASAS-SN':('#9467bd','^'),'SuperWASP':('#8c564b','v'),'ground ToM':('#111111','*')}
for src,(c,m) in sty.items():
    x=d[d.source==src]; ax.errorbar(yr(x.btjd),x.oc_min,yerr=x.err_min,fmt=m,color=c,ms=6 if m!='*' else 9,label=f'{src} ({len(x)})',capsize=2,lw=1,zorder=3)
# Gaia EB-model epochs (not fitted)
for yy_,o,lab in [(2016.1,[19.99,27.85],'Gaia DR3 EB model (not fitted)'),(2017.4,[31.57,34.72],'Gaia DR4 EB model (not fitted)')]:
    ax.plot([yy_]*2,o,'o',mfc='none',mec='0.4',ms=8,label=lab)
cols={'quadratic':'0.6','sine':'#bcbd22','piecewise-linear(3 breaks)':'#17becf','ltte(P3<=30yr)':'#e377c2','ltte(P3<=60yr)':'#7f7f7f'}
for k,c in cols.items():
    ax.plot(yr(bt),curve(k),color=c,lw=1.6,ls='-' if 'ltte' in k or 'piece' in k else '--',label=f"{k}  dBIC={tab.set_index('model').dBIC[k]:.0f}",zorder=2)
ax.set_ylabel('O-C (min)  vs  BJD_TDB 2457000-2046.346516 + 0.361815 E'); ax.legend(fontsize=7.5,ncol=2,loc='upper left'); ax.grid(alpha=.3)
ax.set_title('V2363 Cyg = KIC 12305537: whole-orbit template shifts and ground minima, 2002-2025')
for k,c in [('piecewise-linear(3 breaks)','#17becf'),('ltte(P3<=30yr)','#e377c2')]:
    r=M[k]['res']; ax2.errorbar(yr(t)+(0.05 if 'ltte' in k else 0),r,yerr=s,fmt='o',ms=3,color=c,label=f'residuals: {k}',capsize=1)
ax2.axhline(0,color='k',lw=.8); ax2.set_ylabel('resid (min)'); ax2.set_xlabel('year'); ax2.legend(fontsize=7.5); ax2.grid(alpha=.3); ax2.set_ylim(-12,12)
plt.tight_layout(); plt.savefig('oc.png',dpi=130)
# zoom figure for 2013-2026
ax.set_xlim(2012.5,2026); fig.savefig('oc_zoom.png',dpi=110)
# Test of the web-catalogue 5.6-yr LTTE: add a fixed-period (2044.3 d) sinusoid to the best piecewise model and get amplitude limit
P=2044.343/365.25; q=M['piecewise-linear(3 breaks)']['q']
B=[one,tt]+[np.maximum(tt-x,0) for x in q]+[np.sin(2*np.pi*tt/P),np.cos(2*np.pi*tt/P)]
L,b,r=solve(B,M['piecewise-linear(3 breaks)']['jit'],1.0)
X=np.column_stack(B); v=s**2+M['piecewise-linear(3 breaks)']['jit']**2+np.where(istom,1.0,0); C=np.linalg.inv((X/v[:,None]).T@X)
amp=np.hypot(b[-2],b[-1]); ea=np.sqrt(C[-2,-2]+C[-1,-1])/np.sqrt(2)
print(f'5.6-yr sinusoid on top of piecewise model: amplitude {amp:.2f} +- {ea:.2f} min (UFRN catalogue a12sini=1.95 au -> 16.2 min x sqrt(1-e^2cos^2w)=~11.5 min semi-amplitude)')
# same on top of LTTE(P<=30)
