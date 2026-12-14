import requests,io,pandas as pd
out=[]
for b in 'gri':
    u=f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+290.28489+51.03359+0.0006&BANDNAME={b}&FORMAT=csv"
    r=requests.get(u,timeout=1200); r.raise_for_status()
    d=pd.read_csv(io.StringIO(r.text)); print(b,len(d)); out.append(d)
d=pd.concat(out); d.to_csv('data/ztf.csv',index=False)
print(d.groupby(['filtercode','oid']).size()); print(d.columns.tolist())
