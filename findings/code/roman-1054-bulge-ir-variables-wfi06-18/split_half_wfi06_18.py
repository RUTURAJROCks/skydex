"""WFI06-18 copy of scripts/split_half.py (only the input file, detector loop and output name changed). Interleaved split-half test: visit groups alternate between halves so each spans the full night; a candidate holds in a half if its eta there is below the field 1st percentile of its magnitude bin. Written by the adversarial reviewer, 2026-12-12. Usage: python scripts/split_half.py -> data/split_half_1054_wfi06-18.csv"""
import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
def eta(m): m=m[~np.isnan(m)]; return np.mean(np.diff(m)**2)/np.var(m) if len(m)>4 else np.nan
V=pd.read_csv('data/vetted_all_1054_wfi06-18.csv',dtype={'det':str}); V['det']=V.det.str.zfill(2)
out=[]
for det in [f'{d:02d}' for d in range(6,19)]:
    lc=pd.read_parquet(f'data/lightcurves_1054_wfi{det}_sat.parquet',columns=['exposure','start','star','mag_cal'])
    st=pd.read_parquet(f'data/varstats_1054_wfi{det}_sat.parquet').set_index('star')
    exps=lc.groupby('exposure').start.min().sort_values(); grp=((exps.diff().dt.total_seconds().fillna(0)>600).cumsum()).values
    if det=='06': print('times (h from start):',np.round((exps-exps.iloc[0]).dt.total_seconds().values/3600,2).tolist())
    piv=lc.pivot_table(index='exposure',columns='star',values='mag_cal').reindex(exps.index); A=piv.to_numpy()
    h1=grp%2==0; h2=~h1
    e1=np.array([eta(c[h1]) for c in A.T]); e2=np.array([eta(c[h2]) for c in A.T])
    E=pd.DataFrame({'e1':e1,'e2':e2},index=piv.columns).join(st[['magbin']])
    q1=E.groupby('magbin').e1.quantile(0.01); q2=E.groupby('magbin').e2.quantile(0.01)
    for r in V[V.det==det].itertuples():
        x=E.loc[r.star]; out.append(dict(det=det,star=r.star,status=r.status,h1=x.e1<q1[x.magbin],h2=x.e2<q2[x.magbin],e1=round(x.e1,2),e2=round(x.e2,2),q=round(q1[x.magbin],2)))
O=pd.DataFrame(out); O['both']=O.h1&O.h2
print(O.groupby(['det','status']).both.agg(['sum','size']))
print(O[~O.both].to_string()); O.to_csv("data/split_half_1054_wfi06-18.csv",index=False)
