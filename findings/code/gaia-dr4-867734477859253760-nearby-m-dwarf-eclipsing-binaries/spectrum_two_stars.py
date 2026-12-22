# Velocities printed are relative to control star 716101108; add its Gaia velocity, +3.65 km/s, for heliocentric values.
# Needs network: fetches LAMOST DR10 medium-resolution coadds (target obsid 704412199, controls in lamost_controls.csv) into ./lamost/.
# one- vs two-component template fits of LAMOST MRS coadds; template = shifted mean of the best single M-dwarf controls (excluding the star itself)
import gzip,io,numpy as np,pandas as pd
from astropy.io import fits
from scipy.ndimage import uniform_filter1d as uf
from concurrent.futures import ProcessPoolExecutor
c=299792.458; D=4.0
BA=[('COADD_B',4960,5330),('COADD_R',6400,6540),('COADD_R',6580,6780)]
def load(f):
    b=open(f,'rb').read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b; h=fits.open(io.BytesIO(b)); o=[]
    for e,a,z in BA:
        if e not in [x.name for x in h]: return None
        d=h[e].data
        if d is None: return None
        w=np.ravel(d['WAVELENGTH'] if 'WAVELENGTH' in d.names else 10**d['LOGLAM']).astype(float); fl,iv=[np.ravel(d[k]).astype(float) for k in('FLUX','IVAR')]
        g=(iv>0)&np.isfinite(fl)&(fl>0); v=np.arange(np.log(a),np.log(z),D/c); y=np.interp(v,np.log(w[g]),fl[g]); s=np.interp(v,np.log(w[g]),1/np.sqrt(iv[g]))
        m=uf(y,375); y=y/m-1; s=s/m; bad=abs(y)>.6; y[bad]=0; s[bad]=9; o.append((y,s))
    return o
def sh(y,k): return np.roll(y,k)
R=range(-60,61)
def ccf(o,T):
    return np.array([sum(np.sum(y*sh(t,k)/s**2)/np.sqrt(np.sum(sh(t,k)**2/s**2)) for (y,s),t in zip(o,T))/np.sqrt(len(BA)) for k in R])
def two(o,T):
    n=len(o); K=list(R)[::1]; X=[np.concatenate([sh(t,k)/s for (y,s),t in zip(o,T)]) for k in K]; Y=np.concatenate([y/s for y,s in o])
    X=np.array(X); G=X@X.T; b=X@Y; one=b**2/np.diag(G); i=int(np.argmax(np.where(b>0,one,0))); best=(0,)
    for p in range(len(K)):
        for q in range(p+6,len(K)):
            M=np.array([[G[p,p],G[p,q]],[G[p,q],G[q,q]]]); a=np.linalg.solve(M,[b[p],b[q]])
            if a.min()<=0: continue
            g=a@[b[p],b[q]]
            if g>best[0]: best=(g,K[p]*D,K[q]*D,min(a)/max(a))
    chi=(Y@Y-one[i])/len(Y); return K[i]*D,one[i],(best[0]-one[i])/chi/9*9,best[1:],chi
import os,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{HERE}/lamost',exist_ok=True)
def get(o):
    p=f'{HERE}/lamost/{o}.fits'
    if not os.path.exists(p): urllib.request.urlretrieve(f'https://www.lamost.org/dr10/v2.0/medspectrum/fits/{o}',p)
    return p
L=pd.read_csv(f'{HERE}/lamost_controls.csv'); S={r.obsid:load(get(r.obsid)) for r in L.itertuples()}; S={k:v for k,v in S.items() if v}
sn={k:np.median([1/np.median(s) for y,s in v]) for k,v in S.items()}; order=sorted(sn,key=sn.get)[::-1]
tgt=load(get(704412199))
def build(ex):
    T=[y for y,s in S[[o for o in order if o!=ex][0]]]
    for it in range(3):
        A=[]; 
        for k in [o for o in order if o!=ex][:10]:
            cc=ccf(S[k],T); d=list(R)[int(np.argmax(cc))]; A.append([sh(y,-d) for y,s in S[k]])
        T=[np.median([a[j] for a in A],0) for j in range(len(BA))]
    return T
def job(k):
    o=tgt if k=='TARGET' else S[k]; T=build(k)
    if k!='TARGET': # degrade to the target's noise
        rng=np.random.default_rng(int(k)); o=[(y+rng.normal(0,1,len(y))*np.sqrt(np.clip(st**2-s**2,0,None)),np.where(s<5,np.maximum(s,st),9)) for (y,s),(yt,st) in zip(o,tgt)]
    return k,two(o,T)
def synth(sep):
    # equal-pair injection: control degraded to target noise, summed with itself shifted
    k,sp=sep; T=build(k); rng=np.random.default_rng(1); o=[]
    for (y,s),(yt,st) in zip(S[k],tgt): o.append(((y+sh(y,int(sp/D)))/2+rng.normal(0,1,len(y))*np.sqrt(np.clip(st**2-s**2/2,0,None)),np.where(s<5,st,9)))
    return k,sp,two(o,T)
def bands(a):
    k,j=a; o=tgt if k=='TARGET' else S[k]; T=build(k)
    if k!='TARGET':
        rng=np.random.default_rng(int(k)); o=[(y+rng.normal(0,1,len(y))*np.sqrt(np.clip(st**2-s**2,0,None)),np.where(s<5,np.maximum(s,st),9)) for (y,s),(yt,st) in zip(o,tgt)]
    r=two([o[j]],[T[j]]); return k,j,r
if __name__=='__main__':
    print(len(S),'controls; S/N',sorted(int(x) for x in sn.values()))
    with ProcessPoolExecutor(6) as ex:
        A=list(ex.map(job,['TARGET']+order)); B=list(ex.map(synth,[(k,sp) for k in order[:8] for sp in (32,52)]))
    for k,r in A: print(k,'v1=%.0f gain=%.0f two=%s'%(r[0],r[2],tuple(np.round(r[3],2))),'chi2=%.2f'%r[4],'' if k=='TARGET' else 'S/N %.0f'%sn[k])
    print('injected equal pairs:')
    for k,sp,r in B: print(k,sp,'gain=%.0f two=%s'%(r[2],tuple(np.round(r[3],2))))

    with ProcessPoolExecutor(6) as ex:
        AB=list(ex.map(bands,[('TARGET',j) for j in range(3)]+[(k,j) for k in order[:20] if k not in (745611087,589703199) for j in range(3)]))
    for k,j,r in AB[:3]: print('TARGET band',BA[j],'gain %.0f'%r[2],np.round(r[3],2),'chi2 %.2f'%r[4])
    for j in range(3): print('controls band',j,'gain sorted',sorted(int(r[2]) for k,q,r in AB[3:] if q==j)[::-1][:8],'ratios',sorted(round(float(r[3][2]),2) for k,q,r in AB[3:] if q==j)[::-1][:6])
