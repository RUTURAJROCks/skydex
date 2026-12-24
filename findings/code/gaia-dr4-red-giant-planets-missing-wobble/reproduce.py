"""Recomputes the numbers of this entry from the attached tables (offline). Needs numpy, pandas.
  python reproduce.py            group results from the per-planet Bayes factors, injections and scale likelihoods
  python reproduce.py --refit    also refits the large-giant planets from the attached Gaia DR4 transits (about 2 min)"""
import os,sys,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); R=pd.read_csv(H+'/planets.csv',dtype={'source_id':str},comment='#'); F=np.linspace(0,1,2001); SG=np.linspace(0,3,61)
def post(l):
    b=np.exp(np.clip(l,-60,60)); L=np.log(F[:,None]*b[None]+1-F[:,None]+1e-300).sum(1); p=np.exp(L-L.max()); return p/p.sum()
def q(p,v): return F[np.searchsorted(np.cumsum(p),v)]
def show(t,x):
    p=post(x.lnBF.values); print(f"{t:44s} n={len(x):3d} real fraction {q(p,.5):.2f} (68% {q(p,.16):.2f}-{q(p,.84):.2f}; 95% upper {q(p,.95):.2f}) sum lnBF {x.lnBF.sum():.1f}; p<0.05: {(x.p<.05).sum()}"); return p
Q=R[R.primary]; L=Q[Q.grp=='large giant']; W=Q[Q.grp=='dwarf']; s=Q[Q.grp=='small giant']
show('large giants (R >= 21 Rsun)',L); a=show('large giants, power x 4-60',L[L.x.between(4,60)]); show('smaller giants, power x 4-60',s[s.x.between(4,60)]); b=show('dwarfs/subgiants, power x 4-60',W[W.x.between(4,60)])
show('dwarfs G < 6.3, any power',W[W.G<6.3]); show('dwarfs G < 6.5, power x 4-60',W[W.x.between(4,60)&(W.G<6.5)]); show('dwarfs/subgiants, all',W)
print('chance that large giants have as high a real fraction as equal-power dwarfs: %.1e'%float((a*np.cumsum(b)).sum()))
z=pd.read_csv(H+'/injections.csv',dtype={'ctrl':str}); z['Gh']=z.pl_name.map(R.set_index('pl_name').G); z['ch']=z.pl_name.map(R.set_index('pl_name').bp_rp); z=z[z.pl_name.isin(L.pl_name)]; rng=np.random.default_rng(1); o=L.set_index('pl_name').lnBF
def inj(t,x):
    A={n:y for n,y in x.groupby('pl_name') if (y.typ=='planet').sum()>=(1 if t=='all' else 3)}; ob=o[list(A)].sum(); v={k:sum(rng.choice(y[y.typ==k].lnBF.values,20000) for y in A.values()) for k in ('planet','none')}
    print(f"injection, {t}: {len(A)} planets, observed {ob:.1f}; all real {np.median(v['planet']):.0f} (lowest 0.1% {np.quantile(v['planet'],.001):.0f}); none real {np.median(v['none']):.0f} (68% {np.quantile(v['none'],.16):.0f} to {np.quantile(v['none'],.84):.0f})"); return A
A=inj('all',z); inj('same G (0.5) and BP-RP (0.15)',z[(abs(z.G_ctrl-z.Gh)<.5)&(abs(z.bp_rp_ctrl-z.ch)<.15)]); inj('hosts G > 6',z[z.Gh>6]); inj('hosts G < 6',z[z.Gh<6])
for ft in (.2,.3,.4,.5):
    m=[sum(rng.choice(y[y.typ==('planet' if rng.uniform()<ft else 'none')].lnBF.values) for y in A.values()) for _ in range(3000)]; print(f'  true real fraction {ft}: chance of a sum as low as observed {np.mean(np.array(m)<=o.sum()):.3f}')
