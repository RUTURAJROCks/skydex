import numpy as np,pandas as pd,sys,pickle; sys.path.insert(0,'code'); from common import *
from scipy.optimize import minimize
f=pd.read_csv('oc_fitset.csv'); t=f.btjd.values; y=f.oc_min.values; s=f.err_min.values; istom=(f.kind=='ToM').values
tt=(t-1000)/365.25
def kep(tt,P,tp_,e,w):
    M=2*np.pi*(tt-tp_)/P; E=M.copy()
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    return (1-e**2)/(1+e*np.cos(nu))*np.sin(nu+w)+e*np.sin(w)
def solve(basis,jit,jt):
    v=s**2+jit**2+np.where(istom,jt**2,0); W=1/v
    X=np.column_stack(basis); b=np.linalg.solve((X*W[:,None]).T@X,(X*W[:,None]).T@y); r=y-X@b
    return 0.5*np.sum(r*r*W+np.log(2*np.pi*v)),b,r
def nll_ltte(q,P,quad=False):
    tp_,e,w,lj,ljt=q
    if not (0<=e<0.95): return 1e9
    B=[np.ones_like(tt),tt]+([tt**2] if quad else [])+[kep(tt,P,tp_,e,w)]
    return solve(B,np.exp(lj),np.exp(ljt))[0]
def best_at(P,quad=False):
    best=None
    for tp_ in np.linspace(0,P,8,endpoint=False)+4:
        for e in [0.2,0.5,0.8]:
            for w in [0.5,2,3.5,5]:
                r=minimize(nll_ltte,[tp_,e,w,0,0.5],args=(P,quad),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-6,fatol=1e-7))
                if best is None or r.fun<best.fun: best=r
    return best
rows=[]
for P in [10,12,14,16,18,20,22,25,28,32,36,40,50,60,80]:
    r=best_at(P); tp_,e,w,lj,ljt=r.x
    _,b,res=solve([np.ones_like(tt),tt,kep(tt,P,tp_,e,w)],np.exp(lj),np.exp(ljt))
    rows.append(dict(P3_yr=P,m2lnL=2*r.fun,tperi=tp_,e=e,w=w%(2*np.pi),A_min=b[2],c0=b[0],c1=b[1],jit=np.exp(lj),jit_tom=np.exp(ljt))); print(rows[-1],flush=True)
prof=pd.DataFrame(rows); prof.to_csv('data/ltte_profile.csv',index=False)
# refine around best
i=prof.m2lnL.idxmin(); P0_=prof.P3_yr[i]
fine=[]
for P in np.linspace(max(8,P0_*0.8),P0_*1.25,9):
    r=best_at(P); fine.append((P,2*r.fun,r.x))
pickle.dump(dict(prof=prof,fine=fine),open('data/ltte_profile.pkl','wb'))
for P,m,x in fine: print('fine',round(P,2),round(m,2),np.round(x,3))
