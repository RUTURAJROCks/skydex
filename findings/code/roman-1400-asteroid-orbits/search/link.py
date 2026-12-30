"""Tracklets inside a visit, seeds between visits, and growth of a track on heliocentric orbits. Input L: leftover detections (ra,dec,mjd,im,ep,ox,oy,oz,a,ell,pa,kmag,snr)."""
import numpy as np,pandas as pd,itertools
from scipy.spatial import cKDTree
import orb
RAD=206264.806
CFG=dict(rmin=1.5,rmax=45.,dt=(.03,.5),lin=.30,dm=1.6,seed_h=(1.,60.),gate=4.5,cmax=2.5)
def uv(ra,dec):
    a,d=np.radians(ra),np.radians(dec);return np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)],-1)*RAD
def fst(r): return 1+np.maximum(0,r-22)/10.                                        # broken trails of fast objects: larger errors (seen on known asteroids at 25-35 arcsec/h)
def siga(rate,snr=8.): return np.hypot(.022,.0042*rate*np.sqrt(8/np.clip(snr,4,20)))*fst(rate)   # position error along the motion, measured on linked objects
def sigc(rate): return (.025+.0012*rate)*fst(rate)                                              # and across it
def sig(rate): return np.sqrt((siga(rate)**2+sigc(rate)**2)/2)*1.15
def amin(r): return np.interp(r,[0,4,7,10,14,18,20],[.12,.12,.17,.2,.25,.26,.2])
def amax(r): return .6+.4*r*294.1/3600
def dpa(p,q): return np.abs((p-q+90)%180-90)
def crowd(L):
    """Leftovers of the same image within 6 and 20 arcsec."""
    U=uv(L.ra.values,L.dec.values);a=np.zeros(len(L),'i2');b=np.zeros(len(L),'i2')
    for i,ix in L.groupby('im').indices.items(): T=cKDTree(U[ix]);a[ix]=T.query_ball_point(U[ix],6.,return_length=True)-1;b[ix]=T.query_ball_point(U[ix],20.,return_length=True)-1
    L['c6'],L['c20']=a,b;L['clean']=(a<=2)&(b<=10)&((L.nk.values>20)|(L.nn.values>3))&(L.wf.values==0);return L
def tracklets(L):
    """Pairs and longer runs inside one visit. Returns list of (tuple of row numbers) and table."""
    out=[]
    chain=L.ep.str[:2].map({'61':0,'62':0,'72':1,'73':1,'75':1,'76':1,'63':1})      # passes that follow each other without a long break: a tracklet may span two filters
    for ep,ix in L.groupby(chain.values).indices.items():
        ix=ix[L.clean.values[ix]];g=L.iloc[ix];U=uv(g.ra.values,g.dec.values);t=g.mjd.values*24;T=cKDTree(U);pr=T.query_pairs(CFG['rmax']*CFG['dt'][1],output_type='ndarray')
        if len(pr)==0: continue
        i,j=pr.T;sw=t[i]>t[j];i,j=np.where(sw,j,i),np.where(sw,i,j);dt=t[j]-t[i];k=(dt>CFG['dt'][0])&(dt<CFG['dt'][1]);i,j,dt=i[k],j[k],dt[k]
        ra,de=g.ra.values,g.dec.values;c=np.cos(np.radians(de[i]));vx=(ra[j]-ra[i])*c*3600/dt;vy=(de[j]-de[i])*3600/dt;r=np.hypot(vx,vy)
        k=(r>CFG['rmin'])&(r<CFG['rmax']);i,j,dt,vx,vy,r=(z[k] for z in (i,j,dt,vx,vy,r));pa=np.degrees(np.arctan2(vx,vy));A,E,Q,m=(g[z].values for z in ('a','ell','pa','kmag'))
        ok=np.abs(m[i]-m[j])<CFG['dm']
        for z in (i,j):
            tol=np.interp(E[z],[.12,.2,.35,.6],[91,60,35,25]);tol=np.where(r<6,91,tol+np.where(r>20,15,0));ok&=(dpa(Q[z],pa)<tol)&(A[z]>amin(r)*.95)&(A[z]<amax(r))
        i,j,dt,vx,vy,r=(z[ok] for z in (i,j,dt,vx,vy,r))
        # join pairs that share a detection and predict each other
        P={}
        for a,b,x,y,d in zip(i,j,vx,vy,dt): P.setdefault(a,[]).append((b,x,y,d))
        used=set();tr=[]
        for a in sorted(P,key=lambda z:t[z]):
            for b,x,y,d in P[a]:
                run=[a,b]
                for q,x2,y2,d2 in P.get(b,[]):
                    e=np.hypot((x2-x)*d2,(y2-y)*d2)                           # miss of the third place from the straight line through the first two
                    if e<CFG['lin']*(1+d2/d)*1.2 and q not in run: run.append(q);break
                tr.append(tuple(run))
        S=set();inside=set();tr.sort(key=len,reverse=True)
        for q in tr:
            if len(q)>2: inside.update(frozenset(z) for z in itertools.combinations(q,2))
            elif frozenset(q) in inside: continue
            S.add(frozenset(q))
        out+=[tuple(sorted((int(ix[z]) for z in q),key=lambda z:L.mjd.values[z])) for q in S]
    if not out: return [],pd.DataFrame()
    ra,de,tt=L.ra.values,L.dec.values,L.mjd.values;R=[]
    for q in out:
        q=list(q);h=(tt[q]-tt[q].mean())*24;c=np.cos(np.radians(de[q[0]]));x=(ra[q]-ra[q[0]])*c*3600;y=(de[q]-de[q[0]])*3600;s=(h*h).sum();vx,vy=(h*x).sum()/s,(h*y).sum()/s
        R.append((L.ep.values[q[0]],len(q),tt[q].mean(),ra[q].mean(),de[q].mean(),vx,vy,np.hypot(vx,vy),s,np.sqrt(((x-x.mean()-vx*h)**2+(y-y.mean()-vy*h)**2).sum()/max(1,len(q)-2)) if len(q)>2 else 0.))
    return out,pd.DataFrame(R,columns='ep n t ra dec vx vy rate S rms'.split())
