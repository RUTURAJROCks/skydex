from pathlib import Path
import pandas as pd,numpy as np
o=Path(__file__).parent
r=pd.read_csv(o/'joined.csv').query('kic_id==7879399').iloc[0]
rows=[]
for b in pd.read_csv(o/'lead.csv').itertuples():
 d=np.load(o/'inputs'/f'7879399-{b.sector}.npz')
 t=d['t'];y=d['f']
 ok=np.isfinite(t+y)&(y>0)&(d['q']==0)
 for j,name in [(0,'primary'),(.5,'secondary')]:
  lag=getattr(b,name)
  z=(t[ok]-r.t0_btjd_k)/r.period_d_k-j-lag/(1440*r.period_d_k)
  for n in np.unique(np.round(z)):
   x=(z-n)*r.period_d_k*1440
   m=abs(x)<15
   if m.sum()<12 or (x[m]<0).sum()<5 or (x[m]>0).sum()<5:continue
   a,v,u=np.polyfit(x[m],y[ok][m],2)
   if a<=0 or abs(v/2/a)>10:continue
   rows.append([b.sector,name,int(n),m.sum(),getattr(b,name+'_res')-v/2/a])
a=pd.DataFrame(rows,columns='sector eclipse cycle samples minutes'.split())
a.to_csv(o/'events.csv',index=False)
print(a.groupby('eclipse').size());print(a.groupby(['sector','eclipse']).minutes.median().unstack().round(2))
