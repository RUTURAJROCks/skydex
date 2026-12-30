"""Do the single-exposure catalogues contain known asteroids? Pass 61, F087 + F146, 23 Dec."""
import sys,time;sys.path.insert(0,'roman-agent')
from roman_agent import orbits as O,mast as M;import numpy as np,pandas as pd,os
from concurrent.futures import ThreadPoolExecutor as TP;from matplotlib.path import Path
P='kn_files.parquet';t=time.time()
if not os.path.exists(P):
    with TP(3) as e: d=pd.concat(e.map(lambda n:M.search([{'program':'1400'},{'pass':'61'},{'detector':'WFI%02d'%n},{'product_type':'l2'}],O.OBS_COLS),range(1,19)),ignore_index=True)
    d.to_parquet(P)
d=pd.read_parquet(P);print(len(d),'exposure-detectors',round(time.time()-t),'s')
d['mjd'],ob=O.observer(d);d[['ox','oy','oz']]=ob
k=O.near((34.1,37.3,-6.75,-3.15),61398);k=k[k.U.isin(list('0123'))];T=O.Track(k,d.mjd.min(),d.mjd.max())
def pg(s): v=[float(z) for z in s.split()[2:]];return Path(np.c_[v[::2],v[1::2]])
R=[]
for (m),g in d.groupby(d.mjd.round(5)):
    a=T.at(g.mjd.iloc[0],g[['ox','oy','oz']].values[0]);m0=g.mjd.iloc[0];b=T.at(m0+.01,g[['ox','oy','oz']].values[0]+O.SP['earth'](m0+.01+O.TT)-O.SP['earth'](m0+O.TT))
    for r in g.itertuples():
        for i in np.where(pg(r.s_region).contains_points(np.c_[a[0],a[1]]))[0]: R.append((r.fileSetName,r.optical_element,r.mjd,k.name.values[i],a[0][i],a[1][i],a[3][i],(b[0][i]-a[0][i])*np.cos(np.radians(a[1][i]))*15000,(b[1][i]-a[1][i])*15000))
R=pd.DataFrame(R,columns='stem filt mjd name ra dec V vE vN'.split());R['rate']=np.hypot(R.vE,R.vN);R.to_parquet('kn_pred.parquet');print('predicted known-asteroid sightings',len(R),'of',R.name.nunique(),'asteroids',round(time.time()-t),'s');print(R.groupby('filt').size().to_dict(),R.rate.describe().round(1).to_dict())
