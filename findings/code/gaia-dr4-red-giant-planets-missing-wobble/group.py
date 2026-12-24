"""Group statistic: fraction f of real planets, from per-planet Bayes factors. usage: python group.py"""
import numpy as np,pandas as pd,os
D='../'
F=np.linspace(0,1,2001)
def best(r):
    r=r[r.status=='ok'].copy(); b=r[['bic5','bic7','bic9']].values; k=np.argmin(b,axis=1); i=np.arange(len(r))
    r['nb']=np.array([5,7,9])[k]
    for c in ('T','S','lnBF'): r[c]=r[[c+'5',c+'7',c+'9']].values[i,k]
    if 'Tlo5' in r:
        r['Tlomin']=r[['Tlo5','Tlo7','Tlo9']].min(axis=1); r['Slomin']=r[['Slo5','Slo7','Slo9']].min(axis=1)
        if 'pfa5' in r: r['pmax']=r[['pfa5','pfa7','pfa9']].max(axis=1)
    return r
def post(lnBF):
    BF=np.exp(np.clip(lnBF,-60,60)); L=np.sum(np.log(F[:,None]*BF[None,:]+1-F[:,None]+1e-300),axis=1); p=np.exp(L-L.max()); p/=np.trapezoid(p,F); c=np.cumsum(p)*(F[1]-F[0])
    q=lambda x: F[np.searchsorted(c,x)]
    return dict(n=len(lnBF),med=q(.5),lo=q(.16),hi=q(.84),lo95=q(.025),hi95=q(.975),ul95=q(.95),mode=F[np.argmax(p)])
def fmt(d): return f"n={d['n']:3d}  f={d['med']:.2f} [{d['lo']:.2f},{d['hi']:.2f}]  95%: {d['lo95']:.2f}-{d['hi95']:.2f}  (one-sided 95% upper {d['ul95']:.2f})"
def primary():
    A=pd.read_csv(D+'data/rv_planets_all.csv',dtype={'source_id':str}); S=pd.read_csv(D+'data/sample.csv',dtype={'source_id':str}); out={}
    for r in S.itertuples():
        sib=A[(A.host==r.host)&(A.pl_name!=r.pl_name)&(A.P<2200)]; out[r.pl_name]=(not (sib.a0min>0.3*r.a0min).any()) and r.host!='nu Oct A'
    return out
if __name__=='__main__':
    P=primary(); S=pd.read_csv(D+'data/sample.csv',dtype={'source_id':str}).set_index('pl_name')
    R=[]
    for f in ('res_giants.csv','res_dwarfs.csv'):
        if os.path.exists(D+'data/'+f): R.append(best(pd.read_csv(D+'data/'+f,dtype={'source_id':str})))
    R=pd.concat(R); R['grp']=R.pl_name.map(S.grp); R['primary']=R.pl_name.map(P); R.to_csv(D+'data/res_all.csv',index=False)
    for g in ('large giant','small giant','dwarf'):
        x=R[(R.grp==g)&R.primary]; 
        if len(x): print(f'{g:12s}',fmt(post(x.lnBF.values)),' SEEN',(x['T']<=-16).sum(),' ABSENT',((x.Tlomin>=16)&(x.pmax<0.005)).sum(),' testable(S>=16)',(x.S>=16).sum())
    if os.path.exists(D+'data/res_known_false.csv'):
        k=best(pd.read_csv(D+'data/res_known_false.csv',dtype={'source_id':str})); print('known false ',fmt(post(k.lnBF.values)))
    if os.path.exists(D+'data/res_ctrl.csv'):
        c=best(pd.read_csv(D+'data/res_ctrl.csv',dtype={'ctrl':str}))
        for g in ('large giant','small giant'):
            for t in ('none','planet'):
                x=c[(c.grp==g)&(c.typ==t)]
                if len(x): print(f'control {g} {t:7s}',fmt(post(x.lnBF.values)))
