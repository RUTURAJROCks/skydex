"""After linking: quality numbers, acceptance rule, duplicates, known-asteroid match, control skies."""
import numpy as np,pandas as pd,orb,link
from roman_agent import orbits as O
from scipy.interpolate import CubicSpline
def info(K,R,im,have,B=None,quick=True):
    """Adds coverage, passes, elements, brightness scatter to every track. B: only count places inside these Dec bands."""
    pas=im.pas.values;inb=lambda d:np.ones(len(d),bool) if B is None else np.isin(np.floor((d+6.80)/.25).astype(int),list(B))
    for g in R:
        g['n'],g['np'],g['cd']=len(g['d']),len(set(pas[K.im[g['d']]])),g['chi2']/max(1,2*len(g['d'])-6)
        if quick and (g['np']<3 or g['n']<5 or g['cd']>3.5): c=np.zeros(0,int);r=d=np.zeros(0)
        else: c,r,d=K.cover(g)
        m=have[c]&inb(d);c,r,d=c[m],r[m],d[m];g['cov'],g['cra'],g['cde']=c,r,d;g['ncov']=len(c);g['n']=len(g['d']);g['np']=len(set(pas[K.im[g['d']]]));g['npc']=len(set(pas[c]))
        g['nep']=len(set(K.ep[g['d']]));g['arc']=float(np.ptp(K.t[g['d']]));g['cd']=g['chi2']/max(1,2*g['n']-6);g['el']=orb.elements(g['fr'],g['p'])[0];g['km']=float(np.median(K.km[g['d']]));g['sk']=float(1.4826*np.median(np.abs(K.km[g['d']]-g['km'])));g['frac']=g['n']/max(1,g['ncov'])
        ep=K.ep[g['d']];g['nv2']=sum((ep==e).sum()>=2 for e in set(ep));g['clean']=int(K.clean[g['d']].sum())
    return R
RULE=dict(np=3,n=5,arc=20/24.,cd=2.5,rate=2.5,frac=.25,nv2=2)
def ok(g,r=RULE):
    """The acceptance rule (see RULE.md)."""
    b=g['np']>=r['np'] and g['n']>=r['n'] and g['arc']>=r['arc'] and g['cd']<(r['cd'] if g['n']<8 else 3.5) and g['rate']>=r['rate'] and g['frac']>=r['frac'] and g['nv2']>=r['nv2']
    if b and g['rate']>25: b=g['n']>=6 and g['sk']<.8 and (g['frac']>=.5 or (g['nv2']>=3 and g['frac']>=.35))      # fast objects: broken trails, looser position errors, so more is asked
    return b
def dedupe(K,R):
    """Best track first; a later one sharing 2 or more detections, or running within 3 arcsec at the same speed, is dropped (its detections are offered to the first)."""
    R=sorted(R,key=lambda g:(-g['n'],g['cd']));keepers=[];own={}
    for g in R:
        s=[own[z] for z in g['d'] if z in own];dup=len(s)>=2
        if not dup:
            t,o=g['fr'].t,g['fr'].R
            for h in keepers:
                x,y=h['fr'].pred(h['p'],[t],o[None]);r,d=h['fr'].rd(x[0],y[0]);x0,y0=g['fr'].rd(np.array([g['p'][0]]),np.array([g['p'][1]]))
                if np.hypot((r[0]-x0[0])*np.cos(np.radians(d[0])),d[0]-y0[0])*3600<3 and np.hypot(*(g['p'][2:4]-h['p'][2:4]))<1.5: dup=True;break
        if dup: continue
        keepers.append(g)
        for z in g['d']: own[z]=len(keepers)-1
    return keepers