T5=['HD 113996 b','eps CrB b','HD 208527 b','HD 220074 b','HD 158996 b']; show('dwarfs of similar power and G < 6.8',W[W.x.between(4,60)&(W.G<6.8)])
show('large giants without the 5 RV refutations',L[~L.pl_name.isin(T5)])
show('large giants without the 2 noticed early',L[~L.pl_name.isin(['HD 24064 b','HD 158996 b'])])
w=W[W.G<6.8]
def draw(l,boot):   # five bright dwarfs nearest in power to each giant; boot also resamples the dwarfs themselves
    n=300 if boot else 1; m=20000//n; out=[]; d=np.abs(np.log(w.x.values)[None]-np.log(l.x.values)[:,None])
    for _ in range(n):
        g=rng.integers(0,len(w),len(w)) if boot else np.arange(len(w)); s=np.zeros(m)
        for v in d: s+=w.lnBF.values[rng.choice(g[np.argsort(v[g],kind='stable')[:5]],m)]
        out.append(s)
    return np.mean(np.concatenate(out)<=l.lnBF.sum())
for n,l in (('18',L),('13 without the RV-doubted five',L[~L.pl_name.isin(T5)])): print(f'chance that {n} draws from real bright dwarfs of similar power look as absent: {draw(l,False):.4f}; dwarf pool resampled too: {draw(l,True):.3f}')
e=pd.read_csv(H+'/esa_rv_constrained.csv'); e=e[e.pl_name!='HD 47536 b']; e['low']=(e.a0min_same_orbit-e.semi_major_axis)/e.semi_major_axis_error_p>2
print('(HD 47536 b left out: ESA fitted its outdated orbit)'); print('ESA fits smaller than the edge-on minimum by >2 sigma: large giants %d/%d'%(e[e.grp=='large giant'].low.sum(),(e.grp=='large giant').sum()),'; similar power: '+', '.join('%s %d/%d'%(g,z.low.sum(),len(z)) for g,z in e[e.x.between(4,60)].groupby('grp') if g!='large giant'))
c=pd.read_csv(H+'/scale_likelihoods.csv').set_index('pl_name')
for n,x in (('large giants',L),('dwarfs G < 6.8',W[W.G<6.8]),('dwarfs G < 6',W[W.G<6]),('dwarfs G < 6.8, power x 4-60',W[(W.G<6.8)&W.x.between(4,60)])):
    l=np.log(np.maximum(c.loc[x.pl_name].values,1e-300)).sum(0); p=np.exp(l-l.max()); k=np.r_[0,np.cumsum(.5*(p[1:]+p[:-1])*np.diff(SG))]; k/=k[-1]; print('wobble found / wobble required, %s (n=%d): %.2f (95%% %.2f-%.2f; one-sided 95%% upper %.2f)'%(n,len(x),*np.interp([.5,.025,.975,.95],k,SG)))
if '--refit' in sys.argv:
    sys.path.insert(0,H); import exist as X
    d0=pd.read_csv(H+'/transits_large_giants.csv',dtype={'source_id':str})
    for r in R[R.grp=='large giant'].itertuples():
        y=d0[d0.source_id==r.source_id]; d=X.prep(None,r.vr if np.isfinite(r.vr) else None,d=dict(jd=y.jd.values.copy(),w=y.w_mas.values.copy(),sig=y.sig_mas.values.copy(),psi=y.psi_rad.values.copy(),pf=y.pf.values.copy(),nccd=y.nccd.values.copy(),g=y.g.values.copy()))
        st=min((X.Star(d,n) for n in (5,7,9)),key=lambda s:s.bic0); f=X.bayes(st,dict(P=r.P,P_err=r.P_err,e=r.e,e_err=r.e_err,om=r.om,om_err=r.om_err,K=r.K,K_err=r.K_err if np.isfinite(r.K_err) else 0.,plx=d['plx']),ndraw=40)[0]; print(f'{r.pl_name:14s} N={len(d["w"])} lnBF refit {f:6.2f}  table {r.lnBF:6.2f}')
