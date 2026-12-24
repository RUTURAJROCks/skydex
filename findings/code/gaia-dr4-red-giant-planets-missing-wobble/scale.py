"""What fraction s of the published RV amplitude K can be orbital motion? Posterior of s (flat prior 0-3), isotropic tilt, free phase,
published errors of P, e, omega; K itself fixed (s carries it). usage: scale.py <sample.csv> <out.csv> [grp ...]"""
import sys,os,zlib,numpy as np,pandas as pd
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("VECLIB_MAXIMUM_THREADS","1")
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exist as X
from multiprocessing import Pool
D='../'
SG=np.linspace(0,3,61)
def curve(st,t,plx,ndraw=30,nph=24,seed=3):
    rng=np.random.default_rng(seed); r=st.r[:,None]; c0=float(np.sum(st.W*st.r**2)); tot=np.zeros(len(SG)); f=lambda v,s: v+(rng.normal()*s if np.isfinite(s) else 0.)
    for k in range(ndraw):
        P=max(f(t['P'],min(t['P_err'],0.1*t['P']) if np.isfinite(t['P_err']) else 0.01*t['P']),1.); e0=t['e'] if np.isfinite(t['e']) else 0.
        e=float(np.clip(abs(f(e0,t['e_err'] if np.isfinite(t['e_err']) else 0.)),0,0.95)); om=np.radians(f(t['om'],t['om_err'])) if np.isfinite(t['om']) else rng.uniform(0,2*np.pi)
        T=X.unit_ti(om)*X.a0min(t['K'],P,e,plx); n=nph if e<0.5 else 2*nph; p0=rng.uniform()
        for j in range(n):
            M,B=st.MB(P,e,X.JD_REF+(p0+j/n)*P,r); q=np.einsum('ij,jk,ik->i',T,M,T); b=(T@B)[:,0]
            c=(SG[:,None]**2*q[None,:]-2*SG[:,None]*b[None,:])/c0
            tot+=np.exp(-0.5*st.nu*np.log1p(c)).mean(axis=1)/n
    return tot/ndraw
def summ(L):
    p=L/np.trapezoid(L,SG); c=np.concatenate([[0],np.cumsum(0.5*(p[1:]+p[:-1])*np.diff(SG))]); q=lambda x: float(np.interp(x,c,SG)); return q(.5),q(.16),q(.84),q(.95),float(SG[np.argmax(L)])
def work(t):
    try:
        vr=t.get('vr'); d=X.prep(t['source_id'],vr if vr is not None and np.isfinite(vr) else None)
        if len(d['w'])<25: return dict(pl_name=t['pl_name'],status='few')
        S=[X.Star(d,nb) for nb in (5,7,9)]; k=int(np.argmin([s.bic0 for s in S])); L=curve(S[k],t,d['plx'])
        o=dict(pl_name=t['pl_name'],status='ok',nb=S[k].nbg); o.update(dict(zip(('s50','s16','s84','s95','smode'),summ(L)))); o.update({f'L{i}':v for i,v in enumerate(L)}); return o
    except Exception as ex: return dict(pl_name=t['pl_name'],status='error '+repr(ex)[:120])
if __name__=='__main__':
    S=pd.read_csv(sys.argv[1],dtype={'source_id':str})
    if len(sys.argv)>3: S=S[S.grp.isin(sys.argv[3:])]
    G=pd.read_csv(D+'data/dr4_gaia_source.csv',dtype={'source_id':str}).set_index('source_id'); S['vr']=S.source_id.map(G.radial_velocity)
    R=[work(r._asdict()) for r in S.itertuples(index=False)]
    R=pd.DataFrame(R); R.to_csv(sys.argv[2],index=False); print(R.status.value_counts().to_dict())