_T={}
def known(K,R,near,t0=61396.9,t1=61402.1):
    """Nearest catalogued asteroid in place and motion at the middle detection of every track."""
    if 'T' not in _T or len(_T['T'].d)!=len(near): _T['T']=O.Track(near,t0,t1)
    T=_T['T']
    for g in R:
        i=g['d'][len(g['d'])//2];t,o=K.t[i],K.o[i];a=T.at(t,o);h=.02;b=T.at(t+h,o+O.SP['earth'](t+h+O.TT)-O.SP['earth'](t+O.TT));x,y=g['fr'].pred(g['p'],[t],o[None]);r,d=g['fr'].rd(x[0],y[0]);x2,y2=g['fr'].pred(g['p'],[t+h],(o+O.SP['earth'](t+h+O.TT)-O.SP['earth'](t+O.TT))[None])
        c=np.cos(np.radians(d[0]));v=np.array([(x2[0,0]-x[0,0])/h/24,(y2[0,0]-y[0,0])/h/24]);dx,dy=(a[0]-r[0])*c*3600,(a[1]-d[0])*3600;vx,vy=(b[0]-a[0])*np.cos(np.radians(a[1]))*3600/h/24,(b[1]-a[1])*3600/h/24
        s=np.hypot(dx,dy);dv=np.hypot(vx-v[0],vy-v[1]);q=np.hypot(s/3,dv/.15);j=int(q.argmin());g['mid']=(t,r[0],d[0],v[0],v[1]);g['kn']=near.name.values[j];g['kU']=near.U.values[j];g['ks']=float(s[j]);g['kdv']=float(dv[j]);g['kV']=float(a[3][j]);g['kD']=float(a[2][j])
        w=np.hypot(s/600,dv/.6);j=int(w.argmin());g['kn2'],g['kU2'],g['ks2'],g['kdv2']=near.name.values[j],near.U.values[j],float(s[j]),float(dv[j])
    return R
def shifted(L,im,P,rng,lo=150,hi=400):
    """Control: every visit (pass and filter) moved as a block by its own random vector, detections and image outlines alike."""
    L=L.copy();im=im.copy();P=P.copy()
    for e in im.ep.unique():
        r,a=rng.uniform(lo,hi)/3600,rng.uniform(0,2*np.pi);dd=r*np.sin(a);dr=r*np.cos(a)/np.cos(np.radians(-4.95));m=L.ep.values==e;L.loc[m,'ra']+=dr;L.loc[m,'dec']+=dd;k=im.ep.values==e;im.loc[k,['x0','x1']]+=dr;im.loc[k,['y0','y1']]+=dd;P[np.where(k)[0],::2]+=dr;P[np.where(k)[0],1::2]+=dd
    return L,im,P
def exchanged(L,im,P,rng):
    """Control: the times of whole visits exchanged among each other; Roman's place follows the new time."""
    u=im.drop_duplicates('mjd').sort_values('mjd');sp=CubicSpline(u.mjd.values,u[['ox','oy','oz']].values.astype(float));med=im.groupby('ep').mjd.median();e=list(med.index)
    while True:
        q=list(rng.permutation(e))
        if all(a!=b for a,b in zip(e,q)): break
    sh={a:med[b]-med[a] for a,b in zip(e,q)};L=L.copy();im=im.copy()
    for d in (L,im): d['mjd']=d.mjd.values+d.ep.map(sh).values;d[['ox','oy','oz']]=sp(d.mjd.values)
    return L,im,P
def backwards(L,im,P,rng=None):
    """Control: the visits put in reversed order in time (motion inside a visit then disagrees with the motion between visits)."""
    u=im.drop_duplicates('mjd').sort_values('mjd');sp=CubicSpline(u.mjd.values,u[['ox','oy','oz']].values.astype(float));med=im.groupby('ep').mjd.median().sort_values();e=list(med.index);sh={a:med[b]-med[a] for a,b in zip(e,e[::-1])};L=L.copy();im=im.copy()
    for d in (L,im): d['mjd']=d.mjd.values+d.ep.map(sh).values.astype(float);d[['ox','oy','oz']]=sp(d.mjd.values)
    return L,im,P
