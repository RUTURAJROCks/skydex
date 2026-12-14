import requests,io,numpy as np
from astropy.io import fits
from astroquery.mast import Observations
o=Observations.query_criteria(target_name='406951407',obs_collection='HLSP',provenance_name=['QLP','TASOC'])
p=Observations.get_product_list(o)
p=p[[str(x).endswith('.fits') for x in p['productFilename']]]
for r in p:
    fn=r['productFilename']
    if not ('qlp' in fn and any(f's00{s}' in fn for s in ['15','74','75'])) and not ('tasoc' in fn and 's0015' in fn): continue
    u='https://mast.stsci.edu/api/v0.1/Download/file?uri='+r['dataURI']
    b=requests.get(u,timeout=300).content
    h=fits.open(io.BytesIO(b)); d=h[1].data; print(fn, d.columns.names[:20], len(d))
    cols=d.columns.names
    fcol='SAP_FLUX' if 'SAP_FLUX' in cols else ('FLUX_RAW' if 'FLUX_RAW' in cols else 'FLUX_CORR')
    kw=dict(t=np.array(d['TIME'],float), f=np.array(d[fcol],float), q=np.array(d['QUALITY']))
    for c in ['KSPSAP_FLUX','DET_FLUX','FLUX_CORR']:
        if c in cols: kw[c]=np.array(d[c],float)
    np.savez_compressed(f"data/{'qlp' if 'qlp' in fn else 'tasoc'}_{fn.split('s00')[1][:2]}.npz",**kw)
