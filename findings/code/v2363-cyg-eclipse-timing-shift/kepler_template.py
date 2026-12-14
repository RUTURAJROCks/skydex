import numpy as np,sys; sys.path.insert(0,'code')
from common import *
a=np.load('cache/ktime/12305537.npz')
t,f=a['t'],a['f']; ok=np.isfinite(t+f)&(f>0); t,f=t[ok],f[ok]
# normalise per quarter-ish gaps: divide by running median over 2 d (removes slow trends; > 5 orbits)
blk=np.floor((t-t.min())/10.0)
y=f.copy()
for b in np.unique(blk):
    s=blk==b; y[s]=f[s]/np.median(f[s])
shift=np.zeros_like(t)
for it in range(3):
    X=fourier_design(phase(t-shift)); good=np.ones(len(t),bool)
    for _ in range(3):
        c=np.linalg.lstsq(X[good],y[good],rcond=None)[0]; r=y-X@c; good=abs(r)<5*np.median(abs(r))*1.48
    T=Template(c)
    # 100-d block shifts
    g=np.floor((t+2050)/100); rows=[]
    for b in np.unique(g):
        s=(g==b)&good
        if s.sum()<1200: continue
        dt,_,_,_=fit_shift(t[s],y[s],T,grid=np.linspace(-0.02,0.02,201))
        rows.append([np.median(t[s]),dt,s.sum()])
    rows=np.array(rows); p=np.polyfit(rows[:,0],rows[:,1],2)
    shift=np.polyval(p,t)
    print('iter',it,np.round(rows[:,1]*1440,2))
# final template from data aligned by smooth Kepler drift; template phase zero defined by the mean linear ephemeris
lin=np.polyfit(rows[:,0],rows[:,1],1); shift=np.polyval(p,t)-np.polyval(lin,t)
X=fourier_design(phase(t-shift)); c=np.linalg.lstsq(X[good],y[good],rcond=None)[0]
T=Template(c); ph=np.linspace(0,1,20001); m=T(ph)
i0=np.argmin(np.where(np.abs(((ph+0.25)%1)-0.25)<0.1,m,9)); i1=np.argmin(np.where(np.abs(ph-0.5)<0.1,m,9))
print('template minima phases',ph[i0],ph[i1],'depths',1-m[i0],1-m[i1],'maxima',m[(ph>0.2)&(ph<0.3)].max(),m[(ph>0.7)&(ph<0.8)].max())
np.savez('data/kepler_template.npz',c=c,minph=[ph[i0],ph[i1]])