def seeds(tl,T):
    """Tracklet pairs of different visits that meet half-way with equal speeds."""
    E=T.groupby('ep').t.median().sort_values();ids=T.groupby('ep').indices;out=[]
    for e1,e2 in itertools.combinations(E.index,2):
        D=(E[e2]-E[e1])*24
        if not -9<D<CFG['seed_h'][1]+9: continue
        a,b=ids[e1],ids[e2];A,B=T.iloc[a],T.iloc[b]
        def mv(g,h): return uv(g.ra.values+g.vx.values*h/3600/np.cos(np.radians(g.dec.values)),g.dec.values+g.vy.values*h/3600)
        t2=cKDTree(mv(B,-D/2));q=t2.query_ball_point(mv(A,D/2),150.);i=np.repeat(np.arange(len(A)),[len(z) for z in q]);j=np.array([z for w in q for z in w],int)
        if len(j)==0: continue
        g,h=A.iloc[i],B.iloc[j];dt=(h.t.values-g.t.values)*24;k=(dt>CFG['seed_h'][0])&(dt<CFG['seed_h'][1]);i,j,g,h,dt=i[k],j[k],g[k],h[k],dt[k]
        c=np.cos(np.radians((g.dec.values+h.dec.values)/2));mx=(h.ra.values-g.ra.values)*c*3600-(g.vx.values+h.vx.values)*dt/2;my=(h.dec.values-g.dec.values)*3600-(g.vy.values+h.vy.values)*dt/2
        s1,s2=sig(g.rate.values)/np.sqrt(g.S.values),sig(h.rate.values)/np.sqrt(h.S.values);sv=np.hypot(s1,s2)
        dv=np.hypot(h.vx.values-g.vx.values,h.vy.values-g.vy.values);k=(np.hypot(mx,my)<4*sv*dt/2+1.+.004*dt**2)&(dv<4*sv+.6+.12*dt)
        out+=[(a[x],b[y],d,m) for x,y,d,m in zip(i[k],j[k],dt[k],(dv/sv)[k])]
    return pd.DataFrame(out,columns='i j dt dv'.split())
