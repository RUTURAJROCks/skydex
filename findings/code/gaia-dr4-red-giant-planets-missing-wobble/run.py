"""Run the 'does it move' test. usage: run.py <sample.csv> <out.csv> [grp ...]"""
import sys,os,time,zlib,numpy as np,pandas as pd
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("VECLIB_MAXIMUM_THREADS","1")
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exist as X
from multiprocessing import Pool
D='../'
def inject(st,P,e,om,a,n,rng):
    """n simulated data sets (projected): permuted own residuals + a real orbit with random tilt, node, phase."""
    z=st.r0/np.sqrt(st.d['sig']**2+st.s0**2); z=z*np.sqrt(st.N/st.nu); sd=np.sqrt(st.d['sig']**2+st.s0**2)
    R0=np.empty((st.N,n)); R1=np.empty((st.N,n))
    for k in range(n):
        eps=rng.permutation(z)*sd; i=np.arccos(rng.uniform(-0.99863,0.99863)); o=om if om is not None else rng.uniform(0,2*np.pi)
        s=X.orbit_cols(st.d,P,e,X.JD_REF+rng.uniform()*P)@X.ti(a/np.sin(i),i,o,rng.uniform(0,2*np.pi))
        R0[:,k]=eps; R1[:,k]=eps+s
    return st.proj(R0),st.proj(R1)
def work(t):
    try:
        t0=time.time(); vr=t.get('vr'); d=X.prep(t['source_id'],vr if vr is not None and np.isfinite(vr) else None)
        N=len(d['w'])
        if N<25: return dict(pl_name=t['pl_name'],status=f'too few transits {N}',N=N)
        P,e=t['P'],(t['e'] if np.isfinite(t['e']) else 0.0); om=np.radians(t['om']) if np.isfinite(t['om']) else None
        if e<0.02 and om is None: om=0.0
        plx=d['plx']; a=X.a0min(t['K'],P,e,plx); ke=t['K_err'] if np.isfinite(t['K_err']) else 0.0; alo=a*max(1-2*ke/t['K'],0.3)
        o=dict(pl_name=t['pl_name'],source_id=t['source_id'],status='ok',N=N,nclip=d['nclip'],plx=plx,a0min=a,alo=alo,medsig=float(np.median(d['sig'])),span=float(np.ptp(d['jd'])/365.25),
               ncyc=float(np.ptp(d['jd'])/P))
        rng=np.random.default_rng(zlib.crc32(t['pl_name'].encode()))
        for nb in (5,7,9):
            st=X.Star(d,nb); T,_,_,arg,S=X.scan(st,P,t['P_err'],e,om,a); Tl,_,_,_,Sl=X.scan(st,P,t['P_err'],e,om,alo,want=False)
            bf=X.bayes(st,dict(P=P,P_err=t['P_err'],e=t['e'],e_err=t['e_err'],om=t['om'],om_err=t['om_err'],K=t['K'],K_err=ke,plx=plx),ndraw=t.get('ndraw',40))[0]
            p,ph,om_,inc,node=arg[0]
            o.update({f'T{nb}':T[0],f'Tlo{nb}':Tl[0],f'S{nb}':S,f'Slo{nb}':Sl,f'lnBF{nb}':bf,f'jit{nb}':st.s0,f'bic{nb}':st.bic0,f'bP{nb}':p,f'bph{nb}':ph,f'binc{nb}':np.degrees(inc)})
            ns=t.get('nsim',300)
            if ns:
                R0,R1=inject(st,P,e,om,alo,ns,rng)
                T1=X.scan(st,P,t['P_err'],e,om,alo,R=R1,want=False)[0]; T0=X.scan(st,P,t['P_err'],e,om,alo,R=R0,want=False)[0]
                o.update({f'pfa{nb}':float((T1>=Tl[0]).mean()),f'T1p99_{nb}':float(np.quantile(T1,0.99)),f'T0med{nb}':float(np.median(T0)),f'T0lo{nb}':float(np.quantile(T0,0.05)),f'T0hi{nb}':float(np.quantile(T0,0.95)),f'pow{nb}':float((T0>=16).mean())})
        o['sec']=time.time()-t0
        return o
    except FileNotFoundError: return dict(pl_name=t['pl_name'],source_id=t['source_id'],status='no epochs')
    except Exception as ex: return dict(pl_name=t['pl_name'],source_id=t['source_id'],status='error '+repr(ex)[:150])
if __name__=='__main__':
    S=pd.read_csv(sys.argv[1],dtype={'source_id':str}); 
    if len(sys.argv)>3: S=S[S.grp.isin(sys.argv[3:])]
    G=pd.read_csv(D+'data/dr4_gaia_source.csv',dtype={'source_id':str}).set_index('source_id')
    S['vr']=S.source_id.map(G.radial_velocity)
    T=[r._asdict() for r in S.itertuples(index=False)]
    R=[]
    for k,t in enumerate(T):
        R.append(work(t))
        if k%5==4: pd.DataFrame(R).to_csv(sys.argv[2],index=False); print(k+1,flush=True)
    R=pd.DataFrame(R); R.to_csv(sys.argv[2],index=False); print(R.status.value_counts().to_dict(),'mean sec',round(R.get('sec',pd.Series([0])).mean(),1))
