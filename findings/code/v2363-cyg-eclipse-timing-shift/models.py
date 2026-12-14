import numpy as np,pandas as pd,sys; sys.path.insert(0,'code'); from common import *
from scipy.optimize import least_squares, minimize
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
tp=np.load('data/kepler_template.npz'); mp=tp['minph']
lc=pd.read_csv('data/shifts_lc.csv')
lc['oc_min']=lc.dt_min; lc['kind']='lightcurve'
# ground minima
g=pd.read_csv('data/ground_minima_varastro.csv'); g['btjd']=hjdutc_to_btjd(g.hjd.values)
rows=[]
for r in g.itertuples():
    best=None
    for m in mp:
        E=np.round((r.btjd-T0-m*P0)/P0); oc=(r.btjd-(T0+(E+m)*P0))*1440
        if best is None or abs(oc)<abs(best[0]): best=(oc,'near-ph%.3f'%m)
    nd=len(str(r.hjd).split('.')[1])
    e=r.err_d*1440 if np.isfinite(r.err_d) else (1.44 if nd>=4 else 2.9)   # undeclared: 0.001 d if 4 decimals, 0.002 d if 3
    rows.append(dict(source='ground ToM',band=r.band,label=f'{r.observer} {r.type}',btjd=r.btjd,n=1,oc_min=best[0],err_min=e,note=f'{r.publication}; HJD {r.hjd}; matched {best[1]}',kind='ToM'))
gm=pd.DataFrame(rows)
d=pd.concat([lc,gm],ignore_index=True)
d['year']=2000+(d.btjd+2457000-2451544.5)/365.25
d['E']=(d.btjd-T0)/P0
# Average co-temporal ToMs (same night) into one point; keep both in table
d=d.sort_values('btjd').reset_index(drop=True)
d.to_csv('oc_all.csv',index=False)
# Use set: all light-curve points + ground ToMs (nightly averaged); exclude 2002 3-decimal ToM? keep, flagged
grp=[]; 
tom=d[d.kind=='ToM'].copy(); tom['night']=np.round(tom.btjd).astype(int)
for n,x in tom.groupby('night'):
    w=1/x.err_min**2; grp.append(dict(source='ground ToM',label=';'.join(x.label),btjd=x.btjd.mean(),oc_min=np.sum(w*x.oc_min)/w.sum(),err_min=max(1/np.sqrt(w.sum()),x.err_min.min()),kind='ToM',n=len(x)))
fitset=pd.concat([d[d.kind=='lightcurve'],pd.DataFrame(grp)],ignore_index=True).sort_values('btjd').reset_index(drop=True)
fitset['year']=2000+(fitset.btjd+2457000-2451544.5)/365.25
fitset.to_csv('oc_fitset.csv',index=False)
t=fitset.btjd.values; y=fitset.oc_min.values; s=fitset.err_min.values
istom=(fitset.kind=='ToM').values
tt=(t-1000)/365.25  # years from BTJD 1000 (~2018.4)
def nll(res,sig,jit,jt):
    v=sig**2+jit**2+np.where(istom,jt**2,0)
    return 0.5*np.sum(res**2/v+np.log(2*np.pi*v))
def ltte(par,tt):
    P,tp_,e,w,A=par
    M=2*np.pi*(tt-tp_)/P; Ecc=M.copy()
    for _ in range(50): Ecc=Ecc-(Ecc-e*np.sin(Ecc)-M)/(1-e*np.cos(Ecc))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(Ecc/2),np.sqrt(1-e)*np.cos(Ecc/2))
    return A*((1-e**2)/(1+e*np.cos(nu))*np.sin(nu+w)+e*np.sin(w))
def model(name,p,tt):
    if name=='linear': return p[0]+p[1]*tt
    if name=='quadratic': return p[0]+p[1]*tt+p[2]*tt**2
    if name=='sine': return p[0]+p[1]*tt+p[4]*np.sin(2*np.pi*(tt-p[3])/p[2])
    if name=='quad+sine': return p[0]+p[1]*tt+p[2]*tt**2+p[5]*np.sin(2*np.pi*(tt-p[4])/p[3])
    if name=='ltte': return p[0]+p[1]*tt+ltte([p[2],p[3],np.clip(p[4],0,0.95),p[5],p[6]],tt)
    if name=='quad+ltte': return p[0]+p[1]*tt+p[2]*tt**2+ltte([p[3],p[4],np.clip(p[5],0,0.95),p[6],p[7]],tt)
def fit(name,starts,mask=None):
    m=np.ones(len(t),bool) if mask is None else mask
    best=None
    for p0 in starts:
        f=lambda q: nll(y[m]-model(name,q[:-2],tt[m]),s[m],abs(q[-2]),abs(q[-1]))
        r=minimize(f,np.r_[p0,1.0,2.0],method='Nelder-Mead',options=dict(maxiter=40000,maxfev=40000,xatol=1e-7,fatol=1e-8))
        r=minimize(f,r.x,method='Nelder-Mead',options=dict(maxiter=40000,maxfev=40000,xatol=1e-8,fatol=1e-9))
        if best is None or r.fun<best.fun: best=r
    k=len(best.x); n=m.sum()
    return dict(model=name,params=best.x,nll=best.fun,k=k,n=n,BIC=2*best.fun+k*np.log(n),AIC=2*best.fun+2*k,
                jit=abs(best.x[-2]),jit_tom=abs(best.x[-1]),chi2_raw=np.sum((y[m]-model(name,best.x[:-2],tt[m]))**2/s[m]**2))
res={}
res['linear']=fit('linear',[[0,5]])
res['quadratic']=fit('quadratic',[[30,10,1],[0,5,0]])
st=[[30,8,P,0,A] for P in [5,8,12,16,20,30] for A in [10,30,60]]+[[30,8,P,ph,30] for P in [10,15] for ph in [-5,0,5]]
res['sine']=fit('sine',st)
res['quad+sine']=fit('quad+sine',[[30,8,0,P,0,A] for P in [5,8,12] for A in [10,30]])
lst=[]
for P in [5.6,8,12,16,25]:
    for e in [0.1,0.5,0.8]:
        for w in [0,1.5,3,4.5]:
            for tp_ in [-8,-4,0,4]:
                lst.append([30,8,P,tp_,e,w,40])
import random; random.seed(1); lst=random.sample(lst,100)+[[30,8,12,0,0.3,1.5,40]]
res['ltte']=fit('ltte',lst)
for k,v in res.items():
    print(f"{k:10s} k={v['k']} n={v['n']} -2lnL={2*v['nll']:.1f} BIC={v['BIC']:.1f} AIC={v['AIC']:.1f} jit={v['jit']:.2f} jitToM={v['jit_tom']:.2f} raw-chi2={v['chi2_raw']:.0f} p={np.round(v['params'][:-2],4)}")
import pickle; pickle.dump(dict(res=res,fitset=fitset),open('data/models.pkl','wb'))
