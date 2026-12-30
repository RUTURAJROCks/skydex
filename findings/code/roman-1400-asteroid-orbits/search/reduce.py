"""Tile reduction: keep only detections with no source within RS arcsec in images taken more than GAP hours earlier or later."""
import numpy as np,pandas as pd,os
from scipy.spatial import cKDTree
from matplotlib.path import Path
import fastcat as F
RS,GAP,MARG,DM=.3,1.0,12.,1.5        # DM: a source this much fainter than the detection does not explain it
def images(files):
    """All exposures in one table with mid-time, observer, polygon and its limits."""
    from roman_agent import orbits as O
    d=pd.concat([files[p].assign(pas=p) for p in files],ignore_index=True);m,ob=O.observer(d);d['mjd']=m;d[['ox','oy','oz']]=ob
    P=np.array([[float(z) for z in s.split()[2:]] for s in d.s_region]);d['x0'],d['x1'],d['y0'],d['y1']=P[:,::2].min(1),P[:,::2].max(1),P[:,1::2].min(1),P[:,1::2].max(1)
    return d,P
def epoch(im):
    """Visit label: pass, filter, and 'b' for the second round of pass 75."""
    return im.pas+im.optical_element+np.where((im.pas=='75')&(im.fileSetName.str[14:17]=='002'),'b','')
def tile(box,im,P,verbose=False):
    ra0,ra1,de0,de1=box;cd=np.cos(np.radians((de0+de1)/2));mg=MARG/3600
    s=im[(im.x1>ra0-mg)&(im.x0<ra1+mg)&(im.y1>de0-mg)&(im.y0<de1+mg)].sort_values('mjd');X=[];D=[]
    lo=np.round(((ra0-mg-F.R0)*3.6e7,(ra1+mg-F.R0)*3.6e7,(de0-mg-F.D0)*3.6e7,(de1+mg-F.D0)*3.6e7));ids=[]
    for r in s.itertuples():
        f='cache/'+r.fileSetName+'.npy'
        if not os.path.exists(f): continue
        o=np.load(f);o=o[(o['ra']>lo[0])&(o['ra']<lo[1])&(o['dec']>lo[2])&(o['dec']<lo[3])]
        if len(o): D.append(o);X.append(np.full(len(o),r.Index,'i4'));ids.append(r.Index)
    if not D: return None,{}
    o=np.concatenate(D);ix=np.concatenate(X);t=im.mjd.values;ti=t[np.array(ids)];br=np.r_[0,np.cumsum(np.diff(ti)>GAP/24)];gid=dict(zip(ids,br));g=np.array([gid[i] for i in ids]);gg=np.repeat(g,[len(x) for x in D]);G=br[-1]+1
    xy=np.c_[o['ra']/1e4*cd,o['dec']/1e4]                       # arcsec
    inside=(o['ra']>=(ra0-F.R0)*3.6e7)&(o['ra']<(ra1-F.R0)*3.6e7)&(o['dec']>=(de0-F.D0)*3.6e7)&(o['dec']<(de1-F.D0)*3.6e7)
    aa=o['a'];alive=inside&(aa>=.12)&(aa<=3.5)&(o['snr']>=np.where(aa>.25,1.5,3.));n0=int(inside.sum());ncand=int(alive.sum());km=o['kmag'].astype('f4');over=np.zeros(len(o),bool);tr=[];kh=[]
    for h in range(G): q=gg==h;tr.append(cKDTree(xy[q],leafsize=24,balanced_tree=False,compact_nodes=False));kh.append(np.r_[km[q],99.])
    order=np.argsort([-t_.n for t_ in tr])
    for h in order:
        c=np.where(alive&(gg!=h))[0]
        if len(c)==0: continue
        d,j=tr[h].query(xy[c],distance_upper_bound=RS);m=np.isfinite(d);f=kh[h][j]>km[c]+DM;alive[c[m&~f]]=False;over[c[m&f]]=True
    c=np.where(alive)[0];L=pd.DataFrame({k:o[k][c].astype('f8') for k in ('snr','kmag','lpsf','a','ell','pa')});L['wf']=o['wf'][c]
    L.insert(0,'im',ix[c]);L.insert(1,'ra',o['ra'][c]/3.6e7+F.R0);L.insert(2,'dec',o['dec'][c]/3.6e7+F.D0);L['grp']=gg[c];L['over']=over[c]
    nn=np.full(len(c),99.);nk=np.full(len(c),99.)                # nearest and brightest source of other times
    for h in range(G):
        q=np.where(gg[c]!=h)[0]
        if len(q)==0: continue
        d,j=tr[h].query(xy[c[q]],k=3,distance_upper_bound=5.)
        nn[q]=np.minimum(nn[q],np.where(np.isfinite(d[:,0]),d[:,0],99.));nk[q]=np.minimum(nk[q],kh[h][j].min(1))
    L['nn'],L['nk']=nn,nk;cov=np.zeros(len(c),'i2');same=np.zeros(len(c),'i2');pt=L[['ra','dec']].values
    for i,h in zip(ids,g):
        k=Path(np.c_[P[i,::2],P[i,1::2]]).contains_points(pt);cov+=(k&(gg[c]!=h)).astype('i2');same+=(k&(gg[c]==h)).astype('i2')
    L['ncov'],L['nsame']=cov,same
    return L,dict(images=len(ids),groups=int(G),rows=len(o),inside=n0,cand=ncand,left=len(L))
