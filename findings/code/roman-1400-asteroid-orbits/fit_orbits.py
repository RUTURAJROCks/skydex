"""Separate check of the orbits in catalog.csv: fit each object from positions.csv, then leave out one visit at a time and predict it.
Sun-only motion with light time; needs numpy, pandas, scipy. Run: python3 fit_orbits.py [id,id,...]"""
import pandas as pd, numpy as np, os, sys
from scipy.optimize import least_squares
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'')
s=pd.read_csv(B+'positions.csv').merge(pd.read_csv(B+'exposures.csv'),on='exposure'); a=pd.read_csv(B+'catalog.csv').set_index('id')
GM=0.01720209895**2; C=173.1446326742403
def kep(r0,v0,dt):   # universal-variable two-body step, vectorised over dt
    r=np.linalg.norm(r0); al=2/r-v0@v0/GM; rv=r0@v0/np.sqrt(GM); x=np.sqrt(GM)*abs(al)*dt if abs(al)>1e-6 else np.sqrt(GM)*dt/r
    for _ in range(60):
        z=al*x*x; zs=np.abs(z)<1e-6
        with np.errstate(all='ignore'):
            sz=np.sqrt(np.abs(z)); c=np.where(z>0,(1-np.cos(sz))/z,(np.cosh(np.minimum(sz,50))-1)/-z); S=np.where(z>0,(sz-np.sin(sz))/sz**3,(np.sinh(np.minimum(sz,50))-sz)/sz**3)
        c=np.where(zs,.5-z/24,c); S=np.where(zs,1/6-z/120,S)
        F=rv*x*x*c+(1-al*r)*x**3*S+r*x-np.sqrt(GM)*dt; dF=rv*x*(1-z*S)+(1-al*r)*x*x*c+r; dx=F/dF; x=x-dx
        if np.all(np.abs(dx)<1e-12): break
    z=al*x*x; zs=np.abs(z)<1e-6
    with np.errstate(all='ignore'):
        sz=np.sqrt(np.abs(z)); c=np.where(z>0,(1-np.cos(sz))/z,(np.cosh(np.minimum(sz,50))-1)/-z); S=np.where(z>0,(sz-np.sin(sz))/sz**3,(np.sinh(np.minimum(sz,50))-sz)/sz**3)
    c=np.where(zs,.5-z/24,c); S=np.where(zs,1/6-z/120,S)
    f=1-x*x/r*c; g=dt-x**3*S/np.sqrt(GM); return f[:,None]*r0+g[:,None]*v0
def pred(p,t,O,t0):
    dt=t-t0; tau=np.zeros_like(t)
    for _ in range(4):
        X=kep(p[:3],p[3:],dt-tau)-O; d=np.linalg.norm(X,axis=1); tau=d/C
    return X/d[:,None],d
def fit(g,t0,d0):
    t=g.mjd_utc.values+69.184/86400; O=g[['roman_x_au','roman_y_au','roman_z_au']].values; r,d=np.radians(g.ra_deg.values),np.radians(g.dec_deg.values)
    U=np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]; E=np.c_[-np.sin(r),np.cos(r),0*r]; N=np.c_[-np.sin(d)*np.cos(r),-np.sin(d)*np.sin(r),np.cos(d)]; sg=.045
    def res(p): u,_=pred(p,t,O,t0); return np.r_[((u*E).sum(1)),((u*N).sum(1))]*206264.8/sg
    best=None
    for q in d0:
        P=O+q*U; k=np.argsort(t); A=np.c_[np.ones(len(t)),t-t0]; co=np.linalg.lstsq(A,P,rcond=None)[0]
        try: o=least_squares(res,np.r_[co[0],co[1]],x_scale=np.r_[[1e-2]*3,[1e-4]*3],max_nfev=80)
        except Exception: continue
        if best is None or o.cost<best.cost: best=o
    return best
def elem(p):
    r,v=p[:3],p[3:]; e_=np.radians(23.439291111); R=np.array([[1,0,0],[0,np.cos(e_),np.sin(e_)],[0,-np.sin(e_),np.cos(e_)]]); r=R@r; v=R@v
    h=np.cross(r,v); n=np.linalg.norm; ev=np.cross(v,h)/GM-r/n(r); A=1/(2/n(r)-v@v/GM); return A,n(ev),np.degrees(np.arccos(h[2]/n(h))),A*(1-n(ev))
def one(k):
    g=s[s.id==k].sort_values('mjd_utc'); g=g.assign(vis=(g.mjd_utc.diff()>0.02).cumsum()); D=a.roman_distance_au[k]
    b=fit(g,g.mjd_utc.mean(),[D,D*.7,D*1.4]); 
    if b is None: return None
    A,e,i,q=elem(b.x); rms=np.sqrt(2*b.cost/(2*len(g)-6))*.045
    miss=[]; un=[]
    for v in g.vis.unique():
        tr=g[g.vis!=v]; te=g[g.vis==v]
        if tr.vis.nunique()<3: continue
        c=fit(tr,tr.mjd_utc.mean(),[D]); 
        if c is None: continue
        tt=te.mjd_utc.values+69.184/86400; O=te[['roman_x_au','roman_y_au','roman_z_au']].values; u,_=pred(c.x,tt,O,tr.mjd_utc.mean()); r,d=np.radians(te.ra_deg.values),np.radians(te.dec_deg.values)
        m=np.hypot((u*np.c_[-np.sin(r),np.cos(r),0*r]).sum(1),(u*np.c_[-np.sin(d)*np.cos(r),-np.sin(d)*np.sin(r),np.cos(d)]).sum(1))*206264.8; miss.append(np.median(m))
    return ((k,rms,A,e,i,q,a.a_au[k],a.e[k],a.i_deg[k],a.q_au[k],len(miss),np.median(miss) if miss else np.nan,max(miss) if miss else np.nan))
if __name__=='__main__':
    from multiprocessing import Pool
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(a.index)
    with Pool(4) as p: out=[x for x in p.map(one,ids,chunksize=8) if x]
    t=pd.DataFrame(out,columns='id rms_arcsec a_au e i_deg q_au a_cat e_cat i_cat q_cat visits_left_out median_miss_arcsec max_miss_arcsec'.split()).round(4)
    if len(t)<20: print(t.to_string(index=False))
    else:
        t.to_csv(B+'check.csv',index=False); print(len(t),'objects; a within 2% for',int((abs(t.a_au/t.a_cat-1)<.02).sum()),'; median miss of a left-out visit',t.median_miss_arcsec.median(),'arcsec; below 0.15 arcsec for',int((t.median_miss_arcsec<.15).sum()),'; above 0.5 for',int((t.median_miss_arcsec>.5).sum()))
