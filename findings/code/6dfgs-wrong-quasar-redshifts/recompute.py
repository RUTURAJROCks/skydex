"""Recompute the redshifts from the archived 6dF spectra (spectra/*.csv). Needs numpy and pandas only. No network.
Per spectrograph arm the model is C(l)*[4th-order polynomial + a*t(l/(1+z))], a >= 0: 6dF has no flux calibration, so the continuum is free.
t = quasar template / its own continuum - 1 (templates.csv: Selsing et al. 2016 composite, SDSS DR2 quasar templates 29-32).
Output: blind best redshift, and by how much chi-square is better at the new than at the published redshift ("gain")."""
import pathlib, numpy as np, pandas as pd
H=pathlib.Path(__file__).parent; DL=5e-4; L0=np.log(3850.); N=int((np.log(7700.)-L0)/DL)+1; LG=L0+DL*np.arange(N); W=np.exp(LG)
MASK=[(5555,5602),(5880,5905),(6284,6316),(6354,6374),(6862,6950),(7160,7340),(7585,7700),(4351,4366),(5454,5468)]
T=pd.read_csv(H/'templates.csv'); TP={n:(g.lnw.values,g.t.values) for n,g in T.groupby('template')}
def arms(p):
    d=pd.read_csv(p); out=[]
    for a in 'VR':
        x=d[d.arm==a]
        if len(x)<200: continue
        w,f,e=x.wave.values,x.counts.values,x.err.values; med=np.array([np.median(f[max(0,i-3):i+4]) for i in range(len(f))]); f=np.where(np.abs(f-med)>6*e+.5*np.abs(med),med,f)
        g=np.interp(W,w,f); s=np.interp(W,w,e); ok=(W>w[0]+(70 if a=='R' else 20))&(W<w[-1]-20)&(s>0)
        for lo,hi in MASK: ok&=~((W>=lo)&(W<=hi))
        if ok.sum()<150 or np.median((g/s)[ok])<.7: continue
        q=np.linspace(-1,1,N); c=np.polynomial.chebyshev.chebval(q,np.polynomial.chebyshev.chebfit(q[ok],g[ok],4)); c=np.maximum(c,.15*np.median(np.abs(g[ok])))
        s=np.sqrt((s/c)**2+.02**2); y=g/c-1; ok&=(s<1); r=np.polynomial.chebyshev.chebvander(q,4)*np.where(ok,1/s,0)[:,None]; Q,_=np.linalg.qr(r); wt=np.where(ok,1/s,0); b=y*wt; out.append((wt,Q,b-Q@(Q.T@b)))
    return out
def drop(A,z):
    best=0.; n=sum((a[0]>0).sum() for a in A)
    for lw,t in TP.values():
        l=LG-np.log1p(z); m=np.interp(l,lw,t,left=0,right=0); cov=sum(((a[0]>0)&(l>lw[0])&(l<lw[-1])).sum() for a in A)
        if cov<.45*n: continue
        nu=de=0.
        for wt,Q,b in A: g=m*wt; g=g-Q@(Q.T@g); nu+=g@b; de+=g@g
        if de>1e-6 and nu>0: best=max(best,nu*nu/de)
    return best
if __name__=='__main__':
    t=pd.read_csv(H/'objects.csv'); zs=np.expm1(np.arange(.02,np.log(4.6),.001)); R=[]
    for x in t.itertuples():
        A=arms(H/'spectra'/f'{x.targetname}.csv'); c=np.array([drop(A,z) for z in zs]); near=lambda z:c[np.abs(np.log1p(zs)-np.log1p(z))<.006].max(initial=0); b=zs[c.argmax()]
        R.append(dict(targetname=x.targetname,status=x.status.split(':')[0],z_published=x.z_published,z_new=x.z_new,z_blind=round(b,3),drop_published=round(near(x.z_published)),drop_new=round(near(x.z_new)),gain=round(near(x.z_new)-near(x.z_published)),blind_ok=bool(abs(np.log((1+b)/(1+x.z_new)))<.02)))
    r=pd.DataFrame(R); r.to_csv(H/'recomputed.csv',index=False); print(r.to_string()); print('blind redshift equals the new one:',int(r.blind_ok.sum()),'of',len(r),'| gain > 0:',int((r.gain>0).sum()))