class Linker:
    def __init__(s,L,im,P):
        s.L=L;s.ra,s.dec,s.t,s.im,s.ep,s.a,s.km,s.snr,s.clean=(L[c].values for c in ('ra','dec','mjd','im','ep','a','kmag','snr','clean'));s.o=L[['ox','oy','oz']].values.astype(float)
        s.eps=[e for e in L.ep.unique()];s.tree={};s.idx={};s.te={}
        for e in s.eps: q=np.where(s.ep==e)[0];s.idx[e]=q;s.tree[e]=cKDTree(uv(s.ra[q],s.dec[q]));s.te[e]=np.median(s.t[q])
        s.imt=im;s.P=P;s.iep=im.ep.values;s.imjd=im.mjd.values;s.iobs=im[['ox','oy','oz']].values.astype(float);s.box=im[['x0','x1','y0','y1']].values;s.w=im.elon.values if 'elon' in im else None
        s.eidx={e:np.where(s.iep==e)[0] for e in np.unique(s.iep)};s.eob={e:s.iobs[q[np.argsort(s.imjd[q])[len(q)//2]]] for e,q in s.eidx.items()};s.emt={e:np.sort(s.imjd[q])[len(q)//2] for e,q in s.eidx.items()}
    def arr(s,d): d=list(d);return s.t[d],s.o[d],s.ra[d],s.dec[d]
    def near(s,e,fr,Q,rate):
        """Leftover detections of visit e close to any of the predicted places Q (params), with a wide circle for the unknown time."""
        x,y=fr.pred(Q,[s.emt[e]],s.eob[e][None]);x,y=x[:,0],y[:,0];ok=np.isfinite(x)&np.isfinite(y)
        if not ok.any(): return np.zeros(0,int)
        x,y=x[ok],y[ok];cx,cy=(x.min()+x.max())/2,(y.min()+y.max())/2;R=np.hypot(x-cx,y-cy).max()+rate*5.6+(3 if len(Q)>1 else 30)
        if R>1500: return np.zeros(0,int)
        r,d=fr.rd(np.array([cx]),np.array([cy]));return s.idx[e][np.array(s.tree[e].query_ball_point(uv(r,d)[0],R),int)]
    def shape_ok(s,c,rate): return (s.a[c]>.8*amin(rate))&(s.a[c]<1.25*amax(rate))
    def pick(s,c,d2):
        """One detection per image: the nearest."""
        o=np.argsort(d2);sel=[];im=set()
        for z in o:
            if s.im[c[z]] not in im: sel.append(c[z]);im.add(s.im[c[z]])
        return sel
    def fitset(s,d,fr,p,prior,rate,clip=True,it=12):
        """Fit; drop the worst place while it is an outlier."""
        d=list(d)
        while True:
            t,o,ra,de=s.arr(d);x,y=fr.xy(ra,de);sc=np.full(len(d),sigc(rate));sa=siga(rate,s.snr[d]);p,C,c2,r=orb.fit(fr,p,t,o,x,y,sc,prior=prior,it=it,sa=sa);z=np.hypot(r[0]/sa,r[1]/sc)
            if not clip or len(d)<=4 or z.max()<CFG['gate']: return d,p,C,c2,r
            d.pop(int(z.argmax()))
    def grow(s,seed):
        d=sorted(set(seed),key=lambda z:s.t[z]);t,o,ra,de=s.arr(d);k=len(d)//2;fr=orb.Frame(ra[k],de[k],t[k],o[k]);x,y=fr.xy(ra,de);rate=np.hypot(np.polyfit(t-t[0],x,1)[0],np.polyfit(t-t[0],y,1)[0])/24
        sg=np.full(len(d),sig(rate));H,c2,(W,tm,S)=orb.hyps(fr,t,o,x,y,sg)
        if len(H)==0 or c2.min()>9*len(d): return None
        k=c2<c2.min()+25;H=H[k];tried={s.ep[z] for z in d};prior=(.0115,.005);full=False
        for e in sorted(s.eps,key=lambda e:np.abs(s.te[e]-fr.t)):
            if e in tried: continue
            c=s.near(e,fr,H if not full else p[None],rate)
            if len(c): c=c[s.shape_ok(c,rate)&(s.clean[c]|full)]
            if len(c)==0: continue
            xc,yc=fr.xy(s.ra[c],s.dec[c])
            if not full:
                if len(H)>40 and len(c)>4:                                       # quick look with every 6th orbit, to drop detections far from all of them
                    Hc=H[::6];X,Y=fr.pred(Hc,s.t[c],s.o[c]);h=(s.t[c]-fr.t)*24;D2=(X-xc)**2+(Y-yc)**2;gap=np.hypot(np.diff(X,axis=0),np.diff(Y,axis=0)).max(0);tol=16*(sig(rate)**2+1/W+(h-tm)**2/S)+(1.2*gap+1+.03*(np.abs(h)/24)**2*rate)**2;m=(D2<tol).any(0);c,xc,yc=c[m],xc[m],yc[m]
                    if len(c)==0: continue
                X,Y=fr.pred(H,s.t[c],s.o[c]);h=(s.t[c]-fr.t)*24;sp=sig(rate)**2*(1/ (W*sig(rate)**2)+0)+((h-tm)**2/S);D2=(X-xc)**2+(Y-yc)**2
                gap=np.median(np.hypot(np.diff(X[:,:],axis=0),np.diff(Y[:,:],axis=0)),axis=0);tol=16*(sig(rate)**2+sp)+(1.2*gap+.03*(np.abs(h)/24)**2*rate)**2;M=D2<tol
                if not M.any(): continue
                n=np.array([len(set(s.im[c[m]])) for m in M]);sc=n-np.array([(D2[q][M[q]]/tol[M[q]]).mean() if n[q] else 9 for q in range(len(n))])*.9;q=int(sc.argmax())
                if n[q]<2 and len(tried)<3: 
                    # single place this early: only if nearly free of chance
                    if (D2[q][M[q]]).min()>1.: continue
                sel=s.pick(c[M[q]],D2[q][M[q]]);p0=H[q]
            else:
                st=np.r_[orb.STEP];st[4]=max(1e-5,1e-3*p[4]);X,Y=fr.pred(np.vstack([p,p+np.diag(st)]),s.t[c],s.o[c]);Jx,Jy=((X[1:]-X[0]).T/st),((Y[1:]-Y[0]).T/st);dx,dy=xc-X[0],yc-Y[0]
                xx=np.einsum('ni,ij,nj->n',Jx,C,Jx)+sig(rate)**2;yy=np.einsum('ni,ij,nj->n',Jy,C,Jy)+sig(rate)**2;xy=np.einsum('ni,ij,nj->n',Jx,C,Jy);dt=xx*yy-xy**2;m2=(yy*dx*dx-2*xy*dx*dy+xx*dy*dy)/dt
                M=(m2<CFG['gate']**2)&(np.hypot(dx,dy)<60)
                if not M.any(): continue
                sel=s.pick(c[M],m2[M]);p0=p
            nd,p1,C1,ch,r=s.fitset(d+sel,fr,p0,prior,rate)
            new=set(nd)&set(sel);lost=set(d)-set(nd)
            if not new or len(lost)>1 or ch/(2*len(nd)-5)>CFG['cmax']**2: continue
            d,p,C=nd,p1,C1;tried.add(e);t,o,ra,de=s.arr(d);arc=np.ptp(t)
            if len(tried)>=3 or arc>.75: full=True
            else:
                x,y=fr.xy(ra,de);H,c2,(W,tm,S)=orb.hyps(fr,t,o,x,y,np.full(len(d),sig(rate)))
                if len(H)==0: return None
                H=H[c2<c2.min()+25]
        if not full: return None
        for rep in range(2):                                                 # everything that lies on the final path
            add=[]
            for e in s.eps:
                c=s.near(e,fr,p[None],rate)
                if len(c)==0: continue
                c=c[s.shape_ok(c,rate)]
                if len(c)==0: continue
                X,Y=fr.pred(p,s.t[c],s.o[c]);xc,yc=fr.xy(s.ra[c],s.dec[c]);r=np.hypot(X[0]-xc,Y[0]-yc);m=r<CFG['gate']*sig(rate)
                if m.any(): add+=s.pick(c[m],r[m])
            d,p,C,ch,r=s.fitset(sorted(set(add),key=lambda z:s.t[z]) if len(add)>=5 else d,fr,p,prior,rate,it=20)
        return dict(d=d,fr=fr,p=p,C=C,chi2=ch,res=r,rate=rate)
    def cover(s,g):
        """Images whose outline holds the predicted place: (image rows, predicted ra, dec)."""
        from matplotlib.path import Path
        fr,p=g['fr'],g['p']
        if not hasattr(s,'ut'): s.ut,s.uf,s.ui=np.unique(s.imjd,return_index=True,return_inverse=True)
        X,Y=fr.pred(p,s.ut,s.iobs[s.uf]);r,d=fr.rd(X[0],Y[0]);r,d=r[s.ui],d[s.ui];b=s.box;k=np.where((r>b[:,0])&(r<b[:,1])&(d>b[:,2])&(d<b[:,3]))[0];k=np.array([i for i in k if Path(np.c_[s.P[i,::2],s.P[i,1::2]]).contains_point((r[i],d[i]))],int)
        return k,r[k],d[k]
def link(L,im,P,verbose=print,tl=None):
    import time;t0=time.time()
    if tl is None: tl=tracklets(L)
    tl,T=tl;sd=seeds(tl,T);verbose(len(L),'detections',len(T),'tracklets',(T.n>2).sum(),'triples',len(sd),'seeds',round(time.time()-t0,1),'s')
    K=Linker(L,im,P);n=T.n.values;sd['q']=n[sd.i]+n[sd.j];sd=sd.sort_values(['q','dv'],ascending=[False,True]);own={};R=[];ng=0
    for a,b in zip(sd.i.values,sd.j.values):
        A,B=tl[a],tl[b];oa,ob=[own.get(z) for z in A],[own.get(z) for z in B]
        if sum(z is not None for z in oa)>=2 or sum(z is not None for z in ob)>=2: continue
        ng+=1;g=K.grow(list(A)+list(B))
        if g is None: continue
        u=set(K.im[g['d']]);ep=set(K.ep[g['d']]);t=K.t[g['d']]
        if len(g['d'])<5 or len(ep)<3 or np.ptp(t)<.6: continue
        g['n'],g['nep'],g['arc']=len(g['d']),len(ep),np.ptp(t);R.append(g)
        for z in g['d']: own[z]=len(R)-1
    verbose(ng,'grown',len(R),'raw tracks',round(time.time()-t0,1),'s')
    return K,R,(tl,T,sd)
