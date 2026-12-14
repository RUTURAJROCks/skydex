from pathlib import Path
import pandas as pd,numpy as np
o=Path(__file__).parent;c=o/'inputs'
d=pd.read_csv(o/'joined.csv')
a=pd.read_csv(o/'fits.csv')
rows=[]
for r in d.itertuples():
 for f in c.glob(f'{r.kic_id}*.npz'):
  sec=int(f.stem.split('-')[1]) if '-' in f.stem else 0
  h=np.load(f)
  for col in ['f','raw']:
   t,y=h['t'],h[col]
   ix=np.isfinite(t+y)&(y>0)
   if sec:ix&=h['q']==0
   t,y=t[ix],y[ix]
   groups=np.zeros(len(t)) if sec else np.floor((t+2050)/100)
   for g in np.unique(groups):
    m=groups==g
    if m.sum()<1200:continue
    u=t[m];z=(u-r.t0_btjd_k)/r.period_d_k;v=y[m]/np.median(y[m])
    w=2*np.pi*z[:,None]*np.arange(1,11)
    X=np.column_stack((np.ones(len(u)),u-u.mean(),np.cos(w),np.sin(w)))
    use=np.ones(len(u),bool)
    for _ in range(3):
     b=np.linalg.lstsq(X[use],v[use],rcond=None)[0]
     e=v-X@b;use=abs(e)<6*np.median(abs(e))
    shifts=[np.arctan2(-b[11+j],-b[1+j])/(2*np.pi*j)*1440*r.period_d_k for j in [2,4]]
    rows.append([r.kic_id,sec,col,np.median(u),*shifts])
b=pd.DataFrame(rows,columns='kic sector flux btjd h2 h4'.split())
for (k,col),g in b.groupby(['kic','flux']):
 train=g[g.sector==0].sort_values('btjd')
 for h in ['h2','h4']:
  for label,ref in [('all',train),('early',train.iloc[:-3]),('late',train.iloc[3:])]:
   b.loc[g.index,h+label]=g[h]-np.polyval(np.polyfit(ref.btjd,ref[h],1),g.btjd)
b.to_csv(o/'phase.csv',index=False)
print(b[(b.sector>0)&(b.flux=='f')].sort_values(['kic','sector'])[['kic','sector','h2all','h4all','h2early','h2late']].round(2).to_string(index=False))
