"""Per-planet reference from real stars: each giant planet's orbit on MANY control giants of similar brightness, amplitude rescaled by the noise
ratio so that the power is the same as for the real host. With (typ=planet) and without (typ=none) an injected wobble."""
import sys,os,zlib,numpy as np,pandas as pd
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("VECLIB_MAXIMUM_THREADS","1")
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exist as X
from multiprocessing import Pool
D='../'
def work(t):
    try:
        rng=np.random.default_rng(zlib.crc32((t['pl_name']+t['ctrl']+'m').encode())); d0=X.prep(t['ctrl'],t['cvr'] if np.isfinite(t['cvr']) else None); out=[]
        if len(d0['w'])<25: return []
        P,e=t['P'],(t['e'] if np.isfinite(t['e']) else 0.0); om=np.radians(t['om']) if np.isfinite(t['om']) else None; ke=t['K_err'] if np.isfinite(t['K_err']) else 0.0
        S0=X.Star(d0,5); noise=np.sqrt(np.median(d0['sig'])**2+S0.s0**2); a=t['a0min_h']*noise/t['noise_h']*np.sqrt(t['N_h']/len(d0['w']))
        plx=a/X.a0min(t['K'],P,e,1.0)
        for typ in ('none','planet'):
            d={k:(v.copy() if hasattr(v,'copy') else v) for k,v in d0.items()}; i=np.nan
            if typ=='planet':
                i=np.arccos(rng.uniform(-0.99863,0.99863)); o=om if om is not None else rng.uniform(0,2*np.pi); at=a*max(1+rng.normal()*ke/t['K'],0.05)
                Pt=P+rng.normal()*(min(t['P_err'],0.1*P) if np.isfinite(t['P_err']) else 0.01*P)
                d['w']=d['w']+X.orbit_cols(d,Pt,e,X.JD_REF+rng.uniform()*P)@X.ti(at/np.sin(i),i,o,rng.uniform(0,2*np.pi))
            st=min((X.Star(d,nb) for nb in (5,7,9)),key=lambda s:s.bic0)
            T,_,_,_,S=X.scan(st,P,t['P_err'],e,om,a,want=False)
            bf=X.bayes(st,dict(P=P,P_err=t['P_err'],e=t['e'],e_err=t['e_err'],om=t['om'],om_err=t['om_err'],K=t['K'],K_err=ke,plx=plx),ndraw=16,nph=18)[0]
            out.append(dict(pl_name=t['pl_name'],ctrl=t['ctrl'],typ=typ,nb=st.nbg,T=T[0],S=S,lnBF=bf,inc=np.degrees(i),a=a,noise=noise,N=len(d['w'])))
        return out
    except Exception as ex: return [dict(pl_name=t['pl_name'],ctrl=t['ctrl'],typ='error '+repr(ex)[:100])]
if __name__=='__main__':
    grp,out=sys.argv[1],sys.argv[2]; nmax=int(sys.argv[3]) if len(sys.argv)>3 else 40
    S=pd.read_csv(D+'data/sample.csv',dtype={'source_id':str}); R=pd.read_csv(D+'data/res_all.csv'); C=pd.read_csv(D+'data/controls_giants.csv',dtype={'source_id':str})
    C=C[C.source_id.map(lambda s: os.path.exists(D+f'epochs/{s}.npz'))].drop_duplicates('source_id'); G=pd.read_csv(D+'data/dr4_gaia_source.csv',dtype={'source_id':str}).set_index('source_id')
    S=S[S.grp==grp].merge(R[['pl_name','a0min','medsig','jit5','N']].rename(columns=dict(a0min='a0min_h',N='N_h')),on='pl_name'); S['noise_h']=np.sqrt(S.medsig**2+S.jit5**2); S['G']=S.source_id.map(G.phot_g_mean_mag)
    rows=[]
    for r in S.itertuples(index=False):
        c=C.assign(dG=abs(C.phot_g_mean_mag-r.G)); c=c[c.dG<1.2].sort_values('dG').head(nmax)
        for q in c.itertuples(): rows.append(dict(r._asdict(),ctrl=q.source_id,cvr=q.radial_velocity))
    print('planets',len(S),'controls',len(C),'pairs',len(rows),flush=True)
    with Pool(3) as p: Z=[y for x in p.imap_unordered(work,rows,chunksize=2) for y in x]
    Z=pd.DataFrame(Z); Z.to_csv(out,index=False); print(Z.typ.value_counts().to_dict())
