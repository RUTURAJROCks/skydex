from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import binned_statistic
o=Path(__file__).parent;c=o/'inputs'
d=pd.read_csv(o/'joined.csv')
res=[]
for r in d.itertuples():
 for f in sorted(c.glob(str(r.kic_id)+'*.npz')):
  a=np.load(f);sec=int(f.stem.split('-')[1]) if '-' in f.stem else 0
  t,y=a['t'],a['f'];keep=np.isfinite(t+y)&(y>0)
  if sec:keep&=a['q']==0
  t,y=t[keep],y[keep];p=r.period_d_k
  groups=np.zeros(len(t)) if sec else np.floor((t+2050)/100)
  for g in np.unique(groups):
   m=groups==g
   if m.sum()<1200:continue
   u=t[m];v=y[m]/np.median(y[m]);z=(u-r.t0_btjd_k)/p
   row=[r.kic_id,sec,np.median(u),len(u),p]
   for j in [0,.5]:
    phase=(z-j+.5)%1-.5
    med,e,_=binned_statistic(phase,v,statistic='median',bins=140,range=(-.21,.21))
    xx=(e[1:]+e[:-1])/2
    mn=xx[np.nanargmin(med)]
    width=np.clip(.055/p,.016,.048)
    sel=(abs(xx-mn)<width)&np.isfinite(med)
    if sel.sum()<6:break
    h,b,l=np.polyfit(xx[sel]-mn,med[sel],2)
    if h<=0 or abs(b/2/h)>width:break
    ph=mn-b/2/h
    dt=(z-j-ph)*p*1440
    cy=np.round(z-j-ph)
    dx=dt-cy*p*1440
    ok=abs(dx)<(15 if sec else 35)
    count=np.unique(cy[ok]).size
    dense=len(set(cy[ok&(dx>0)])&set(cy[ok&(dx<0)]))
    row.extend([ph*p*1440,count,dense,1-l+b*b/4/h])
   if len(row)==13:res.append(row)
a=pd.DataFrame(res,columns='kic sector btjd samples period primary pc pd pdepth secondary sc sd sdepth'.split())
a['mid']=(a.primary+a.secondary)/2
a['split']=a.primary-a.secondary
for k,b in a.groupby('kic'):
 m=b[b.sector==0]
 if len(m)<5:continue
 for v in ['mid','split','primary','secondary']:
  slope,off=np.polyfit(m.btjd,m[v],1)
  a.loc[b.index,v+'_res']=b[v]-slope*b.btjd-off
 z=a.loc[b.index].query('sector>0').sort_values('btjd')
 print(k,len(m),'rms',round(a.loc[m.index].mid_res.std(),2),list(zip(z.sector,z.mid_res.round(1),z.split_res.round(1),z.pd,z.sd)))
a.to_csv(o/'fits.csv',index=False)
