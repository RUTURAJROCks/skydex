import numpy as np,pandas as pd,sys,glob,json; sys.path.insert(0,'code')
from common import *
tp=np.load('data/kepler_template.npz'); T=Template(tp['c'])
C='cache/ktime/'
rows=[]
def add(src,band,label,t,y,w=None,nb=150,trend=True,note=''):
    ok=np.isfinite(t+y); t,y=t[ok],y[ok]; w=None if w is None else w[ok]
    dt,e,bs=bootstrap(t,y,T,nb=nb,w=w,trend=trend)
    # half-period alternative: chi2 difference tells whether primary/secondary are distinguished
    c1=fit_shift(t,y,T,w=w,trend=trend,grid=np.linspace(dt-0.005,dt+0.005,41))[1]
    c2=fit_shift(t,y,T,w=w,trend=trend,grid=np.linspace(dt+P0/2-0.005,dt+P0/2+0.005,41))[1]
    _,chi,b,_=fit_shift(t,y,T,w=w,trend=trend,grid=np.linspace(dt-0.005,dt+0.005,41))
    rows.append(dict(source=src,band=band,label=label,btjd=np.median(t),n=len(t),dt_min=dt*1440,err_min=e*1440,
        amp_scale=b[1],dchi2_halfP=(c2-c1)/(chi/len(t)) ,note=note))
    print(rows[-1],flush=True)
def clip(t,y):
    X=fourier_design(phase(t),12); g=np.isfinite(y)
    for _ in range(3):
        c=np.linalg.lstsq(X[g],y[g],rcond=None)[0]; r=y-X@c; s=1.48*np.median(abs(r[g])); g&=abs(r)<5*s
    return g
# Kepler 100-d blocks
a=np.load(C+'12305537.npz'); t,f=a['t'],a['f']; ok=np.isfinite(t+f)&(f>0); t,f=t[ok],f[ok]
blk=np.floor((t-t.min())/10.0); y=f.copy()
for b in np.unique(blk): s=blk==b; y[s]=f[s]/np.median(f[s])
g=np.floor((t+2050)/100)
for b in np.unique(g):
    s=g==b
    if s.sum()<1200: continue
    k=clip(t[s],y[s]); add('Kepler','Kp',f'K{int(b)}',t[s][k],y[s][k],nb=60,trend=False)
# TESS SPOC 2-min (PDCSAP 'f')
for fn in sorted(glob.glob(C+'12305537-*.npz')):
    a=np.load(fn); sec=int(fn.split('-')[-1][:-4]); t=a['t']; y=a['f']/np.nanmedian(a['f']); s=(a['q']==0)&np.isfinite(y)
    k=clip(t[s],y[s]); add('TESS-SPOC','T',f'S{sec}',t[s][k],y[s][k],nb=60,note='PDCSAP 2-min')
# QLP FFI (S15, S74, S75)
for fn in sorted(glob.glob('data/qlp_*.npz')):
    a=np.load(fn); sec=int(fn[-6:-4]); t=a['t']; y=a['f']/np.nanmedian(a['f']); s=(a['q']==0)&np.isfinite(y)
    k=clip(t[s],y[s]); add('TESS-QLP','T',f'S{sec}',t[s][k],y[s][k],nb=100,note='QLP SAP FFI')
# ZTF g (HJD_UTC -> BJD_TDB)
z=pd.read_csv('data/ztf.csv'); z=z[(z.catflags==0)]
z['btjd']=hjdutc_to_btjd(z.hjd.values); z['corr_s']=(z.btjd+2457000-z.hjd)*86400
print('ZTF BJD_TDB-HJD_UTC [s]:',z.corr_s.min(),z.corr_s.max())
z['yr']=np.floor((z.btjd+2457000-2451544.5)/365.25+2000).astype(int)
for yr,d in z.groupby('yr'):
    y=10**(-0.4*(d.mag.values-d.mag.median())); t=d.btjd.values; k=clip(t,y)
    add('ZTF','g',str(yr),t[k],y[k],w=1/d.magerr.values[k]**2,nb=200,trend=False)
# ASAS-SN V (HJD_UTC)
s=pd.read_csv('data/asassn_v.csv'); s['btjd']=hjdutc_to_btjd(s.hjd.values)
for lab,sel in [('2014-15',s.btjd<1450),('2016-17',s.btjd>=1450)]:
    d=s[sel]; y=10**(-0.4*(d.mag.values-d.mag.median())); t=d.btjd.values; k=clip(t,y)
    add('ASAS-SN','V',lab,t[k],y[k],nb=300,trend=False)
# SuperWASP DR1 (HJD, assumed UTC)
w=pd.read_csv('data/wasp.csv'); w.columns=['hjd','cam','mag','err']
w=w[(w.err<0.05)]; w['btjd']=hjdutc_to_btjd(w.hjd.values)
w['yr']=np.floor((w.hjd-2451544.5)/365.25+2000).astype(int)
for yr,d in w.groupby('yr'):
    d=d.copy(); d['m']=d.mag-d.groupby('cam').mag.transform('median')
    y=10**(-0.4*d.m.values); t=d.btjd.values; k=clip(t,y)
    if k.sum()<200: continue
    add('SuperWASP','WASP',str(yr),t[k],y[k],w=1/np.maximum(d.err.values[k],0.005)**2,nb=100,trend=False)
pd.DataFrame(rows).to_csv('data/shifts_lc.csv',index=False)
