import numpy as np,pandas as pd,sys,pickle,json; sys.path.insert(0,'code'); from common import *
from scipy.optimize import minimize
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from physics import m3_min, applegate
f=pd.read_csv('oc_fitset.csv'); EXCL=sys.argv[1] if len(sys.argv)>1 else ''
if EXCL=='no2002': f=f[f.year>2003].reset_index(drop=True)
if EXCL=='no2025': f=f[f.year<2025].reset_index(drop=True)
t=f.btjd.values; y=f.oc_min.values; s=f.err_min.values; istom=(f.kind=='ToM').values; n=len(t)
tt=(t-1000)/365.25
def kep(tt,P,tp_,e,w):
    M=2*np.pi*(tt-tp_)/P; E=M.copy()
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    return (1-e**2)/(1+e*np.cos(nu))*np.sin(nu+w)+e*np.sin(w)
def solve(B,jit,jt,yy=None,tsel=None):
    v=s**2+jit**2+np.where(istom,jt**2,0); W=1/v; X=np.column_stack(B)
    b=np.linalg.solve((X*W[:,None]).T@X,(X*W[:,None]).T@y); r=y-X@b
    return 0.5*np.sum(r*r*W+np.log(2*np.pi*v)),b,r
def fit_linear_family(Bfun,nonlin0,bounds_ok,nstart):
    best=None
    for q0 in nstart:
        g=lambda q: solve(Bfun(q[:-2]),np.exp(q[-2]),np.exp(q[-1]))[0] if bounds_ok(q[:-2]) else 1e9
        r=minimize(g,np.r_[q0,0.0,0.5],method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-7,fatol=1e-8))
        if best is None or r.fun<best.fun: best=r
    q=best.x; L,b,r=solve(Bfun(q[:-2]),np.exp(q[-2]),np.exp(q[-1])); return dict(nll=L,b=b,q=q[:-2],jit=np.exp(q[-2]),jt=np.exp(q[-1]),res=r)
one=np.ones_like(tt)
M={}
M['linear']=fit_linear_family(lambda q:[one,tt],[],lambda q:True,[[]]); M['linear']['k']=4
M['quadratic']=fit_linear_family(lambda q:[one,tt,tt**2],[],lambda q:True,[[]]); M['quadratic']['k']=5
M['cubic']=fit_linear_family(lambda q:[one,tt,tt**2,tt**3],[],lambda q:True,[[]]); M['cubic']['k']=6
# sinusoid (circular LTTE): profile over period
best=None
for P in np.r_[np.arange(6,40,0.5),np.arange(40,120,5)]:
    r=fit_linear_family(lambda q,P=P:[one,tt,np.sin(2*np.pi*tt/P),np.cos(2*np.pi*tt/P)],[],lambda q:True,[[]])
    r['P']=P
    if best is None or r['nll']<best['nll']: best=r
M['sine']=best; M['sine']['k']=7
# eccentric LTTE, P3 bounded to <= 60 yr (data span ~23 yr); start from profile
prof=pd.read_csv('data/ltte_profile.csv')
def ltte_fit(Pmax,Pmin=8,quad=False):
    starts=[]
    for _,p in prof[(prof.P3_yr<=Pmax)&(prof.P3_yr>=Pmin)].iterrows(): starts.append([p.P3_yr,p.tperi%p.P3_yr,p.e,p.w])
    for P in np.linspace(Pmin,Pmax,6):
        for e in [0.3,0.6]:
            for w in [1,2.5,4,5.5]: starts.append([P,P*0.3,e,w])
    B=lambda q:[one,tt]+([tt**2] if quad else [])+[kep(tt,q[0],q[1],q[2],q[3])]
    r=fit_linear_family(B,None,lambda q:(Pmin<=q[0]<=Pmax) and (0<=q[2]<0.95),starts); r['k']=9+(1 if quad else 0); return r
# piecewise-linear O-C (abrupt period changes) with 2 and 3 breakpoints
hinge=lambda x: np.maximum(x,0)
for nb in (2,3):
    starts=[list(b) for b in ([[-4,3],[-5,4],[-4,4.5],[-3,3.5]] if nb==2 else [[-4,0,4],[-5,-1,4],[-4,2,4.5],[-4.5,1.5,5.5]])]
    r=fit_linear_family(lambda q:[one,tt]+[hinge(tt-b) for b in q],None,lambda q: np.all(np.diff(q)>0.3) and q[0]>-12 and q[-1]<7.5,starts)
    r['k']=2+2*nb+2; M[f'piecewise-linear({nb} breaks)']=r
M['ltte(P3<=60yr)']=ltte_fit(60)
M['ltte(P3<=30yr)']=ltte_fit(30)
tab=[]
for k,v in M.items():
    v['BIC']=2*v['nll']+v['k']*np.log(n); v['AIC']=2*v['nll']+2*v['k']
    tab.append(dict(model=k,k=v['k'],m2lnL=2*v['nll'],BIC=v['BIC'],AIC=v['AIC'],jitter_min=v['jit'],jitter_ToM_min=v['jt'],rms_resid_min=np.sqrt(np.mean(v['res']**2)),params=str(np.round(np.r_[v.get('q',[]),v['b']],4)),P=v.get('P',np.nan)))
tab=pd.DataFrame(tab); tab['dBIC']=tab.BIC-tab.BIC.min(); print(tab.round(2).to_string())
tab.to_csv(f'model_comparison{("_"+EXCL) if EXCL else ""}.csv',index=False)
pickle.dump(dict(M=M,tab=tab),open(f'data/final{EXCL}.pkl','wb'))
# physical numbers for LTTE
for key in ['ltte(P3<=60yr)','ltte(P3<=30yr)']:
    v=M[key]; P3,tp_,e,w=v['q']; A=abs(v['b'][-1])
    a12=A*60*2.998e8/1.496e11; fm=a12**3/P3**2
    peak=np.ptp(A*kep(np.linspace(0,P3,4000),P3,tp_,e,w))
    print(key,f'P3={P3:.2f} yr e={e:.3f} w={np.degrees(w)%360:.1f} deg A={A:.2f} min a12sini={a12:.2f} au f(m)={fm:.4f} Msun  m3min(M12=1.3)={m3_min(fm,1.3):.3f} m3min(M12=1.6)={m3_min(fm,1.6):.3f}  LTTE p-p={peak:.1f} min  Tperi={2000+(1000+tp_*365.25+2457000-2451544.5)/365.25:.2f}')
