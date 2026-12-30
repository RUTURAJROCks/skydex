"""Join the zones, extend every orbit over the whole field, final orbits, known / possibly known / published, tiers, flags."""
import numpy as np,pandas as pd,pickle,glob,time,gc,orb,link,post,final,poss,load,bands
from roman_agent import orbits as O
def dec0(f): return -6.80+.25*f
def joined(files,only_ok=True):
    o=[]
    for f in files: o+=[z for z in pickle.load(open(f,'rb'))['tracks'] if z['ok'] or not only_ok]
    return o
def place(g,t,ob): x,y=g['fr'].pred(g['p'],t,ob);return g['fr'].rd(x[0],y[0])
def same(g,h,tt,oo,tol=3.):
    r,d=place(g,tt,oo);a,b=place(h,tt,oo);return (np.hypot((r-a)*np.cos(np.radians(d)),d-b)*3600).min()<tol
def unique(o,im):
    """Best first; drop a track sharing 2 detections with, or running on the same path as, a better one."""
    u=im.drop_duplicates('mjd').sort_values('mjd').iloc[::96];o=sorted(o,key=lambda g:(-g['n'],g['cd']));K=[];own={};nd=0
    for g in o:
        s=[own[z] for z in g['det'].gid if z in own]
        if len(s)>=2: nd+=1;continue
        t=np.array([g['fr'].t]);ob=g['fr'].R[None];dup=False
        for h in K:
            if abs(h['c'][1]-g['p'][1]*0-place(g,t,ob)[1][0])>1.5: continue
            r,d=place(h,t,ob);r2,d2=place(g,t,ob)
            if np.hypot((r-r2)*np.cos(np.radians(d)),d-d2)[0]*3600<3 and np.hypot(*(g['p'][2:4]-h['p'][2:4]))<2: dup=True;break
        if dup: nd+=1;continue
        g['c']=tuple(float(v[0]) for v in place(g,t,ob));K.append(g)
        for z in g['det'].gid: own[z]=len(K)-1
    return K,nd
def extend(G,im,P,log=print,rounds=2):
    """Collect every leftover of the whole field that lies on each final orbit, refit."""
    ep=im.groupby('ep').mjd.median();u=im.drop_duplicates('mjd').sort_values('mjd');tt=u.mjd.values[::24];oo=u[['ox','oy','oz']].values.astype(float)[::24]
    for g in G: g['cand']=[]
    for k in range(rounds):
        for g in G: r,d=place(g,tt,oo);g['db']=set(range(max(0,int((d.min()+6.80)/.25-.05)),min(15,int((d.max()+6.80)/.25+.05))+1));g['new']=[]
        for b in range(16):
            W=[g for g in G if b in g['db']]
            if not W: continue
            L,_=load.leftovers([b]);K=link.Linker(L,im,P)
            for g in W:
                fr,p,C,rate=g['fr'],g['p'],g['C'],g['rate'];s0=link.sig(rate)
                for e in K.eps:
                    c=K.near(e,fr,p[None],rate)
                    if len(c)==0: continue
                    c=c[K.shape_ok(c,rate)]
                    if len(c)==0: continue
                    xc,yc=fr.xy(K.ra[c],K.dec[c]);X,Y=fr.pred(p,K.t[c],K.o[c]);m=np.hypot(X[0]-xc,Y[0]-yc)<25;c,xc,yc=c[m],xc[m],yc[m]
                    if len(c)==0: continue
                    st=orb.STEP.copy();st[4]=max(1e-5,1e-3*p[4]);X,Y=fr.pred(np.vstack([p,p+np.diag(st)]),K.t[c],K.o[c]);Jx,Jy=(X[1:]-X[0]).T/st,(Y[1:]-Y[0]).T/st;dx,dy=xc-X[0],yc-Y[0];xx=np.einsum('ni,ij,nj->n',Jx,C,Jx)+s0**2;yy=np.einsum('ni,ij,nj->n',Jy,C,Jy)+s0**2;xy=np.einsum('ni,ij,nj->n',Jx,C,Jy);m2=(yy*dx*dx-2*xy*dx*dy+xx*dy*dy)/(xx*yy-xy**2);M=(m2<link.CFG['gate']**2)&((np.hypot(dx,dy)<3)|K.clean[c])
                    if M.any(): sel=K.pick(c[M],m2[M]);g['new'].append(L.iloc[sel])
            del L,K;gc.collect()
        for g in G:
            D=pd.concat([g['det']]+g['new']).drop_duplicates('gid').sort_values('mjd').reset_index(drop=True);fr,p=g['fr'],g['p']
            while True:
                x,y=fr.xy(D.ra.values,D.dec.values);sc=np.full(len(D),link.sigc(g['rate']));sa=link.siga(g['rate'],D.snr.values);p1,C,c2,r=orb.fit(fr,p,D.mjd.values,D[['ox','oy','oz']].values.astype(float),x,y,sc,prior=(.0115,.005),it=25,sa=sa);z=np.hypot(r[0]/sa,r[1]/sc);bad=np.zeros(len(D),bool)
                for i,q in D.groupby('im').indices.items():
                    if len(q)>1: w=q[np.argsort(z[q])[1:]];bad[w]=True                 # one detection per image: the nearest
                if z.max()>=link.CFG['gate'] and len(D)>5: bad[int(z.argmax())]=True
                if not bad.any(): break
                D=D[~bad].reset_index(drop=True)
            g['det'],g['p'],g['C']=D,p1,C;g['rate']=float(np.hypot(p1[2],p1[3]))
    return G
