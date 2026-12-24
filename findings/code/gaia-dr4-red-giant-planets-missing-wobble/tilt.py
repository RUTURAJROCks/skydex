"""Which tilts of the published orbit does Gaia exclude? For each assumed inclination i the orbit size is a0min/sin i. T(i) = best fit over node,
phase and P (+-3 sigma), sense of motion both ways. p(i) = fraction of simulated REAL planets at that tilt (P, K, e, omega drawn from the published
errors, random node and phase, own residuals permuted) that would look at least as absent as the data. Serial, one process.
usage: tilt.py <sample.csv> <out.csv> [grp ...]"""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import sys,zlib,time,numpy as np,pandas as pd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exist as X
D='../'
TILT=np.array([90,80,70,60,50,40,30,20,10,5.]); OM=np.arange(36)*2*np.pi/36
def tilt(st,t,plx,nsim=300,rng=None):
    P,e=t['P'],(t['e'] if np.isfinite(t['e']) else 0.0); om=np.radians(t['om']) if np.isfinite(t['om']) else None
    ke=t['K_err'] if np.isfinite(t['K_err']) else 0.0; ee=t['e_err'] if np.isfinite(t['e_err']) else 0.0; oe=np.radians(t['om_err']) if np.isfinite(t['om_err']) else 0.0
    Pe=min(t['P_err'],0.1*P) if np.isfinite(t['P_err']) else 0.01*P; a=X.a0min(t['K'],P,e,plx)
    sd=np.sqrt(st.d['sig']**2+st.s0**2); z=st.r0/sd*np.sqrt(st.N/st.nu); nT=len(TILT)
    R=np.empty((st.N,1+nT*nsim)); R[:,0]=st.r
    for j,i in enumerate(TILT):
        for k in range(nsim):
            ps=max(P+rng.normal()*Pe,1.); es=float(np.clip(abs(e+rng.normal()*ee),0,.95)); o=(om+rng.normal()*oe) if om is not None else rng.uniform(0,2*np.pi)
            aa=X.a0min(max(t['K']+rng.normal()*ke,0.05*t['K']),ps,es,plx); ii=np.radians(i if rng.uniform()<.5 else 180-i)
            R[:,1+j*nsim+k]=rng.permutation(z)*sd+X.orbit_cols(st.d,ps,es,X.JD_REF+rng.uniform()*ps)@X.ti(aa/np.sin(ii),ii,o,rng.uniform(0,2*np.pi))
    R[:,1:]=st.proj(R[:,1:]); c0=np.sum(st.W[:,None]*R**2,axis=0); best=np.full((nT,1+nsim),np.inf)
    oms=[om] if om is not None else (np.arange(8)*np.pi/4 if e>0.05 else [0.0])
    for o in oms:
        G=[np.concatenate([X.ti(a/np.sin(np.radians(q)),np.radians(q),o,OM) for q in (i,180-i)]) for i in TILT]
        for p in X.periods(P,t['P_err']):
            for ph in X.phases(e):
                M,B=st.MB(p,e,X.JD_REF+ph*p,R)
                for j in range(nT):
                    q=np.einsum('ij,jk,ik->i',G[j],M,G[j]); ix=np.r_[0,1+j*nsim:1+(j+1)*nsim]; c=(q[:,None]-2*G[j]@B[:,ix]).min(0); best[j]=np.minimum(best[j],c)
    out={}
    for j,i in enumerate(TILT):
        ix=np.r_[0,1+j*nsim:1+(j+1)*nsim]; T=st.nu*np.log1p(best[j]/c0[ix]); out[f'T{int(i)}']=T[0]; out[f'p{int(i)}']=(1+(T[1:]>=T[0]).sum())/(1+nsim); out[f'rec{int(i)}']=(T[1:]<=-10).mean(); out[f'Tmed{int(i)}']=np.median(T[1:])
    return out,a
if __name__=='__main__':
    S=pd.read_csv(sys.argv[1],dtype={'source_id':str}); grp=[g for g in sys.argv[3:] if not g.startswith('n=')]; nsim=int([g for g in sys.argv[3:] if g.startswith('n=')][0][2:]) if any(g.startswith('n=') for g in sys.argv[3:]) else 300
    if grp: S=S[S.grp.isin(grp)]
    G=pd.read_csv(D+'data/dr4_gaia_source.csv',dtype={'source_id':str}).set_index('source_id'); S['vr']=S.source_id.map(G.radial_velocity); rows=[]; t0=time.time()
    for r in S.itertuples(index=False):
        t=r._asdict()
        try:
            d=X.prep(t['source_id'],t['vr'] if np.isfinite(t['vr']) else None)
            if len(d['w'])<25: continue
            st=min((X.Star(d,nb) for nb in (5,7,9)),key=lambda s:s.bic0); o,a=tilt(st,t,d['plx'],nsim,np.random.default_rng(zlib.crc32((t['pl_name']+'t').encode())))
            rows.append(dict(pl_name=t['pl_name'],grp=t['grp'],nb=st.nbg,N=st.N,a0min=a,**o))
        except FileNotFoundError: pass
        except Exception as ex: print(t['pl_name'],'ERROR',repr(ex)[:150],flush=True)
        if len(rows)%10==0: print(len(rows),round(time.time()-t0),'s',flush=True); pd.DataFrame(rows).to_csv(sys.argv[2],index=False)
    pd.DataFrame(rows).to_csv(sys.argv[2],index=False); print('done',len(rows),round(time.time()-t0),'s')
