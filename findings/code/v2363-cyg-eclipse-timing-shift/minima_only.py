# Robustness: shifts using only data within +-0.08 phase of each minimum (reduces O'Connell/spot-maximum leverage)
import numpy as np,pandas as pd,sys,glob; sys.path.insert(0,'code'); from common import *
tp=np.load('data/kepler_template.npz'); T=Template(tp['c'])
win=lambda ph: (np.minimum(ph,1-ph)<0.08)|(abs(ph-0.5)<0.08)
C='cache/ktime/'
out=[]
for fn in sorted(glob.glob(C+'12305537-*.npz')):
    a=np.load(fn); sec=int(fn.split('-')[-1][:-4]); t=a['t']; y=a['f']/np.nanmedian(a['f']); s=(a['q']==0)&np.isfinite(y)
    full=fit_shift(t[s],y[s],T)[0]*1440; mo=fit_shift(t[s],y[s],T,window=win)[0]*1440
    # primary-only and secondary-only
    pw=lambda ph: np.minimum(ph,1-ph)<0.08; sw=lambda ph: abs(ph-0.5)<0.08
    p=fit_shift(t[s],y[s],T,window=pw)[0]*1440; q=fit_shift(t[s],y[s],T,window=sw)[0]*1440
    out.append(dict(set=f'S{sec}',full=full,minima=mo,primary=p,secondary=q)); print(out[-1],flush=True)
z=pd.read_csv('data/ztf.csv'); z=z[z.catflags==0]; z['btjd']=hjdutc_to_btjd(z.hjd.values); z['yr']=np.floor(2000+(z.btjd+2457000-2451544.5)/365.25)
for yr,d in z.groupby('yr'):
    y=10**(-0.4*(d.mag.values-d.mag.median())); t=d.btjd.values
    out.append(dict(set=f'ZTF{int(yr)}',full=fit_shift(t,y,T,trend=False)[0]*1440,minima=fit_shift(t,y,T,trend=False,window=win)[0]*1440,primary=np.nan,secondary=np.nan)); print(out[-1],flush=True)
pd.DataFrame(out).to_csv('data/minima_only_check.csv',index=False)
