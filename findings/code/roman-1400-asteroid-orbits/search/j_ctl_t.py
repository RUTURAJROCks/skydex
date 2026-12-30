import importlib,orb,link,post,load;[importlib.reload(m) for m in (orb,link,post,load)];import time,numpy as np,pandas as pd,json,os,gc
Z={'Z1':list(range(0,7)),'Z2':[4,5,6,7,8,9],'Z3':[7,8,9,10,11,12],'Z4':[10,11,12,13,14,15]}
F='work/control_tracks.csv';im,P=S['im'],S['P'];have=np.ones(len(im),bool);C='run zone n nep np nv2 ncov frac cd rate D a e i q arc sk clean ok'.split()
def one(rep,zone,L,kind='shifted'):
    rng=np.random.default_rng(1000+rep);t=time.time();L2,im2,P2=getattr(post,kind)(L,im,P,rng);K2,R2,_=link.link(L2,im2,P2,verbose=lambda *a:None);post.info(K2,R2,im2,have,None);keepers=set(id(g) for g in post.dedupe(K2,R2));o=[(rep,zone,g['n'],g['nep'],g['np'],g['nv2'],g['ncov'],g['frac'],g['cd'],g['rate'],g['p'][4],*g['el'][[0,1,2,6]],g['arc'],g['sk'],g['clean'],int(post.ok(g) and id(g) in keepers)) for g in R2 if g['np']>=3 and g['cd']<3.5]
    pd.DataFrame(o,columns=C).round(4).to_csv(F,mode='a',header=not os.path.exists(F),index=False);b=[z for z in o if z[-1]];print(rep,zone,'raw',len(R2),'kept for rule',len(o),'accepted',len(b),[(z[2],z[3],z[5],'%.2f'%z[7],'%.2f'%z[8],'%.1f'%z[9],round(z[11],2),round(z[12],2),round(z[13],1),'%.2f'%z[16]) for z in b],round(time.time()-t),'s',flush=True)
if keep.get('ctl_from') is None: keep['ctl_from']=0
for rep in RANGE:
    z=list(Z)[rep%4];L,n=load.leftovers(Z[z]);one(rep,z,L,'backwards' if rep>=20 else 'shifted');del L;gc.collect()
