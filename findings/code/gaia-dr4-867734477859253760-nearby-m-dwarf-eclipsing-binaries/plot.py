import os,sys,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1] if len(sys.argv)>1 else H+'/folds.png'
E=[(867734477859253760,2*2.827771,58850.38163,'P = 5.6555 d'),(824595139142216192,.7530662,59264.97866,'P = 0.75307 d'),(1156578862533833088,2*1.7508861,59699.23531,'P = 3.5018 d or half that')]
fig,ax=plt.subplots(3,2,figsize=(12,9.5),sharex=True); f=lambda t,P,T:((t-T)/P+.25)%1-.25
for r,(s,P,T,l) in zip(ax,E):
    d=pd.read_csv(f'{H}/ztf_{s}.csv'); sd=d.dm[d.filtercode=='zr'].std()
    for b,c,n in (('zg','#15803d','ZTF g'),('zr','#dc2626','ZTF r')):
        k=d[d.filtercode==b]; r[0].plot(f(k.t,P,T),k.dm-k.dm.median(),'.',ms=3,c=c,alpha=.6,label=n)
    r[0].set_ylim(d.dm.quantile(.9985)+.08,-.17); r[0].set_ylabel('magnitude change'); r[0].set_title(f'Gaia DR4 {s}   {l}',fontsize=10,loc='left')
    t=pd.read_csv(f'{H}/tess_{s}.csv'); r[1].plot(f(t.bjd-2400000.5,P,T),t.flux,'.',ms=2,c='#2563eb',alpha=.5,label='TESS'); r[1].set_ylim(t.flux.quantile(.001)-.03,t.flux.quantile(.995)+.03); r[1].set_ylabel('relative flux')
    for a in r: a.legend(fontsize=8,loc='lower right',markerscale=3); a.grid(alpha=.25)
for a in ax[2]: a.set_xlabel('orbital phase')
plt.tight_layout(); plt.savefig(out,dpi=110)
