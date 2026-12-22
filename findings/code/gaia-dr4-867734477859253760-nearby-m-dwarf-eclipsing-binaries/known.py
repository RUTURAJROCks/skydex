# cone query per table; canary = a row taken from the table itself must be found again by position
import pandas as pd,numpy as np,requests
from concurrent.futures import ThreadPoolExecutor
m=pd.DataFrame({'source_id':[867734477859253760,824595139142216192,1156578862533833088],'ra':[117.252486,144.558727,227.083237],'dec':[24.772396,46.991013,5.280419],'pmra':[-216.41,-13.74,25.36],'pmdec':[-221.21,-83.36,2.70]}).set_index('source_id')
S=list(m.index)
T=['B/vsx/vsx','J/ApJS/249/18/table2','J/AJ/156/241/table4','II/366/catv2021','J/ApJS/258/16/tess-ebs','I/358/veb','J/ApJS/213/9/table3','J/ApJS/279/50/table3','J/ApJS/279/50/table4','J/ApJS/276/57/table5','J/AJ/168/83/table1','J/A+A/704/A317','J/A+A/648/A44/tabled1','J/A+A/705/A247','J/A+A/699/A153/table2','J/A+A/709/A114/table2','J/A+A/674/A22','J/MNRAS/503/3975/catalog','J/MNRAS/508/3877/maincat','J/ApJS/258/26/table4']
def ask(t,**k):
    for h in ('vizier.cfa.harvard.edu','vizier.idia.ac.za'):
        try:
            x=requests.get(f'https://{h}/viz-bin/asu-tsv',params={'-source':t,'-out.add':'_RAJ2000,_DEJ2000','-out.max':'3',**k},timeout=40).text
            if '#INFO' not in x: continue
            L=[l.split('\t') for l in x.splitlines() if l and l[0]!='#']
            i=[j for j,l in enumerate(L) if l[0].startswith('---')]
            return [dict(zip(L[i[0]-2],l)) for l in L[i[0]+1:]] if i else []
        except Exception as e: err=e
    return None
def tab(t):
    c=ask(t); 
    if not c: return t,'CANARY FAIL (no row)',{}
    try: ra,de=float(c[0]['_RAJ2000']),float(c[0]['_DEJ2000'])
    except Exception: return t,'CANARY FAIL (no coords)',{}
    b=ask(t,**{'-c':f'{ra:.5f}{de:+.5f}','-c.rs':'5'}); ok=bool(b)
    out={}
    for s in S:
        r=m.loc[s]; y=8; a=r.ra-r.pmra/3.6e6*y/np.cos(np.radians(r.dec)); d=r.dec-r.pmdec/3.6e6*y
        q=ask(t,**{'-c':f'{a:.6f}{d:+.6f}','-c.rs':'8'}); out[s]='ERROR' if q is None else q
    return t,'canary ok' if ok else 'CANARY FAIL',out
with ThreadPoolExecutor(8) as ex:
    for t,c,o in ex.map(tab,T):
        print('##',t,c,'| no row:',sum(v==[] for v in o.values()),'error:',sum(v=='ERROR' for v in o.values()))
        for s,v in o.items():
            if v and v!='ERROR': print('   ',s,str({k:x.strip() for k,x in v[0].items() if x.strip()})[:420])
